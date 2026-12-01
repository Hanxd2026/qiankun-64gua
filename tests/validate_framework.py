#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""QY-TEAM-001 框架一致性校验器.

用途：对 qiankun-64gua 框架做结构性自检，输出 PASS/FAIL 与退出码。
证据等级：E3（可重复执行，结果稳定）。

运行：
    python tests/validate_framework.py
    python tests/validate_framework.py --log reports/validate_framework_2026-11-30.log
    python tests/validate_framework.py --self-test
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"

REQUIRED_DOCS = [
    "00_PROJECT_CHARTER.md",
    "01_TEAM_ROLES.md",
    "02_WORKFLOW.md",
    "03_PERMISSION_POLICY.md",
    "04_PRODUCT_ROADMAP.md",
    "05_TASK_TEMPLATE.md",
    "06_REVIEW_TEMPLATE.md",
    "07_ACCEPTANCE_POLICY.md",
    "08_CURRENT_STATUS.md",
    "09_DESIGN_PRINCIPLES.md",
    "10_DATA_STANDARD.md",
]

REQUIRED_SIDE_FILES = [
    "README.md",
    "docs/README.md",
    "docs/tasks/REGISTRY.md",
    "data/README.md",
    "design/README.md",
    "animation/README.md",
    "video/README.md",
    "game/README.md",
    "tests/README.md",
    "reports/README.md",
    "reports/_baseline.json",
    "tests/validate_framework.py",
]

FM_KEYS = ["doc_id", "title", "version", "date", "status", "owner", "reviewer", "approver", "scope"]
ALLOWED_STATUS = {"REVIEW_PENDING", "DRAFT", "APPROVED", "SUPERSEDED"}
STATES = ["BACKLOG", "SPEC_READY", "APPROVAL_PENDING", "IMPLEMENTING",
          "REVIEW_PENDING", "ACCEPTED", "HOLD", "REJECTED"]

SECRET_PATTERNS = [
    re.compile(r"sk-[A-Za-z0-9]{16,}"),
    re.compile(r"shpat_[A-Za-z0-9]{8,}"),
    re.compile(r"ghp_[A-Za-z0-9]{20,}"),
    re.compile(r"AKIA[0-9A-Z]{16}"),
    re.compile(r"BEGIN (RSA |EC |OPENSSH )?PRIVATE KEY"),
    re.compile(r"(?i)(password|passwd|secret)\s*[:=]\s*['\"]?[A-Za-z0-9_\-]{8,}"),
]

failures: list[str] = []
checks: list[tuple[str, bool, str]] = []


def ok(name: str, detail: str = "") -> None:
    checks.append((name, True, detail))


def fail(name: str, detail: str) -> None:
    checks.append((name, False, detail))
    failures.append(f"{name}: {detail}")


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8-sig", errors="replace")


def parse_frontmatter(text: str) -> dict | None:
    if not text.startswith("---"):
        return None
    parts = text.split("---", 2)
    if len(parts) < 3:
        return None
    data: dict[str, str] = {}
    for line in parts[1].splitlines():
        line = line.strip()
        if not line or line.startswith("#") or ":" not in line:
            continue
        key, _, val = line.partition(":")
        data[key.strip()] = val.strip().strip('"').strip("'")
    return data


# ---------------------------------------------------------------- checks

def check_required_files() -> None:
    missing = []
    for name in REQUIRED_DOCS:
        p = DOCS / name
        if not p.is_file():
            missing.append(f"docs/{name}")
    for name in REQUIRED_SIDE_FILES:
        p = ROOT / name
        if not p.is_file():
            missing.append(name)
    if missing:
        fail("required_files", "缺少: " + ", ".join(missing))
    else:
        ok("required_files", f"{len(REQUIRED_DOCS) + len(REQUIRED_SIDE_FILES)} 个文件齐全")


