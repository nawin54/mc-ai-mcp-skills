#!/usr/bin/env python3
"""Style scout: polite, cache-first research helper for build-aesthetics.

Search layer: SearXNG (default http://127.0.0.1:8080) or optional
Brave / Serper / Tavily via environment keys. It fetches top results for a
query, caches them locally, compares against references/style-atlas.md, and
writes novel candidates to a proposals markdown file for human/agent review.

No secrets are stored in the repo; keys are read from env only.
"""
from __future__ import annotations

import argparse
import datetime as _dt
import hashlib
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

USER_AGENT = "mc-ai-mcp-style-scout/1.0 (local research; polite; no bulk crawl)"
DEFAULT_SEARXNG = os.environ.get("SEARXNG_URL", "http://127.0.0.1:8080")
STOPWORDS = {
    "the", "and", "for", "with", "build", "builds", "minecraft", "idea",
    "ideas", "tutorial", "how", "to", "of", "in", "on", "a", "an", "best",
    "new", "2025", "2026", "showcase", "guide", "easy", "insane", "mega",
    "functional", "survival", "base", "house", "map", "maps", "top", "vs",
}

# Seed queries: intent x style matrix. --auto uses these.
DEFAULT_QUERIES = [
    "minecraft insane build showcase",
    "minecraft mega base ideas",
    "minecraft easy build starter house",
    "minecraft functional build survival farm",
    "minecraft redstone build ideas",
    "minecraft survival base ideas",
    "minecraft medieval castle build",
    "minecraft gothic cathedral build",
    "minecraft tudor house build",
    "minecraft japanese castle build",
    "minecraft chinese palace build",
    "minecraft nordic village build",
    "minecraft mediterranean town build",
    "minecraft desert citadel build",
    "minecraft steampunk build",
    "minecraft elven build",
    "minecraft ancient ruins build",
    "minecraft rustic cottage build",
    "minecraft modern house build",
    "minecraft alpine lodge build",
    "minecraft underwater base build",
    "minecraft nether fortress build",
    "minecraft castle interior design",
    "minecraft enchanting room build",
    "minecraft armory storage room build",
    "minecraft statue build tutorial",
    "minecraft terraforming tutorial",
    "minecraft pixel art map art",
    "minecraft bridge build ideas",
    "minecraft train station build",
    "minecraft arena parkour map build",
    "minecraft lore dungeon build",
    "minecraft server hub lobby build",
]


def _cache_root() -> Path:
    env = os.environ.get("STYLE_SCOUT_CACHE")
    if env:
        return Path(env)
    if os.name == "nt" and Path("G:/").exists():
        return Path("G:/mc-ai-mcp-cold/style-scout/cache")
    return Path.home() / ".cache" / "mc-ai-mcp" / "style-scout"


def _norm(text: str) -> str:
    return re.sub(r"\s+", " ", (text or "").strip())


def _tokens(text: str) -> set[str]:
    return {t for t in re.findall(r"[a-z0-9]+", (text or "").lower()) if len(t) > 2 and t not in STOPWORDS}


def load_styles(skill_dir: Path) -> list[tuple[str, set[str]]]:
    p = skill_dir / "references" / "style-atlas.md"
    if not p.is_file():
        return []
    styles: list[tuple[str, set[str]]] = []
    for line in p.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^##\s+\d+\.\s+(.+)$", line)
        if m:
            name = m.group(1).strip()
            styles.append((name, _tokens(name)))
    return styles


def _http_json(url: str, *, headers: dict[str, str] | None = None, data: bytes | None = None,
               timeout: int = 20) -> dict:
    req = urllib.request.Request(url, data=data, headers={"User-Agent": USER_AGENT, **(headers or {})})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        raw = r.read()
    return json.loads(raw.decode("utf-8", errors="replace"))


def search_searxng(query: str, limit: int, base: str, timeout: int) -> list[dict]:
    url = base.rstrip("/") + "/search?" + urllib.parse.urlencode({
        "q": query, "format": "json", "language": "en", "safesearch": 0,
    })
    payload = _http_json(url, timeout=timeout)
    out = []
    for r in payload.get("results", [])[:limit]:
        out.append({
            "title": _norm(r.get("title", "")),
            "url": r.get("url", ""),
            "snippet": _norm(r.get("content", "")),
            "engine": ",".join(r.get("engines", []) or []) or r.get("engine", ""),
            "score": r.get("score", 0),
        })
    return out


