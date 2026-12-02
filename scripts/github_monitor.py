#!/usr/bin/env python3
"""QY-AUTO-001 Phase A: read-only GitHub repository monitor.

运行环境：GitHub Actions (Ubuntu) 或本地测试。
职责（Phase A 仅检测与记录，不做 GPT 触发、不做审查、不改产品）：
  - 按 Asia/Taipei 08:00–22:30 窗口检查 main 最新提交；
  - 识别非机器人提交（忽略 [skip-monitor] 与 github-actions[bot]）；
  - 原子更新 reports/automation/monitor_state.json；
  - 22:30–23:00 只做收尾（WRAPUP_DEFERRED），不启动新审查；
  - 无新提交返回 NO_UPDATE（不重复处理）。

安全：令牌只从环境变量读取，不写入状态/日志/输出。
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import tempfile
import urllib.error
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

API = "https://api.github.com"
IGNORED_LOGINS = {"github-actions[bot]"}
IGNORED_MARKERS = ("[skip-monitor]",)
STATE_VERSION = 1


def _taipei_tz():
    try:
        from zoneinfo import ZoneInfo  # type: ignore

        return ZoneInfo("Asia/Taipei")
    except Exception:
        # Windows/Python 无 IANA 数据库时的等价回退：台湾无夏令时，固定 UTC+8。
        return timezone(timedelta(hours=8), name="Asia/Taipei")


TAIPEI = _taipei_tz()


def now_taipei() -> datetime:
    return datetime.now(TAIPEI)


def parse_now(value: str | None) -> datetime:
    if not value:
        return now_taipei()
    dt = datetime.fromisoformat(value)
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=TAIPEI)
    return dt.astimezone(TAIPEI)


def window_mode(now: datetime) -> str:
    """ACTIVE: 08:00–22:29；WRAPUP: 22:30–22:59；OUTSIDE: 其余。"""
    minutes = now.hour * 60 + now.minute
    if 8 * 60 <= minutes < 22 * 60 + 30:
        return "ACTIVE"
    if 22 * 60 + 30 <= minutes < 23 * 60:
        return "WRAPUP"
    return "OUTSIDE"


def default_state() -> dict:
    return {
        "schema_version": STATE_VERSION,
        "repo": "",
        "branch": "main",
        "last_seen_sha": None,
        "last_processed_sha": None,
        "last_check_at": None,
        "last_result": "NEVER_RUN",
        "pending_review_sha": None,
        "pending_review_status": "NONE",
        "gpt_trigger": "NOT_IMPLEMENTED",
        "last_commit": None,
    }


def load_state(path: Path) -> dict:
    if not path.exists():
        return default_state()
    data = json.loads(path.read_text(encoding="utf-8"))
    state = default_state()
    state.update({k: v for k, v in data.items() if k in state})
    return state


def save_state_atomic(path: Path, state: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(prefix=".monitor_state.", suffix=".tmp", dir=str(path.parent))
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            json.dump(state, fh, ensure_ascii=False, indent=2, sort_keys=True)
            fh.write("\n")
            fh.flush()
            os.fsync(fh.fileno())
        os.replace(tmp_name, path)
    finally:
        if os.path.exists(tmp_name):
            os.unlink(tmp_name)


def _api_get(url: str, token: str) -> dict | list:
    req = urllib.request.Request(
        url,
        headers={
            "Accept": "application/vnd.github+json",
            "Authorization": "Bearer " + token,
            "User-Agent": "qiankun-64gua-monitor/phase-a",
            "X-GitHub-Api-Version": "2022-11-28",
        },
    )
    with urllib.request.urlopen(req, timeout=30) as resp:  # noqa: S310 - fixed api.github.com
        return json.load(resp)


def is_ignored(commit: dict) -> bool:
    login = ((commit.get("author") or {}).get("login") or "").lower()
    message = ((commit.get("commit") or {}).get("message") or "")
    return login in IGNORED_LOGINS or any(m in message for m in IGNORED_MARKERS)


def fetch_candidate(repo: str, token: str) -> dict | None:
    """返回最近一个需要处理的（非机器人）提交；全部忽略时返回 None。"""
    data = _api_get(f"{API}/repos/{repo}/commits?per_page=30", token)
    assert isinstance(data, list)
    for commit in data:
        if not is_ignored(commit):
            return commit
    return None


def fetch_commit_detail(repo: str, sha: str, token: str) -> dict:
    data = _api_get(f"{API}/repos/{repo}/commits/{sha}", token)
    assert isinstance(data, dict)
    return data


def commit_record(detail: dict) -> dict:
    parents = [p.get("sha") for p in detail.get("parents", [])]
    files = [
        {
            "filename": f.get("filename"),
            "status": f.get("status"),
            "additions": f.get("additions"),
            "deletions": f.get("deletions"),
        }
        for f in detail.get("files", [])
    ]
    return {
        "sha": detail.get("sha"),
        "parent_shas": parents,
        "message": ((detail.get("commit") or {}).get("message") or "").strip(),
        "committed_at": ((detail.get("commit") or {}).get("committer") or {}).get("date"),
        "html_url": detail.get("html_url"),
        "files": files[:300],
        "files_truncated": len(files) > 300,
    }


def _summary(lines: list[str]) -> None:
    path = os.environ.get("GITHUB_STEP_SUMMARY")
    text = "\n".join(lines) + "\n"
    if path:
        with open(path, "a", encoding="utf-8") as fh:
            fh.write(text)
    print(text, end="")


def acquire_lock(state_path: Path):
    """返回 (status, fh)：status = locked / busy / unsupported。

    Linux runner 用 flock 进程级互斥；Windows（无 fcntl）返回 unsupported，
    继续执行——并发由 GitHub Actions 的 concurrency 兜底。
    """
    try:
        import fcntl  # type: ignore
    except Exception:
        return "unsupported", None
    lock_path = state_path.with_suffix(".lock")
    lock_path.parent.mkdir(parents=True, exist_ok=True)
    fh = open(lock_path, "a+", encoding="utf-8")
    try:
        fcntl.flock(fh.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
        return "locked", fh
    except BlockingIOError:
        fh.close()
        return "busy", None


def run_once(
    *,
    repo: str,
    token: str,
    state_path: Path,
    now: datetime,
    dry_run: bool = False,
    summary: bool = True,
) -> dict:
    mode = window_mode(now)
    state = load_state(state_path)
    state.update({"repo": repo, "gpt_trigger": "NOT_IMPLEMENTED"})

    if mode == "OUTSIDE":
        result = {
            "result": "OUTSIDE_WINDOW",
            "mode": mode,
            "now": now.isoformat(),
            "state_changed": False,
        }
        if summary:
            _summary(
                [
                    "## QY-AUTO-001 monitor",
                    "",
                    f"- 本地时间：`{now.isoformat()}`（Asia/Taipei）",
                    f"- 窗口：`OUTSIDE`（08:00–22:30 之外不写入、不提交）",
                    f"- 结果：`OUTSIDE_WINDOW`",
                ]
            )
        return result

    candidate = fetch_candidate(repo, token)
    if candidate is None:
        result = {
            "result": "NO_UPDATE",
            "mode": mode,
            "now": now.isoformat(),
            "reason": "all recent commits ignored (bot/[skip-monitor])",
            "state_changed": False,
        }
        if summary:
            _summary(["## QY-AUTO-001 monitor", "", f"- 结果：`NO_UPDATE`（无候选提交）"])
        return result

    sha = candidate["sha"]
    state["last_seen_sha"] = sha
    if sha == state.get("last_processed_sha"):
        result = {
            "result": "NO_UPDATE",
            "mode": mode,
            "now": now.isoformat(),
            "sha": sha,
            "state_changed": False,
        }
        if summary:
            _summary(
                [
                    "## QY-AUTO-001 monitor",
                    "",
                    f"- 结果：`NO_UPDATE`（SHA 未变）",
                    f"- latest non-bot SHA：`{sha}`",
                    f"- last_processed_sha：`{state.get('last_processed_sha')}`",
                ]
            )
        return result

    detail = fetch_commit_detail(repo, sha, token)
    record = commit_record(detail)
    state["last_commit"] = record

    if mode == "WRAPUP":
        state.update(
            {
                "last_check_at": now.isoformat(),
                "last_result": "WRAPUP_DEFERRED",
                "pending_review_sha": sha,
                "pending_review_status": "DEFERRED_TO_NEXT_DAY",
            }
        )
        changed = True
        result = {
            "result": "WRAPUP_DEFERRED",
            "mode": mode,
            "now": now.isoformat(),
            "sha": sha,
            "state_changed": changed,
        }
    else:
        state.update(
            {
                "last_check_at": now.isoformat(),
                "last_result": "NEW_COMMIT",
                "last_processed_sha": sha,
                "pending_review_sha": sha,
                "pending_review_status": "GPT_REVIEW_PENDING",
            }
        )
        changed = True
        result = {
            "result": "NEW_COMMIT",
            "mode": mode,
            "now": now.isoformat(),
            "sha": sha,
            "state_changed": changed,
        }

    if changed and not dry_run:
        save_state_atomic(state_path, state)
    if summary:
        _summary(
            [
                "## QY-AUTO-001 monitor",
                "",
                f"- 本地时间：`{now.isoformat()}`（Asia/Taipei）",
                f"- 窗口：`{mode}`",
                f"- 结果：`{result['result']}`",
                f"- SHA：`{sha}`",
                f"- 父提交：`{', '.join(record['parent_shas']) or '(none)'}`",
                f"- 变更文件：{len(record['files'])} 个（截断：{record['files_truncated']}）",
                f"- pending_review_status：`{state['pending_review_status']}`",
                "- GPT 触发通道：`NOT_IMPLEMENTED`（Phase B/C 未实现，不得视为已唤醒 GPT）",
            ]
        )
    return result


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="QY-AUTO-001 Phase A repository monitor")
    parser.add_argument("--state", default="reports/automation/monitor_state.json")
    parser.add_argument("--repo", default=os.environ.get("GITHUB_REPOSITORY", ""))
    parser.add_argument("--token", default=os.environ.get("GITHUB_TOKEN", ""))
    parser.add_argument("--now", default=None, help="测试用 ISO 时间；默认当前 Asia/Taipei")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--no-lock", action="store_true")
    args = parser.parse_args(argv)

    if not args.repo:
        print("ERROR: --repo / GITHUB_REPOSITORY 为空", file=sys.stderr)
        return 2
    if not args.token:
        print("ERROR: GITHUB_TOKEN 未设置", file=sys.stderr)
        return 2

    state_path = Path(args.state)
    status, lock = ("unsupported", None) if args.no_lock else acquire_lock(state_path)
    if status == "busy":
        # 已有进程在写；本轮跳过，避免并发覆盖（Actions concurrency 亦会串行）。
        _summary(["## QY-AUTO-001 monitor", "", "- 结果：`CONCURRENT_SKIP`（状态文件被占用）"])
        return 0
    try:
        result = run_once(
            repo=args.repo,
            token=args.token,
            state_path=state_path,
            now=parse_now(args.now),
            dry_run=args.dry_run,
        )
    except urllib.error.HTTPError as exc:
        print(f"ERROR: GitHub API HTTP {exc.code}", file=sys.stderr)
        return 1
    except Exception as exc:  # noqa: BLE001 - 失败时不写状态，交给 Actions 报警
        print(f"ERROR: {type(exc).__name__}: {exc}", file=sys.stderr)
        return 1
    finally:
        if lock is not None:
            lock.close()
    print(json.dumps(result, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
