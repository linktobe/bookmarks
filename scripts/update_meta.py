#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""update_meta —— 用 GitHub API 刷新条目里会过期的两个字段。

条目 frontmatter 里的 `gh_stars` 与 `pushed` 是收录那一刻的快照，仓库一有新
提交就会失真。这个脚本把最新的星标数与最近提交日期取回来，写到
data/repo-meta.json，由 src/build.py 在渲染时覆盖快照值。

只读 GitHub，不改动仓库里的任何 .md；产物与 data/link-status.json 一样属于
本地状态，不进版本库。

用法：
    GITHUB_TOKEN=... python scripts/update_meta.py [--force]
同一个仓库 12 小时内至多查一次，窗口内沿用上次结果；--force 可忽略这个窗口。
没有 GITHUB_TOKEN 时只打印提示并退出，构建会退回 frontmatter 的快照值。
"""
from __future__ import annotations

import json
import os
import re
import sys
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent
ENTRIES = ROOT / "entries"
OUT = ROOT / "data" / "repo-meta.json"

TOKEN = (os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN") or "").strip()
STALE_DAYS = 180          # 超过这个天数没有提交，维护活跃需要重新判定
MAX_AGE_HOURS = 12        # 同一个仓库 12 小时内至多查一次
WORKERS = 8
TIMEOUT = 20
REPO_RE = re.compile(r"^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$")


def parse_pushed(value) -> datetime | None:
    """解析 YYYY-MM-DD；格式不对（缓存损坏/上游变更）返回 None 跳过，不崩整站。"""
    if not isinstance(value, str) or not value.strip():
        return None
    try:
        return datetime.strptime(value.strip()[:10], "%Y-%m-%d").replace(tzinfo=timezone.utc)
    except ValueError:
        return None


def summarize_stale(result: dict, alive_met: dict, limit: datetime) -> tuple[list[str], list[str], list[str]]:
    """按条目逐个算 stale/lapsed/revived；返回拼好的提示行。

    2026-12-19 的崩溃根源在这里：stale 元素是 "日期 slug" 字符串，
    旧代码的 lapsed 生成器却拿这个字符串去查 result[s]，KeyError。
    这里统一以 slug 为键直接从 result 取值，坏数据（非 dict、日期读不懂）跳过。
    """
    stale, lapsed, revived = [], [], []
    for slug, info in result.items():
        if not isinstance(info, dict):
            continue
        pushed = parse_pushed(info.get("pushed"))
        if pushed is None:
            continue
        line = f"{info['pushed']} {slug}"
        if pushed < limit:
            stale.append(line)
            if alive_met.get(slug, False):
                lapsed.append(line)
        elif not alive_met.get(slug, True):
            revived.append(line)
    return sorted(stale), sorted(lapsed), sorted(revived)


def read_repo(path: Path) -> tuple[str, bool]:
    """返回（仓库全名, 维护活跃是否判为通过）。"""
    text = path.read_text(encoding="utf-8", errors="replace")
    m = re.search(r"^---\s*$.*?^repo:\s*(\S+)\s*$", text, re.S | re.M)
    met = re.search(r"^met:\s*(.+)$", text, re.M)
    alive = bool(met and "维护活跃" in met.group(1))
    return (m.group(1) if m else ""), alive


def fetch(repo: str) -> dict:
    parts = (repo or "").split("/")
    if (not REPO_RE.match(repo or "") or len(parts) != 2
            or any(not p or p.startswith(".") for p in parts)):
        raise ValueError(f"invalid repo: {repo!r}")
    req = urllib.request.Request(
        f"https://api.github.com/repos/{quote(repo, safe='/')}",
        headers={
            "Authorization": f"Bearer {TOKEN}",
            "Accept": "application/vnd.github+json",
            "User-Agent": "bookmarks-meta",
            "X-GitHub-Api-Version": "2022-11-28",
        },
    )
    with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
        data = json.loads(resp.read())
    if not isinstance(data, dict):
        raise ValueError("unexpected API response")
    try:
        stars = int(data.get("stargazers_count") or 0)
    except (TypeError, ValueError):
        stars = 0
    license_obj = data.get("license")
    license_id = license_obj.get("spdx_id") or "" if isinstance(license_obj, dict) else ""
    return {
        "stars": stars,
        "pushed": str(data.get("pushed_at") or "")[:10],
        "archived": bool(data.get("archived")),
        "license": license_id,
    }


def load_previous() -> dict:
    try:
        payload = json.loads(OUT.read_text(encoding="utf-8"))
    except (FileNotFoundError, json.JSONDecodeError, UnicodeDecodeError):
        return {}
    if not isinstance(payload, dict):
        return {}
    repos = payload.get("repos", {})
    if not isinstance(repos, dict):
        return {}
    return {slug: info for slug, info in repos.items() if isinstance(info, dict)}


def hours_since(info: dict | None) -> float | None:
    """上次检查距现在多少小时；没有记录或读不懂返回 None。"""
    if not isinstance(info, dict):
        return None
    stamp = info.get("checked_at") or ""
    if not isinstance(stamp, str):
        return None
    try:
        when = datetime.fromisoformat(stamp)
    except (TypeError, ValueError):
        return None
    if when.tzinfo is None:
        return None
    return (datetime.now(timezone.utc) - when.astimezone(timezone.utc)).total_seconds() / 3600


def main() -> int:
    if not TOKEN:
        print("未设置 GITHUB_TOKEN，跳过元数据刷新，沿用 frontmatter 快照。")
        return 0

    slugs = {}
    alive_met = {}
    for path in sorted(ENTRIES.glob("*.md")):
        repo, alive = read_repo(path)
        if repo:
            slugs[path.stem] = repo
            alive_met[path.stem] = alive
    if not slugs:
        print("entries/ 下没有带 repo 的条目。")
        return 0

    previous = load_previous()
    result = dict(previous)
    failed = []
    archived = []
    force = "--force" in sys.argv[1:]
    stamp = datetime.now(timezone.utc).isoformat(timespec="seconds")

    pending = []
    skipped = 0
    for slug, repo in slugs.items():
        old = previous.get(slug)
        age = hours_since(old)
        if (not force and old and old.get("repo") == repo
                and age is not None and age < MAX_AGE_HOURS):
            skipped += 1
            continue
        pending.append((slug, repo))

    def work(item):
        slug, repo = item
        try:
            return slug, repo, fetch(repo), None
        except urllib.error.HTTPError as exc:
            return slug, repo, None, f"HTTP {exc.code}"
        except Exception as exc:                       # noqa: BLE001
            return slug, repo, None, type(exc).__name__

    with ThreadPoolExecutor(max_workers=WORKERS) as pool:
        for slug, repo, info, err in pool.map(work, pending):
            if info is None:
                failed.append(f"{slug}({err})")
                continue
            info["repo"] = repo
            info["checked_at"] = stamp
            result[slug] = info
            if info["archived"]:
                archived.append(slug)

    OUT.parent.mkdir(parents=True, exist_ok=True)
    tmp = OUT.with_name(OUT.name + ".tmp")
    tmp.write_text(json.dumps({
        "updated_at": stamp,
        "repos": result,
    }, ensure_ascii=False, indent=1, sort_keys=True), encoding="utf-8")
    tmp.replace(OUT)

    changed = 0
    for slug, info in result.items():
        old = previous.get(slug) or {}
        if old.get("pushed") != info.get("pushed") or old.get("stars") != info.get("stars"):
            if old:
                changed += 1

    limit = datetime.now(timezone.utc) - timedelta(days=STALE_DAYS)
    stale, lapsed, revived = summarize_stale(result, alive_met, limit)

    print(f"刷新 {len(pending) - len(failed)}/{len(slugs)} 个仓库"
          f"（跳过 {skipped} 个未满 {MAX_AGE_HOURS} 小时的；相对上次变化 {changed} 条）")
    if failed:
        print("失败：" + " ".join(failed))
    if archived:
        print("已归档：" + " ".join(archived))
    if stale:
        print(f"超过 {STALE_DAYS} 天没有提交：{len(stale)} 条")
        for line in stale:
            print("  " + line)
    if lapsed:
        print("「维护活跃」判为通过但已过期，需要复核：")
        for line in lapsed:
            print("  " + line)
    if revived:
        print("「维护活跃」判为不通过但最近有提交，需要复核：")
        for line in revived:
            print("  " + line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