def search_brave(query: str, limit: int, timeout: int) -> list[dict]:
    key = os.environ.get("BRAVE_API_KEY", "")
    if not key:
        return []
    url = "https://api.search.brave.com/res/v1/web/search?" + urllib.parse.urlencode({"q": query, "count": min(limit, 20)})
    payload = _http_json(url, headers={"Accept": "application/json", "X-Subscription-Token": key}, timeout=timeout)
    return [{
        "title": _norm(r.get("title", "")), "url": r.get("url", ""),
        "snippet": _norm(r.get("description", "")), "engine": "brave", "score": 0,
    } for r in payload.get("web", {}).get("results", [])[:limit]]


def search_serper(query: str, limit: int, timeout: int) -> list[dict]:
    key = os.environ.get("SERPER_API_KEY", "")
    if not key:
        return []
    body = json.dumps({"q": query, "num": min(limit, 20)}).encode("utf-8")
    payload = _http_json("https://google.serper.dev/search", headers={"Content-Type": "application/json", "X-API-KEY": key},
                         data=body, timeout=timeout)
    return [{
        "title": _norm(r.get("title", "")), "url": r.get("link", ""),
        "snippet": _norm(r.get("snippet", "")), "engine": "serper", "score": 0,
    } for r in payload.get("organic", [])[:limit]]


def search_tavily(query: str, limit: int, timeout: int) -> list[dict]:
    key = os.environ.get("TAVILY_API_KEY", "")
    if not key:
        return []
    body = json.dumps({"query": query, "max_results": min(limit, 20), "search_depth": "basic"}).encode("utf-8")
    payload = _http_json("https://api.tavily.com/search", headers={"Content-Type": "application/json", "Authorization": f"Bearer {key}"},
                         data=body, timeout=timeout)
    return [{
        "title": _norm(r.get("title", "")), "url": r.get("url", ""),
        "snippet": _norm(r.get("content", "")), "engine": "tavily", "score": r.get("score", 0),
    } for r in payload.get("results", [])[:limit]]


def search(query: str, provider: str, limit: int, searxng_url: str, timeout: int) -> tuple[str, list[dict]]:
    order = [provider] if provider != "auto" else ["searxng", "brave", "serper", "tavily"]
    last_err = None
    for p in order:
        try:
            if p == "searxng":
                res = search_searxng(query, limit, searxng_url, timeout)
                if res:
                    return "searxng", res
            elif p == "brave":
                res = search_brave(query, limit, timeout)
                if res:
                    return "brave", res
            elif p == "serper":
                res = search_serper(query, limit, timeout)
                if res:
                    return "serper", res
            elif p == "tavily":
                res = search_tavily(query, limit, timeout)
                if res:
                    return "tavily", res
        except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError, json.JSONDecodeError) as e:
            last_err = f"{p}: {e}"
            continue
    if last_err:
        print(f"warn: {last_err}", file=sys.stderr)
    return "", []


def classify(result: dict, styles: list[tuple[str, set[str]]]) -> dict:
    text = " ".join([result.get("title", ""), result.get("snippet", ""), result.get("url", "")])
    toks = _tokens(text)
    matched = [name for name, st in styles if st and len(toks & st) >= max(1, min(2, len(st)))]
    return {**result, "matched_styles": matched, "novel_hint": not matched}


