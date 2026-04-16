#!/usr/bin/env python3
"""
Fetch multiple URLs and save their content.
Usage: python3 fetch_all.py <url_file.txt> [--output-dir ./fetched/]
Each URL on a separate line in the input file.
"""

import argparse
import sys
from pathlib import Path
from urllib.parse import urlparse


DEFAULT_OUTPUT_DIR = Path("./fetched")


def sanitize_filename(url: str) -> str:
    parsed = urlparse(url)
    domain = parsed.netloc.replace(":", "_").replace(".", "_")
    path = parsed.path.strip("/").replace("/", "_")[:50]
    if not path:
        path = "index"
    return f"{domain}_{path}"


def fetch_url(url: str, output_dir: Path) -> tuple[str, bool, str]:
    """Fetch a single URL. Returns (filename, success, error_msg)."""
    import urllib.request
    import urllib.error
    
    filename = sanitize_filename(url) + ".txt"
    filepath = output_dir / filename
    
    try:
        req = urllib.request.Request(url, headers={
            "User-Agent": "Mozilla/5.0 (compatible; ResearchBot/1.0)"
        })
        with urllib.request.urlopen(req, timeout=15) as response:
            content = response.read()
            # Try to decode as text
            try:
                text = content.decode("utf-8")
            except UnicodeDecodeError:
                text = content.decode("latin-1", errors="replace")
            
            # Truncate very long content
            if len(text) > 100000:
                text = text[:100000] + "\n\n[CONTENT TRUNCATED]"
            
            with open(filepath, "w", encoding="utf-8") as f:
                f.write(f"URL: {url}\n")
                f.write(f"Fetched: {__import__('datetime').datetime.now().isoformat()}\n")
                f.write("-" * 80 + "\n\n")
                f.write(text)
            
            return filename, True, ""
    except urllib.error.HTTPError as e:
        return filename, False, f"HTTP {e.code}"
    except urllib.error.URLError as e:
        return filename, False, f"URL error: {e.reason}"
    except Exception as e:
        return filename, False, str(e)


def main():
    parser = argparse.ArgumentParser(description="Fetch multiple URLs")
    parser.add_argument("url_file", help="File containing URLs (one per line)")
    parser.add_argument("--output-dir", type=Path, default=DEFAULT_OUTPUT_DIR,
                        help="Output directory for fetched content")
    args = parser.parse_args()

    url_file = Path(args.url_file)
    if not url_file.exists():
        print(f"[ERROR] URL file not found: {url_file}", file=sys.stderr)
        sys.exit(1)

    output_dir = args.output_dir
    output_dir.mkdir(parents=True, exist_ok=True)

    with open(url_file) as f:
        urls = [line.strip() for line in f if line.strip() and not line.startswith("#")]

    print(f"[INFO] Fetching {len(urls)} URLs -> {output_dir}", file=sys.stderr)

    results = []
    for i, url in enumerate(urls, 1):
        print(f"[{i}/{len(urls)}] Fetching: {url[:80]}...", file=sys.stderr)
        filename, success, error = fetch_url(url, output_dir)
        if success:
            print(f"  [OK] Saved: {filename}", file=sys.stderr)
            results.append(f"OK: {url} -> {filename}")
        else:
            print(f"  [FAIL] {error}", file=sys.stderr)
            results.append(f"FAIL: {url} -> {error}")

    # Write summary
    summary_file = output_dir / "fetch_summary.txt"
    with open(summary_file, "w") as f:
        f.write(f"Fetch Summary - {len(urls)} URLs\n")
        f.write("=" * 60 + "\n\n")
        for r in results:
            f.write(r + "\n")
    
    print(f"\n[DONE] Summary saved to: {summary_file}", file=sys.stderr)


if __name__ == "__main__":
    main()
