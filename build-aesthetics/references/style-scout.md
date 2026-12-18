# Style scout — automatic research for new Minecraft styles

Use this workflow to discover, record and review new build styles without
editing `style-atlas.md` silently. Search layer first, crawl second: use a
Search API for discovery, then fetch only selected pages/thumbnails politely.

## What it does

`scripts/style_scout.py`:
1. Runs query set (built-in intent x style matrix or `--query`).
2. Uses **SearXNG** by default (`http://127.0.0.1:8080`); optional Brave /
   Serper / Tavily via env keys (`BRAVE_API_KEY`, `SERPER_API_KEY`,
   `TAVILY_API_KEY`) with `--provider`.
3. Caches every response locally (default `G:/mc-ai-mcp-cold/style-scout/cache`
   when G exists, else `~/.cache/mc-ai-mcp/style-scout`; override `--cache`).
4. Compares result text against the 31 styles in `style-atlas.md`; flags
   `novel_hint` when no known style matches.
5. Appends novel candidates to `references/style-proposals.md` (if
   `--proposals` given) and JSONL (`--out-json`).
6. Does **not** auto-edit `style-atlas.md` or `build-taxonomy.md`.

## Safe usage (ToS / politeness)

- SearXNG self-host is the default free search layer; keep `--delay` >= 1.5s.
- Respect `robots.txt` and site terms; don't bypass CAPTCHA/paywall.
- Store raw cache / JSONL / keys locally (`G:` cold or `.agent/` local);
  commit only distilled proposals with source URLs — no raw copyrighted
  images or private keys in the public skill repo.
- Images: prefer Openverse/Wikimedia/Pexels APIs (license/attribution);
  send representative images to a vision helper instead of committing them.

## Commands

```bash
# smoke test (one query)
python scripts/style_scout.py --query "minecraft japanese castle build" --limit 5 --print

# automatic sweep, write proposals (review queue)
python scripts/style_scout.py --auto --max-queries 10 --limit 5 \
  --proposals references/style-proposals.md \
  --out-json "G:/mc-ai-mcp-cold/style-scout/results.jsonl"

# offline/cache only
python scripts/style_scout.py --auto --offline --max-queries 10 --print
```

## Review loop (auto-discover -> propose -> review -> merge)

1. Run scout; inspect `style-proposals.md` candidates marked `pending`.
2. For each candidate: open source URL (and image if useful), extract
   silhouette / roof / palette / windows / motifs / structural logic.
3. Compare with `style-atlas.md`:
   - existing style → add missing motif/palette to that style's entry.
   - genuinely new → add a new numbered style section + atlas row; include
     source link, confidence, and 2-3 anti-patterns.
4. Update `build-taxonomy.md` only if a new **intent** emerges.
5. Never delete a style without a note; keep `style-proposals.md` history.

## Novelty rule

`novel_hint` is a heuristic (keyword overlap only). Treat it as a prompt to
look, not proof. A candidate is promoted only after a human/agent review
checks the source and writes concrete traits + pitfalls.

## Scheduled research (optional)

Run the `--auto` command periodically (e.g. weekly) with a higher
`--max-queries`; keep cache on G cold; dedupe by URL; propose only unseen
sources. For 30k-scale crawls, use a separate Rust/Python crawler with
robots/rate-limit and store raw data in cold storage, not in the skill repo.