def append_proposals(path: Path, query: str, rows: list[dict]) -> int:
    path.parent.mkdir(parents=True, exist_ok=True)
    new = [r for r in rows if r.get("novel_hint")]
    if not new:
        return 0
    if not path.exists():
        path.write_text("# Style proposals — auto-discovered candidates (pending review)\n\n"
                        "Review each candidate; only promote verified styles to `style-atlas.md` with source URLs.\n\n"
                        "| Time | Query | Title | URL | Matched | Novelty | Status |\n|---|---|---|---|---|---|---|\n",
                        encoding="utf-8")
    now = _dt.datetime.now(_dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    with path.open("a", encoding="utf-8", newline="\n") as f:
        for r in new:
            title = r.get("title", "").replace("|", "/")[:120]
            url = r.get("url", "").replace("|", "%7C")
            f.write(f"| {now} | {query.replace('|', '/')} | {title} | {url} | "
                    f"{', '.join(r.get('matched_styles', [])) or '-'} | {r.get('novel_hint')} | pending |\n")
    return len(new)


def main(argv: list[str] | None = None) -> int:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description="Style scout: polite search -> cache -> style proposals")
    ap.add_argument("--query", action="append", default=[], help="query (repeatable)")
    ap.add_argument("--auto", action="store_true", help="use built-in intent x style queries")
    ap.add_argument("--max-queries", type=int, default=10)
    ap.add_argument("--limit", type=int, default=5)
    ap.add_argument("--provider", choices=["auto", "searxng", "brave", "serper", "tavily"], default="auto")
    ap.add_argument("--searxng-url", default=DEFAULT_SEARXNG)
    ap.add_argument("--cache", default=str(_cache_root()))
    ap.add_argument("--refresh", action="store_true")
    ap.add_argument("--offline", action="store_true")
    ap.add_argument("--delay", type=float, default=1.5, help="seconds between network searches")
    ap.add_argument("--timeout", type=int, default=20)
    ap.add_argument("--proposals", default="", help="markdown file for novel candidates (optional)")
    ap.add_argument("--out-json", default="", help="JSONL output path (optional)")
    ap.add_argument("--print", dest="print_rows", action="store_true")
    ap.add_argument("--skill-dir", default=str(Path(__file__).resolve().parent.parent))
    args = ap.parse_args(argv)

    skill_dir = Path(args.skill_dir)
    styles = load_styles(skill_dir)
    queries = args.query if args.query else (DEFAULT_QUERIES[:args.max_queries] if args.auto else [])
    if not queries:
        ap.error("provide --query ... or --auto")
    cache_dir = Path(args.cache)
    cache_dir.mkdir(parents=True, exist_ok=True)
    all_rows: list[dict] = []
    total_new = 0
    for i, q in enumerate(queries[:args.max_queries]):
        key = hashlib.sha256((args.provider + "|" + q).encode("utf-8")).hexdigest()[:20]
        cp = cache_dir / f"query_{key}.json"
        provider = ""
        rows: list[dict] = []
        if cp.exists() and not args.refresh:
            try:
                data = json.loads(cp.read_text(encoding="utf-8"))
                rows = data.get("results", [])
                provider = data.get("provider", "cache")
            except (OSError, json.JSONDecodeError):
                rows = []
        if not rows and not args.offline:
            provider, rows = search(q, args.provider, args.limit, args.searxng_url, args.timeout)
            if rows:
                cp.write_text(json.dumps({"query": q, "provider": provider, "fetched_at":
                    _dt.datetime.now(_dt.timezone.utc).isoformat(), "results": rows}, ensure_ascii=False, indent=1),
                    encoding="utf-8")
            if i < len(queries) - 1:
                time.sleep(max(0.0, args.delay))
        if not rows:
            print(f"no results: {q}", file=sys.stderr)
            continue
        classified = [classify(r, styles) for r in rows]
        all_rows.extend({"query": q, "provider": provider, **r} for r in classified)
        if args.proposals:
            total_new += append_proposals(Path(args.proposals), q, classified)
    if args.out_json:
        out = Path(args.out_json)
        out.parent.mkdir(parents=True, exist_ok=True)
        with out.open("a", encoding="utf-8", newline="\n") as f:
            for r in all_rows:
                f.write(json.dumps(r, ensure_ascii=False) + "\n")
    if args.print_rows:
        for r in all_rows:
            print(json.dumps(r, ensure_ascii=False))
    nov = sum(1 for r in all_rows if r.get("novel_hint"))
    print(f"queries={len(queries)} results={len(all_rows)} novel_hints={nov} proposals_added={total_new} cache={cache_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
