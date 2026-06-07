#!/usr/bin/env python3
"""
Fetch a URL via Firecrawl (handles JS rendering + anti-bot).
Falls back to plain requests if no Firecrawl API key is configured.

Usage: python fetch.py <url>
Output: Markdown/text of the page to stdout.
Config: ~/.content-engine/.env  (FIRECRAWL_API_KEY=fc-...)
"""

import sys
import os
import json

ENV_FILE = os.path.expanduser("~/.content-engine/.env")


def load_env():
    env = {}
    if os.path.exists(ENV_FILE):
        with open(ENV_FILE) as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith("#") and "=" in line:
                    k, v = line.split("=", 1)
                    env[k.strip()] = v.strip()
    return env


def fetch_firecrawl(url, api_key):
    try:
        import requests
    except ImportError:
        print("requests library not installed. Run: pip install requests", file=sys.stderr)
        sys.exit(1)

    resp = requests.post(
        "https://api.firecrawl.dev/v1/scrape",
        headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"},
        json={"url": url, "formats": ["markdown"]},
        timeout=30,
    )
    resp.raise_for_status()
    data = resp.json()
    return data.get("data", {}).get("markdown") or data.get("data", {}).get("content", "")


def fetch_plain(url):
    try:
        import urllib.request
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=15) as r:
            raw = r.read().decode("utf-8", errors="replace")
        # Strip HTML tags naively
        import re
        text = re.sub(r"<style[^>]*>.*?</style>", "", raw, flags=re.DOTALL)
        text = re.sub(r"<script[^>]*>.*?</script>", "", text, flags=re.DOTALL)
        text = re.sub(r"<[^>]+>", " ", text)
        text = re.sub(r"\s+", " ", text)
        return text.strip()
    except Exception as e:
        return f"[Fetch failed: {e}]"


def main():
    if len(sys.argv) < 2:
        print("Usage: fetch.py <url>", file=sys.stderr)
        sys.exit(1)

    url = sys.argv[1]
    env = load_env()
    api_key = env.get("FIRECRAWL_API_KEY") or os.environ.get("FIRECRAWL_API_KEY")

    if api_key:
        try:
            content = fetch_firecrawl(url, api_key)
            if content:
                print(content)
                return
        except Exception as e:
            print(f"[Firecrawl failed ({e}), falling back to plain fetch]", file=sys.stderr)

    content = fetch_plain(url)
    print(content)


if __name__ == "__main__":
    main()
