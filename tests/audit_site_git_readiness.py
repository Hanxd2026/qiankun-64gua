#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""QY-GIT-001 只读审计：站点源码 GitHub 接入就绪度.

严格只读：不执行 git init/add/commit/push，不写仓库内任何文件。
git 命令统一加 --no-optional-locks，避免刷新 .git/index。
所有命中只输出「路径:行号:模式标签」，绝不输出命中值本身。
"""

from __future__ import annotations

import re
import subprocess
from pathlib import Path

REPO = Path(r"D:\AI 易经大数据决策系统\qiankun-youshu")

GIT = ["git", "--no-optional-locks", "-C", str(REPO)]


def run(args: list[str]) -> tuple[int, str]:
    p = subprocess.run(args, capture_output=True, text=True, encoding="utf-8", errors="replace")
    return p.returncode, (p.stdout or "") + (p.stderr or "")


def section(title: str) -> None:
    print("\n" + "=" * 70)
    print("## " + title)
    print("=" * 70)


section("0. 仓库定位")
print("exists:", REPO.exists())
print("is_dir:", REPO.is_dir())
for args in (["rev-parse", "--show-toplevel"], ["rev-parse", "--abbrev-ref", "HEAD"],
             ["rev-parse", "HEAD"], ["log", "-5", "--oneline", "--decorate"]):
    code, out = run(GIT + args)
    print("$ git " + " ".join(args) + f"  (exit {code})")
    print(out.strip()[:2000])

section("1. 远程仓库")
code, out = run(GIT + ["remote", "-v"])
print("$ git remote -v (exit %d)" % code)
print(out.strip() if out.strip() else "(无远程仓库)")
code, out = run(GIT + ["config", "--get", "remote.origin.url"])
print("origin.url:", out.strip() if out.strip() else "(未配置)")

section("2. 工作区状态（--no-optional-locks）")
code, out = run(GIT + ["status", "--porcelain=v1"])
print("$ git status --porcelain (exit %d)" % code)
lines = [ln for ln in out.splitlines() if ln.strip()]
tracked_mod = [ln for ln in lines if not ln.startswith("??")]
untracked = [ln for ln in lines if ln.startswith("??")]
print(f"总条目={len(lines)}  已跟踪改动={len(tracked_mod)}  未跟踪={len(untracked)}")
print("-- 已跟踪改动（前 60）--")
for ln in tracked_mod[:60]:
    print(ln)
print(f"-- 未跟踪（前 60 / 共 {len(untracked)}）--")
for ln in untracked[:60]:
    print(ln)
code, out = run(GIT + ["stash", "list"])
print("stash:", out.strip() if out.strip() else "(无)")

section("3. .gitignore")
gi = REPO / ".gitignore"
print("exists:", gi.exists(), "bytes:", gi.stat().st_size if gi.exists() else 0)
if gi.exists():
    print(gi.read_text(encoding="utf-8-sig", errors="replace"))

section("4. 文件规模")
code, out = run(GIT + ["ls-files"])
tracked = [x for x in out.splitlines() if x.strip()]
print("tracked_files:", len(tracked))
code, out = run(GIT + ["ls-files", "-z"])
raw = subprocess.run(GIT + ["ls-files", "-z"], capture_output=True).stdout
paths = [p for p in raw.split(b"\x00") if p]
sizes = []
for b in paths:
    rel = b.decode("utf-8", errors="replace")
    p = REPO / rel
    try:
        sizes.append((p.stat().st_size, rel))
    except OSError:
        pass
total = sum(s for s, _ in sizes)
print(f"tracked_total_bytes={total} ({total/1024/1024:.2f} MB)")
print("-- tracked 文件 > 1 MB（前 15）--")
for s, rel in sorted(sizes, reverse=True)[:15]:
    if s > 1024 * 1024:
        print(f"{s/1024/1024:8.2f} MB  {rel}")

for d, label in [("node_modules", "node_modules"), ("dist", "dist"), (".wrangler", ".wrangler"),
                 (".tmp", ".tmp"), ("_tmp", "_tmp"), (".vscode", ".vscode")]:
    p = REPO / d
    print(f"dir {label}: exists={p.exists()}")

section("5. 敏感文件名（只报名字与风险，不读内容）")
name_patterns = [
    (re.compile(r"^\.env"), "env 文件", "高"),
    (re.compile(r"^\.dev\.vars"), "Cloudflare 本地密钥", "高"),
    (re.compile(r"\.(pem|p12|pfx|key)$", re.I), "私钥/证书", "高"),
    (re.compile(r"(credential|secret|token|password)", re.I), "凭据类命名", "中"),
    (re.compile(r"^wrangler\.toml$", re.I), "Cloudflare 配置（含 account/db id）", "中"),
    (re.compile(r"\.sql$", re.I), "SQL（可能含种子/生产数据）", "中"),
    (re.compile(r"(backup|bak)(\.|$)", re.I), "备份文件", "中"),
]
found = []
for p in REPO.rglob("*"):
    if not p.is_file():
        continue
    parts = set(p.relative_to(REPO).parts)
    if parts & {"node_modules", ".git", "dist"}:
        continue
    for pat, label, risk in name_patterns:
        if pat.search(p.name):
            try:
                size = p.stat().st_size
            except OSError:
                size = -1
            found.append((risk, label, p.relative_to(REPO).as_posix(), size))
            break
print(f"命中 {len(found)} 个（按风险排序）")
for risk, label, rel, size in sorted(found):
    print(f"[{risk}] {label:24s} {size:>10} B  {rel}")

section("6. 内容模式扫描（只报路径:行号:标签）")
CONTENT_PATTERNS = [
    (re.compile(r"sk-[A-Za-z0-9]{16,}"), "openai_style_key"),
    (re.compile(r"shpat_[A-Za-z0-9]{8,}"), "shopify_admin_token"),
    (re.compile(r"shpss_[A-Za-z0-9]{8,}"), "shopify_secret"),
    (re.compile(r"ghp_[A-Za-z0-9]{20,}"), "github_pat"),
    (re.compile(r"AKIA[0-9A-Z]{16}"), "aws_key"),
    (re.compile(r"AIza[0-9A-Za-z_\-]{30,}"), "google_api_key"),
    (re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"), "private_key_block"),
    (re.compile(r"(?i)(cloudflare_api_token|cf_api_token)\s*[:=]\s*['\"]?[A-Za-z0-9_\-]{20,}"), "cf_token_assignment"),
    (re.compile(r"(?i)client_secret\s*[:=]\s*['\"][^'\"]{8,}"), "client_secret_assignment"),
    (re.compile(r"(?i)api[_-]?key\s*[:=]\s*['\"][A-Za-z0-9_\-]{16,}"), "api_key_assignment"),
    (re.compile(r"(?i)password\s*[:=]\s*['\"][^'\"]{6,}"), "password_assignment"),
    (re.compile(r"Bearer\s+[A-Za-z0-9\-_.]{20,}"), "bearer_token"),
]
TEXT_EXT = {".js", ".mjs", ".cjs", ".ts", ".json", ".toml", ".yaml", ".yml", ".env",
            ".md", ".sh", ".html", ".vue", ".sql", ".txt"}
SKIP_DIRS = {"node_modules", ".git", "dist", ".wrangler", ".tmp", "_tmp",
             "public/library", "docs/影像", "_取证"}
hits = []
scanned = 0
for rel in tracked:
    p = REPO / rel
    if p.suffix.lower() not in TEXT_EXT:
        continue
    if any(rel.startswith(s + "/") for s in SKIP_DIRS):
        continue
    try:
        if p.stat().st_size > 1024 * 1024:
            continue
        text = p.read_text(encoding="utf-8-sig", errors="replace")
    except OSError:
        continue
    scanned += 1
    for pat, label in CONTENT_PATTERNS:
        for m in pat.finditer(text):
            line_no = text[: m.start()].count("\n") + 1
            hits.append((rel, line_no, label))
print(f"扫描 tracked 文本文件 {scanned} 个；命中 {len(hits)} 处")
for rel, line_no, label in hits[:60]:
    print(f"{rel}:{line_no}:{label}")
if not hits:
    print("(无命中；不代表绝对安全，见报告「未验证」)")

section("7. 关键配置文件存在性（只看是否存在/大小）")
for rel in ["package.json", "wrangler.toml", "schema.sql", "index.html", "CLAUDE.md",
            "_WRITE_POLICY.md", "deploy.sh", "vite.config.js", ".gitignore"]:
    p = REPO / rel
    print(f"{rel:24s} exists={p.exists()} bytes={p.stat().st_size if p.exists() else 0}")

section("8. 命中分级（不输出命中值）")
TEST_MARK = re.compile(r"(test|fake|dummy|example|mock|placeholder|your[_-]?|xxx|123456|abc123|changeme)", re.I)
for rel, line_no, label in hits:
    p = REPO / rel
    try:
        line = p.read_text(encoding="utf-8-sig", errors="replace").splitlines()[line_no - 1]
    except (OSError, IndexError):
        line = ""
    m = None
    for pat, lab in CONTENT_PATTERNS:
        if lab != label:
            continue
        mm = pat.search(line)
        if mm:
            m = mm
            break
    value = m.group(0) if m else ""
    COMMON = {"password", "passwort", "mot de passe", "contraseña", "密码", "密碼", "パスワード"}
    bare = value.strip("'\"").strip().lower()
    if "process.env" in line or "${" in line:
        verdict = "env_reference（引用环境变量，非明文）"
    elif bare in COMMON or (re.search(r"[\u4e00-\u9fff]", value) and len(value) <= 24):
        verdict = "ui_copy（界面文案/中文字段，非凭据）"
    elif TEST_MARK.search(value) or TEST_MARK.search(line):
        verdict = "test_fixture（测试/示例值，需抽验）"
    elif len(value) < 12:
        verdict = "weak（长度不足，低风险）"
    else:
        verdict = "needs_manual_review（需人工确认是否真实凭据）"
    print(f"{rel}:{line_no}:{label} -> {verdict}")

section("9. 仓库体积与 Cloudflare 配置键名")
code, out = run(GIT + ["count-objects", "-vH"])
print(out.strip())
wt = REPO / "wrangler.toml"
if wt.exists():
    keys = re.findall(r"(?m)^\s*([A-Za-z_][A-Za-z0-9_]*)\s*=", wt.read_text(encoding="utf-8-sig", errors="replace"))
    print("wrangler.toml 顶层键名（不打印值）:", ", ".join(sorted(set(keys))) or "(无)")
wr = REPO / ".wrangler"
if wr.exists():
    print(".wrangler/ 顶层条目:", ", ".join(sorted(p.name for p in wr.iterdir()))[:500])

section("10. 种子 SQL 统计（不打印内容）")
seed = REPO / "_seed_codes.sql"
if seed.exists():
    txt = seed.read_text(encoding="utf-8-sig", errors="replace")
    print("含 INSERT:", bool(re.search(r"(?i)\binsert\s+into\b", txt)))
    print("单引号长串数量（近似兑换码条数）:", len(re.findall(r"'[A-Za-z0-9]{8,}'", txt)))
    print("行数:", len(txt.splitlines()))
