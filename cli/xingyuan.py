#!/usr/bin/env python3
"""xingyuan — 星愿榜单命令行（给人和 agent 用，零依赖，只读公开数据）。

    python3 xingyuan.py charts --platform netease --limit 5
    python3 xingyuan.py charts --platform netease --board 热歌榜 --limit 5 --table
    python3 xingyuan.py risers --limit 5
    python3 xingyuan.py cross --min 3
    python3 xingyuan.py song "雨爱"

数据源只有一份：本仓的 `data/latest.json`（与 <https://data.xingyuan.beer/> 同一份公开快照，
只覆盖最近 7 天）。默认读仓内文件，`--source` 可指向 raw URL 或别的本地文件。

设计取舍：只用标准库（urllib/json），不引第三方包，方便 agent 直接跑；
默认输出 JSON（--table 给人看），错误只回结构化 JSON，不抛异常栈。
"""
from __future__ import annotations

import argparse
import json
import os
import ssl
import sys
import urllib.error
import urllib.request

DEFAULT_SOURCE = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "latest.json")

# 兼容旧环境变量名：--source 优先，其次 XINGYUAN_SOURCE
SOURCE = os.environ.get("XINGYUAN_SOURCE") or DEFAULT_SOURCE
UA = "xingyuan-cli/0.2 (+https://data.xingyuan.beer/)"


def _ctx():
    try:
        import certifi
        return ssl.create_default_context(cafile=certifi.where())
    except Exception:  # noqa: BLE001
        return ssl.create_default_context()


def load(source: str) -> dict:
    """读公开快照：http(s) → raw 文件；其它当本地路径。"""
    if source.startswith(("http://", "https://")):
        req = urllib.request.Request(source, headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=25.0, context=_ctx()) as resp:
            return json.loads(resp.read().decode("utf-8"))
    with open(source, encoding="utf-8") as fh:
        return json.load(fh)


def _charts() -> dict:
    return load(SOURCE)


def cmd_charts(a) -> int:
    data = _charts()
    rows = []
    for b in data.get("boards") or []:
        if a.platform and b.get("platform") != a.platform:
            continue
        if a.board and a.board not in str(b.get("board_name") or ""):
            continue
        for t in (b.get("tracks") or [])[:a.limit]:
            rows.append({"platform": b.get("platform"), "board": b.get("board_name"),
                         "rank": t.get("rank"), "name": t.get("title"),
                         "artist": ",".join(t.get("artists") or []), "delta": t.get("rank_delta")})
    return _emit(rows, a, ("rank", "name", "artist", "board", "delta"))


def cmd_risers(a) -> int:
    data = _charts()
    rows = []
    for b in data.get("boards") or []:
        for t in b.get("tracks") or []:
            d = t.get("rank_delta") or 0
            if d > 0:
                rows.append({"name": t.get("title"), "artist": ",".join(t.get("artists") or []),
                             "delta": d, "platform": b.get("platform"),
                             "board": b.get("board_name"), "rank": t.get("rank")})
    rows.sort(key=lambda r: -r["delta"])
    return _emit(rows[:a.limit], a, ("delta", "name", "artist", "platform", "rank"))


def cmd_cross(a) -> int:
    data = _charts()
    rows = [
        {"name": c.get("title"), "artist": ",".join(c.get("artists") or []),
         "platforms": c.get("platform_count") or len(c.get("platforms") or []),
         "on": ",".join(c.get("platforms") or [])}
        for c in (data.get("cross") or [])
        if (c.get("platform_count") or len(c.get("platforms") or [])) >= a.min
    ]
    rows.sort(key=lambda r: -r["platforms"])
    return _emit(rows[:a.limit], a, ("platforms", "name", "artist", "on"))


def cmd_song(a) -> int:
    data = _charts()
    q = (a.query or "").strip().lower()
    hits = []
    for b in data.get("boards") or []:
        for t in b.get("tracks") or []:
            if q and q not in f"{t.get('title', '')} {' '.join(t.get('artists') or [])}".lower():
                continue
            hits.append({"name": t.get("title"), "artist": ",".join(t.get("artists") or []),
                         "platform": b.get("platform"), "board": b.get("board_name"),
                         "rank": t.get("rank"), "delta": t.get("rank_delta")})
    return _emit(hits[:a.limit], a, ("name", "artist", "platform", "board", "rank"))


def _emit(rows: list[dict], a, cols: tuple[str, ...]) -> int:
    if a.table:
        widths = {c: max([len(c)] + [len(str(r.get(c, ""))) for r in rows]) for c in cols}
        print("  ".join(c.ljust(widths[c]) for c in cols))
        for r in rows:
            print("  ".join(str(r.get(c, "")).ljust(widths[c]) for c in cols))
        return 0
    print(json.dumps(rows, ensure_ascii=False, indent=2))
    return 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="xingyuan", description="星愿榜单 CLI（公开数据只读，最近 7 天）")
    ap.add_argument("--source", default=SOURCE,
                    help="快照来源：本地 data/latest.json（默认）或 raw URL")
    ap.add_argument("--table", action="store_true", help="表格输出（默认 JSON）")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("charts", help="按榜取前 N")
    p.add_argument("--platform")
    p.add_argument("--board", help="榜名片段（如 热歌榜）")
    p.add_argument("--limit", type=int, default=10)
    p.set_defaults(func=cmd_charts)

    p = sub.add_parser("risers", help="涨得最快的")
    p.add_argument("--limit", type=int, default=10)
    p.set_defaults(func=cmd_risers)

    p = sub.add_parser("cross", help="跨平台同时在榜")
    p.add_argument("--min", type=int, default=3)
    p.add_argument("--limit", type=int, default=10)
    p.set_defaults(func=cmd_cross)

    p = sub.add_parser("song", help="查单曲在各榜的名次")
    p.add_argument("query")
    p.add_argument("--limit", type=int, default=10)
    p.set_defaults(func=cmd_song)

    # --table 允许写在子命令后面（人更常这么打）
    argv = list(argv if argv is not None else sys.argv[1:])
    if "--table" in argv:
        argv.remove("--table")
        argv.insert(0, "--table")
    a = ap.parse_args(argv)
    globals()["SOURCE"] = a.source
    try:
        return a.func(a)
    except urllib.error.URLError as exc:
        print(json.dumps({"ok": False, "error": "network", "detail": str(exc)[:120]},
                         ensure_ascii=False))
        return 1
    except (OSError, ValueError) as exc:
        print(json.dumps({"ok": False, "error": "source_unavailable", "detail": str(exc)[:160],
                          "source": a.source}, ensure_ascii=False))
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
