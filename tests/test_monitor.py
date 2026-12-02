#!/usr/bin/env python3
"""QY-AUTO-001 Phase A 单元测试（无网络、无真实令牌）。

运行：
    python tests/test_monitor.py -v
"""

from __future__ import annotations

import importlib.util
import json
import os
import sys
import tempfile
import unittest
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MOD_PATH = ROOT / "scripts" / "github_monitor.py"
spec = importlib.util.spec_from_file_location("github_monitor", MOD_PATH)
monitor = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(monitor)

TZ = monitor.TAIPEI


def tmpdir() -> str:
    base = Path(os.environ.get("QY_TEST_TMP", r"E:\tools\agent-scratch\2026-12-02"))
    if base.exists():
        base.mkdir(parents=True, exist_ok=True)
        return tempfile.mkdtemp(prefix="monitor-test-", dir=str(base))
    return tempfile.mkdtemp(prefix="monitor-test-")


def at(value: str) -> datetime:
    return datetime.fromisoformat(value).replace(tzinfo=TZ)


def fake_candidate(sha: str = "a" * 40) -> dict:
    return {
        "sha": sha,
        "author": {"login": "Hanxd2026"},
        "commit": {"message": "test commit", "committer": {"date": "2026-12-02T12:00:00Z"}},
        "html_url": "https://github.com/Hanxd2026/qiankun-64gua/commit/" + sha,
    }


def fake_detail(sha: str = "a" * 40) -> dict:
    return {
        "sha": sha,
        "parents": [{"sha": "b" * 40}],
        "commit": {"message": "test commit", "committer": {"date": "2026-12-02T12:00:00Z"}},
        "html_url": "https://github.com/Hanxd2026/qiankun-64gua/commit/" + sha,
        "files": [
            {"filename": "README.md", "status": "modified", "additions": 1, "deletions": 0},
        ],
    }


class WindowTests(unittest.TestCase):
    def test_boundaries(self):
        cases = {
            "2026-12-02T07:59:00+08:00": "OUTSIDE",
            "2026-12-02T08:00:00+08:00": "ACTIVE",
            "2026-12-02T22:29:00+08:00": "ACTIVE",
            "2026-12-02T22:30:00+08:00": "WRAPUP",
            "2026-12-02T22:59:00+08:00": "WRAPUP",
            "2026-12-02T23:00:00+08:00": "OUTSIDE",
        }
        for value, expected in cases.items():
            self.assertEqual(monitor.window_mode(at(value)), expected, value)

    def test_ignored_commits(self):
        bot = fake_candidate()
        bot["author"] = {"login": "github-actions[bot]"}
        self.assertTrue(monitor.is_ignored(bot))
        skip = fake_candidate()
        skip["commit"]["message"] = "chore(monitor): update state [skip-monitor]"
        self.assertTrue(monitor.is_ignored(skip))
        self.assertFalse(monitor.is_ignored(fake_candidate()))


class StateTests(unittest.TestCase):
    def setUp(self):
        self.dir = tmpdir()
        self.state_path = Path(self.dir) / "monitor_state.json"
        self.addCleanup(lambda: __import__("shutil").rmtree(self.dir, ignore_errors=True))

    def run_once(self, now: str, candidate: dict | None, detail: dict | None = None):
        fake_c = lambda repo, token: candidate  # noqa: E731
        fake_d = lambda repo, sha, token: detail or fake_detail(sha)  # noqa: E731
        old_c, old_d = monitor.fetch_candidate, monitor.fetch_commit_detail
        monitor.fetch_candidate, monitor.fetch_commit_detail = fake_c, fake_d
        try:
            return monitor.run_once(
                repo="Hanxd2026/qiankun-64gua",
                token="test-token-not-real",
                state_path=self.state_path,
                now=at(now),
                summary=False,
            )
        finally:
            monitor.fetch_candidate, monitor.fetch_commit_detail = old_c, old_d

    def test_outside_window_does_not_write(self):
        result = self.run_once("2026-12-02T07:59:00+08:00", fake_candidate())
        self.assertEqual(result["result"], "OUTSIDE_WINDOW")
        self.assertFalse(self.state_path.exists())

    def test_new_commit_registered(self):
        result = self.run_once("2026-12-02T09:00:00+08:00", fake_candidate())
        self.assertEqual(result["result"], "NEW_COMMIT")
        state = json.loads(self.state_path.read_text(encoding="utf-8"))
        self.assertEqual(state["last_processed_sha"], "a" * 40)
        self.assertEqual(state["pending_review_sha"], "a" * 40)
        self.assertEqual(state["pending_review_status"], "GPT_REVIEW_PENDING")
        self.assertEqual(state["gpt_trigger"], "NOT_IMPLEMENTED")
        self.assertEqual(state["last_commit"]["files"][0]["filename"], "README.md")

    def test_duplicate_sha_is_no_update(self):
        self.run_once("2026-12-02T09:00:00+08:00", fake_candidate())
        before = self.state_path.read_text(encoding="utf-8")
        result = self.run_once("2026-12-02T09:30:00+08:00", fake_candidate())
        self.assertEqual(result["result"], "NO_UPDATE")
        self.assertEqual(before, self.state_path.read_text(encoding="utf-8"))

    def test_wrapup_defers_without_processing(self):
        self.run_once("2026-12-02T09:00:00+08:00", fake_candidate())
        result = self.run_once("2026-12-02T22:30:00+08:00", fake_candidate("c" * 40))
        self.assertEqual(result["result"], "WRAPUP_DEFERRED")
        state = json.loads(self.state_path.read_text(encoding="utf-8"))
        self.assertEqual(state["last_processed_sha"], "a" * 40)  # 未前移，次日再处理
        self.assertEqual(state["pending_review_sha"], "c" * 40)
        self.assertEqual(state["pending_review_status"], "DEFERRED_TO_NEXT_DAY")

    def test_atomic_save_leaves_no_tmp(self):
        self.run_once("2026-12-02T09:00:00+08:00", fake_candidate())
        leftovers = list(self.state_path.parent.glob(".monitor_state.*.tmp"))
        self.assertEqual(leftovers, [])

    def test_lock_available_on_linux(self):
        if not hasattr(__import__("sys"), "platform") or sys.platform == "win32":
            self.skipTest("flock not available on Windows")
        status1, lock1 = monitor.acquire_lock(self.state_path)
        self.assertEqual(status1, "locked")
        status2, lock2 = monitor.acquire_lock(self.state_path)
        self.assertEqual(status2, "busy")
        if lock1:
            lock1.close()


if __name__ == "__main__":
    unittest.main(verbosity=2)
