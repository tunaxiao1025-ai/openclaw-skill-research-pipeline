#!/usr/bin/env python3
"""
Multi-engine search with deduplication and caching.
Usage: python3 search.py "<query>" [--num 10] [--cache]
"""

import argparse
import json
import hashlib
import sys
from pathlib import Path
from datetime import datetime, timedelta

CACHE_DIR = Path.home() / ".openclaw" / "cache" / "search"
CACHE_TTL_HOURS = 24


def get_cache_path(query: str) -> Path:
    key = hashlib.md5(query.encode()).hexdigest()
    return CACHE_DIR / f"{key}.json"


def read_cache(query: str) -> list | None:
    cache_path = get_cache_path(query)
    if not cache_path.exists():
        return None
    
    try:
        with open(cache_path) as f:
            data = json.load(f)
        cached_at = datetime.fromisoformat(data["cached_at"])
        if datetime.now() - cached_at > timedelta(hours=CACHE_TTL_HOURS):
            return None
        return data.get("results")
    except (json.JSONDecodeError, KeyError, ValueError):
        return None


def write_cache(query: str, results: list) -> None:
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    cache_path = get_cache_path(query)
    data = {
        "query": query,
        "cached_at": datetime.now().isoformat(),
        "results": results
    }
    with open(cache_path, "w") as f:
        json.dump(data, f, indent=2)


def deduplicate_results(results: list) -> list:
    """Remove duplicate URLs, keeping the first occurrence."""
    seen = set()
    deduped = []
    for r in results:
        url = r.get("url", "")
        if url and url not in seen:
            seen.add(url)
            deduped.append(r)
    return deduped


def format_results(results: list) -> str:
    lines = []
    for i, r in enumerate(results, 1):
        title = r.get("title", "No title")
        url = r.get("url", "")
        snippet = r.get("snippet", "")
        lines.append(f"{i}. {title}")
        if url:
            lines.append(f"   URL: {url}")
        if snippet:
            lines.append(f"   {snippet[:200]}")
        lines.append("")
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="Web search with caching")
    parser.add_argument("query", help="Search query")
    parser.add_argument("--num", type=int, default=10, help="Number of results")
    parser.add_argument("--cache", action="store_true", help="Force use of cache")
    parser.add_argument("--no-cache", action="store_true", help="Bypass cache")
    args = parser.parse_args()

    query = args.query

    # Check cache unless explicitly bypassed
    if not args.no_cache:
        cached = read_cache(query)
        if cached is not None:
            print(f"[CACHE HIT] {len(cached)} results for: {query}", file=sys.stderr)
            print(format_results(cached[:args.num]))
            return

    # Note: This script requires a tool/CLI to actually perform the search.
    # It is designed to be used with the web_search tool integration.
    # For standalone use, set BRAVE_API_KEY or use OpenClaw's web_search.
    print(f"[INFO] Query: {query}", file=sys.stderr)
    print(f"[INFO] Use OpenClaw's web_search tool for actual search execution.", file=sys.stderr)
    print(f"[INFO] Cache {'enabled' if args.cache else 'disabled'} for this query.", file=sys.stderr)
    print(f"[INFO] Results would be cached to: {get_cache_path(query)}", file=sys.stderr)
    
    # Placeholder output - actual search via web_search tool
    print("[INFO] Run through OpenClaw web_search tool for results.")


if __name__ == "__main__":
    main()