def check_frontmatter() -> None:
    targets = [DOCS / n for n in REQUIRED_DOCS] + [ROOT / "README.md", DOCS / "README.md",
               DOCS / "tasks/REGISTRY.md", ROOT / "data/README.md", ROOT / "design/README.md",
               ROOT / "animation/README.md", ROOT / "video/README.md", ROOT / "game/README.md",
               ROOT / "tests/README.md", ROOT / "reports/README.md"]
    bad = []
    seen_ids: dict[str, str] = {}
    for p in targets:
        if not p.is_file():
            continue
        text = read_text(p)
        fm = parse_frontmatter(text)
        rel = p.relative_to(ROOT).as_posix()
        if fm is None:
            bad.append(f"{rel}: 无 frontmatter")
            continue
        miss = [k for k in FM_KEYS if not fm.get(k)]
        if miss:
            bad.append(f"{rel}: 缺键 {miss}")
        if fm.get("status") not in ALLOWED_STATUS:
            bad.append(f"{rel}: status={fm.get('status')} 非法")
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", fm.get("date", "")):
            bad.append(f"{rel}: date 格式应为 YYYY-MM-DD")
        did = fm.get("doc_id", "")
        if did in seen_ids and seen_ids[did] != rel:
            bad.append(f"{rel}: doc_id 重复 ({did})")
        seen_ids[did] = rel
    if bad:
        fail("frontmatter", "; ".join(bad[:8]))
    else:
        ok("frontmatter", f"{len(targets)}/{len(targets)} 通过（键/状态/日期/doc_id 唯一）")


def check_signed_and_changelog() -> None:
    bad = []
    for name in REQUIRED_DOCS:
        p = DOCS / name
        if not p.is_file():
            continue
        text = read_text(p)
        tail = "\n".join(text.splitlines()[-8:])
        if "签署：" not in tail:
            bad.append(f"docs/{name}: 文末缺签署行")
        if "变更记录" not in text:
            bad.append(f"docs/{name}: 缺变更记录")
    if bad:
        fail("signature_changelog", "; ".join(bad[:8]))
    else:
        ok("signature_changelog", "11 份文档均有签署行与变更记录")


def check_index() -> None:
    p = DOCS / "README.md"
    if not p.is_file():
        fail("docs_index", "docs/README.md 不存在")
        return
    text = read_text(p)
    missing = [n for n in REQUIRED_DOCS if n not in text]
    if missing:
        fail("docs_index", "索引缺: " + ", ".join(missing))
    else:
        ok("docs_index", "11 份文档全部登记于 docs/README.md")


def check_state_machine() -> None:
    bad = []
    for name in ["02_WORKFLOW.md", "05_TASK_TEMPLATE.md"]:
        p = DOCS / name
        if not p.is_file():
            bad.append(f"docs/{name} 不存在")
            continue
        text = read_text(p)
        miss = [s for s in STATES if s not in text]
        if miss:
            bad.append(f"docs/{name} 缺状态 {miss}")
    if bad:
        fail("state_machine", "; ".join(bad))
    else:
        ok("state_machine", "8 个状态在 02/05 中完整出现")


def check_task_registry() -> None:
    reg = DOCS / "tasks/REGISTRY.md"
    if not reg.is_file():
        fail("task_registry", "REGISTRY.md 不存在")
        return
    text = read_text(reg)
    problems = []
    if "QY-FRM-001" not in text:
        problems.append("未登记 QY-FRM-001")
    task_files = sorted((DOCS / "tasks").glob("*.md"))
    task_files = [p for p in task_files if p.name != "REGISTRY.md"]
    if not task_files:
        problems.append("docs/tasks/ 下无任务单文件")
    required_fields = ["task_id", "status", "验收条件", "测试证据", "GPT 审查意见", "用户批准状态"]
    for p in task_files:
        t = read_text(p)
        for f in required_fields:
            if f not in t:
                problems.append(f"{p.name} 缺字段 {f}")
    if problems:
        fail("task_registry", "; ".join(problems[:8]))
    else:
        ok("task_registry", f"登记簿 + {len(task_files)} 份任务单字段齐全")


