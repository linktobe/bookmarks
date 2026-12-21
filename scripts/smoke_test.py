#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""smoke_test —— 发布前冒烟检查（10 项清单），全部通过退出码 0，否则 1。

用法：
    python scripts/smoke_test.py                 # 本地构建 + 本地临时服务检查（发布前）
    python scripts/smoke_test.py --skip-build    # 跳过构建，用现有 public/ 检查
    python scripts/smoke_test.py --url https://linktobe.github.io/bookmarks/
                                                 # 对线上站点复查（不构建、不起本地服务）
    python scripts/smoke_test.py --seed 42       # 固定随机抽样，保证可复现

只用标准库。第 5 项搜索/筛选无浏览器时用「页面含搜索框与筛选脚本 + 卡片
data-search/data-tags 属性模拟筛选」近似验证；第 9 项移动端无横向溢出用
viewport + CSS 固定宽度的启发式检查，真实布局仍以浏览器为准。
"""
from __future__ import annotations

import argparse
import functools
import html as html_module
import http.server
import os
import random
import re
import subprocess
import sys
import threading
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PUBLIC = ROOT / "public"
sys.path.insert(0, str(ROOT / "src"))
import build as site_build  # noqa: E402

TIMEOUT = 15
RESULTS: list[tuple[str, bool, str]] = []


def report(name: str, ok: bool, detail: str = "") -> None:
    RESULTS.append((name, ok, detail))
    print(f"[{'PASS' if ok else 'FAIL'}] {name}" + (f" — {detail}" if detail else ""))


def fetch(url: str) -> tuple[int, str]:
    """返回 (状态码, 正文)；HTTP 错误也按状态码返回正文，不抛异常。"""
    try:
        with urllib.request.urlopen(url, timeout=TIMEOUT) as resp:
            return resp.status, resp.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as exc:
        return exc.code, exc.read().decode("utf-8", "replace")
    except Exception as exc:                       # noqa: BLE001
        return 0, f"{type(exc).__name__}: {exc}"


def hrefs_of(markup: str) -> list[str]:
    return re.findall(r'href="([^"]+)"', markup)


def is_internal(href: str) -> bool:
    return not href.startswith(("http://", "https://", "mailto:", "#", "data:"))


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):                 # 静默本地服务日志
        pass


SECRET_PATTERNS = [
    re.compile(r"gh[pousr]_[A-Za-z0-9]{20,}"),
    re.compile(r"github_pat_[A-Za-z0-9_]{20,}"),
    re.compile(r"\bsk-(?:proj-)?[A-Za-z0-9_-]{32,}"),
    re.compile(r"AKIA[0-9A-Z]{16}"),
    re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    re.compile(r"Bearer [A-Za-z0-9_\-]{20,}"),
]


def scan_secrets(name_text_pairs: list[tuple[str, str]]) -> list[str]:
    hits: list[str] = []
    literals = [v for v in (os.environ.get("GITHUB_TOKEN"), os.environ.get("GH_TOKEN"))
                if v and len(v) >= 12]
    for name, text in name_text_pairs:
        for literal in literals:
            if literal in text:
                hits.append(f"{name}: 含环境变量令牌明文")
        for pat in SECRET_PATTERNS:
            if pat.search(text):
                hits.append(f"{name}: 命中模式 {pat.pattern[:36]}")
    return hits


def run_checks(base: str, rng: random.Random, local_mode: bool) -> None:
    base = base if base.endswith("/") else base + "/"

    def get(path: str) -> tuple[int, str, str]:
        url = urllib.parse.urljoin(base, path)
        status, body = fetch(url)
        return status, body, url

    # 2. 首页 200，导航可点
    status, home, _ = get("")
    nav_targets = [h for h in hrefs_of(home) if is_internal(h)]
    p_links = [h for h in nav_targets if h.startswith("p/")]
    nav_ok = status == 200 and "web.html" in nav_targets and len(p_links) > 0
    nav_detail = f"首页 {status}，站内链接 {len(nav_targets)}（详情 {len(p_links)}）"
    if nav_ok:
        bad = []
        for target in ["web.html"] + p_links[:5]:
            s, _, _ = get(target)
            if s != 200:
                bad.append(f"{target}={s}")
        nav_ok = not bad
        if bad:
            nav_detail += f"；抽查失败 {bad}"
    report("2. 首页 200 且导航可点", nav_ok, nav_detail)

    # 3. 随机抽 3 个条目页：200 且正文完整
    entries = site_build.load_entries()
    sites = site_build.load_sites()
    pool = ([e["slug"] for e in entries], "p/")
    samples = rng.sample(pool[0], min(3, len(pool[0])))
    detail_ok, detail_notes = True, []
    for slug in samples:
        s, body, _ = get(f"p/{urllib.parse.quote(slug, safe='')}.html")
        complete = s == 200 and "</html>" in body and "<article" in body and "<h1" in body and len(body) > 1000
        detail_ok = detail_ok and complete
        detail_notes.append(f"{slug}:{s}/{'完整' if complete else '不完整'}")
    report("3. 随机抽 3 个条目页完整", detail_ok, "，".join(detail_notes))

    # 4. 列表 → 详情 → 返回，链路不断（开源与私藏各一条）
    chain_ok, chain_notes = True, []
    for kind, listing_path, first_slug in (
        ("开源", "", sorted(e["slug"] for e in entries)[0] if entries else ""),
        ("私藏", "web.html", sorted(s["slug"] for s in sites)[0] if sites else ""),
    ):
        if not first_slug:
            continue
        folder = "p" if kind == "开源" else "w"
        detail_path = f"{folder}/{urllib.parse.quote(first_slug, safe='')}.html"
        _, listing_body, _ = get(listing_path)
        forward = detail_path in hrefs_of(listing_body)
        s, detail_body, detail_url = get(detail_path)
        m = re.search(r'<a class="back" href="([^"]+)"', detail_body)
        back_ok = False
        if m:
            back_url = urllib.parse.urljoin(detail_url, m.group(1))
            back_ok, _ = fetch(back_url)
            back_ok = back_ok == 200
        ok = forward and s == 200 and back_ok
        chain_ok = chain_ok and ok
        chain_notes.append(f"{kind} {first_slug}: 列表直链={forward} 详情={s} 返回={back_ok}")
    report("4. 列表→详情→返回链路", chain_ok, "；".join(chain_notes))

    # 5. 搜索/筛选（无浏览器时的近似验证）
    cards = re.findall(r'<article class="card".*?</article>', home, re.S)
    searches = [html_module.unescape(m) for m in re.findall(r'data-search="([^"]*)"', home)]
    tag_sets = [html_module.unescape(m) for m in re.findall(r'data-tags="([^"]*)"', home)]
    has_js_filter = "getElementById('q')" in home and 'id="q"' in home and 'id="grid"' in home
    sim_ok = False
    if entries and searches:
        keyword = entries[0]["title"].lower()
        sim_ok = any(keyword in s for s in searches)
    tag_sim_ok = False
    if tag_sets and tag_sets[0].split():
        tag = tag_sets[0].split()[0]
        tag_sim_ok = any(tag in t.split() for t in tag_sets)
    report("5. 搜索/筛选可用", has_js_filter and sim_ok and tag_sim_ok and len(cards) == len(entries),
           f"搜索框与筛选脚本={'有' if has_js_filter else '无'}；卡片 {len(cards)}/{len(entries)}；"
           f"关键词模拟={'通' if sim_ok else '不通'}；标签模拟={'通' if tag_sim_ok else '不通'}")

    # 6. 不存在路径返回真 404（HTTP 状态码即 404，不是 200 的 SPA 回退）
    probe = f"__smoke_missing_{rng.randrange(10**8)}.html"
    s, _, _ = get(probe)
    report("6. 不存在路径返回真 404", s == 404, f"{probe} -> {s}")

    # 7. sitemap.xml 可访问且条目数与实际一致
    s, sitemap_text, _ = get("sitemap.xml")
    expected = set()
    try:
        expected_root = ET.fromstring(site_build.build_sitemap(entries, sites).encode("utf-8"))
        expected = {el.text for el in expected_root.iter() if el.tag.endswith("loc")}
    except Exception:
        pass
    actual: set[str] = set()
    xml_ok = False
    if s == 200:
        try:
            root_el = ET.fromstring(sitemap_text.encode("utf-8"))
            actual = {el.text for el in root_el.iter() if el.tag.endswith("loc")}
            xml_ok = True
        except Exception:
            xml_ok = False
    report("7. sitemap.xml 条目数一致", s == 200 and xml_ok and actual == expected,
           f"HTTP {s}，XML={'合法' if xml_ok else '不合法'}，loc {len(actual)}/{len(expected)}")

    # 8. robots.txt 可访问且指向 sitemap
    s, robots_text, _ = get("robots.txt")
    sm = re.search(r"(?im)^\s*Sitemap:\s*(\S+)", robots_text)
    robots_ok = s == 200 and sm is not None
    sm_detail = ""
    if sm:
        sm_status, _ = fetch(sm.group(1))
        robots_ok = robots_ok and sm_status == 200
        sm_detail = f"；Sitemap 指向 {sm.group(1)}（{sm_status}）"
    report("8. robots.txt 指向 sitemap", robots_ok, f"HTTP {s}{sm_detail}")

    # 9. 移动端视口无横向溢出（启发式，无浏览器布局引擎时近似）
    _, css_text, _ = get("assets/style.css")
    viewport_ok = 'name="viewport"' in home and "width=device-width" in home
    wide = [f"{float(v)}px" for v in re.findall(r"(?<![\w-])width\s*:\s*([0-9]+(?:\.[0-9]+)?)px", css_text)
            if float(v) > 480]
    img_ok = "img{max-width:100%}" in css_text.replace(" ", "")
    mobile_ok = viewport_ok and not wide and img_ok
    report("9. 移动端视口无横向溢出（启发式）", mobile_ok,
           f"viewport={'有' if viewport_ok else '无'}；>480px 固定宽={wide or '无'}；图片自适应={'有' if img_ok else '无'}")

    # 10. 产物中无 token/密钥明文
    if local_mode:
        pairs = []
        for path in sorted(PUBLIC.rglob("*")):
            if path.is_file():
                pairs.append((str(path.relative_to(PUBLIC)),
                              path.read_bytes().decode("utf-8", "replace")))
    else:
        pairs = [("homepage", home), ("sitemap.xml", sitemap_text),
                 ("robots.txt", robots_text), ("style.css", css_text)]
    hits = scan_secrets(pairs)
    report("10. 产物无 token/密钥明文", not hits,
           "；".join(hits[:5]) if hits else f"已扫 {len(pairs)} 个{'文件' if local_mode else '线上文件'}")


def main() -> int:
    parser = argparse.ArgumentParser(description="发布前冒烟检查（10 项）")
    parser.add_argument("--url", help="对线上地址复查（不构建、不起本地服务）")
    parser.add_argument("--skip-build", action="store_true", help="跳过本地构建，用现有 public/")
    parser.add_argument("--seed", type=int, default=None, help="随机抽样种子（可复现）")
    args = parser.parse_args()
    rng = random.Random(args.seed)

    server = None
    try:
        if args.url:
            report("1. 构建命令成功", True, "--url 模式跳过本地构建")
            run_checks(args.url, rng, local_mode=False)
        else:
            if args.skip_build:
                report("1. 构建命令成功", PUBLIC.is_dir(), "--skip-build：使用现有 public/")
            else:
                proc = subprocess.run([sys.executable, "src/build.py"], cwd=ROOT,
                                      capture_output=True, text=True, encoding="utf-8", errors="replace")
                report("1. 构建命令成功", proc.returncode == 0,
                       f"退出码 {proc.returncode}" + ("" if proc.returncode == 0 else "；" + (proc.stderr or proc.stdout).strip()[-300:]))
                if proc.returncode != 0:
                    raise SystemExit(1)
            handler = functools.partial(QuietHandler, directory=str(PUBLIC))
            server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
            threading.Thread(target=server.serve_forever, daemon=True).start()
            run_checks(f"http://127.0.0.1:{server.server_address[1]}/", rng, local_mode=True)
    finally:
        if server is not None:
            server.shutdown()
            server.server_close()

    failed = [n for n, ok, _ in RESULTS if not ok]
    print(f"\n冒烟检查：{len(RESULTS) - len(failed)}/{len(RESULTS)} 通过"
          + (f"；失败：{failed}" if failed else ""))
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