def check_write_scope_relative() -> None:
    bad = []
    for name in ["03_PERMISSION_POLICY.md", "05_TASK_TEMPLATE.md"] + [
        "docs/tasks/" + p.name for p in sorted((DOCS / "tasks").glob("*.md"))
    ]:
        p = ROOT / name
        if not p.is_file():
            continue
        for m in re.finditer(r"write_scope\s*[:：]\s*([^\n|]+)", read_text(p)):
            val = m.group(1)
            if re.search(r"[A-Za-z]:\\", val) or val.strip().startswith("/"):
                bad.append(f"{name}: write_scope 含绝对路径 → {val[:60]}")
    if bad:
        fail("write_scope", "; ".join(bad[:5]))
    else:
        ok("write_scope", "write_scope 均为项目根相对路径（未出现盘符绝对路径）")


def check_secrets() -> None:
    hits = []
    for p in ROOT.rglob("*"):
        if not p.is_file() or p.suffix.lower() not in {".md", ".py", ".json", ".txt", ".yaml", ".yml"}:
            continue
        if ".git" in p.parts:
            continue
        text = read_text(p)
        for pat in SECRET_PATTERNS:
            for m in pat.finditer(text):
                line_no = text[: m.start()].count("\n") + 1
                hits.append(f"{p.relative_to(ROOT).as_posix()}:{line_no}")
    if hits:
        fail("secrets", "疑似凭据命中: " + ", ".join(hits[:8]))
    else:
        ok("secrets", "未发现明文凭据特征（sk-/shpat_/ghp_/AKIA/私钥/password=）")


def check_baseline_json() -> None:
    import json
    p = ROOT / "reports/_baseline.json"
    try:
        data = json.loads(read_text(p))
        assert data.get("git", {}).get("head")
        assert len(data.get("files", [])) >= 5
        ok("baseline_json", f"基线可解析：{len(data['files'])} 个文件 + git HEAD")
    except Exception as exc:  # noqa: BLE001
        fail("baseline_json", f"解析失败: {exc}")


# ---------------------------------------------------------------- self-test

def self_test() -> int:
    """负向用例：删掉一个必填 frontmatter 键，解析结果必须报告缺失。"""
    src = DOCS / "00_PROJECT_CHARTER.md"
    text = read_text(src).replace("reviewer: GPT\n", "", 1)
    fm = parse_frontmatter(text)
    detected = fm is not None and any(not fm.get(k) for k in FM_KEYS)
    if detected:
        print("SELF-TEST: PASS (缺失 frontmatter 键可被检出)")
        return 0
    print("SELF-TEST: FAIL (负向用例未被检出)")
    return 1


# ---------------------------------------------------------------- main

def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--log", default="", help="将输出同时写入该文件（相对项目根或绝对路径）")
    ap.add_argument("--self-test", action="store_true")
    args = ap.parse_args()

    if args.self_test:
        return self_test()

    lines: list[str] = []
    lines.append(f"=== QY framework validator v1.0  root={ROOT} ===")

    for fn in (check_required_files, check_frontmatter, check_signed_and_changelog,
               check_index, check_state_machine, check_task_registry,
               check_write_scope_relative, check_secrets, check_baseline_json):
        fn()

    for name, passed, detail in checks:
        status = "OK" if passed else "FAIL"
        lines.append(f"CHECK {name:<22} {status}  {detail}")
        print(lines[-1])

    summary = f"RESULT: {'PASS' if not failures else 'FAIL'} ({len(failures)} failures, {len(checks)} checks)"
    lines.append(summary)
    print(summary)
    if failures:
        lines.append("--- failures ---")
        for f in failures:
            lines.append("- " + f)
            print("- " + f)

    if args.log:
        log_path = Path(args.log)
        if not log_path.is_absolute():
            log_path = ROOT / log_path
        log_path.parent.mkdir(parents=True, exist_ok=True)
        log_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
        print(f"log written: {log_path}")

    return 0 if not failures else 1


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
