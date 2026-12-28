#!/usr/bin/env python3
"""Fetch latest blog posts from the RSS feed and write them to public/posts.json."""

from __future__ import annotations

import json
import os
import sys
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

RSS_URL = os.environ.get("RSS_URL", "https://blog.sampath.dev/rss.xml")
OUTPUT_PATH = Path(os.environ.get("POSTS_OUTPUT_PATH", "public/posts.json"))
MAX_POSTS = int(os.environ.get("MAX_POSTS", "10"))


def fetch_rss(url: str) -> bytes:
    request = urllib.request.Request(
        url,
        headers={"User-Agent": "sampathbalivada.github.io-rss-updater/1.0"},
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        if response.status != 200:
            raise RuntimeError(f"Unexpected HTTP status {response.status} from {url}")
        return response.read()


def parse_posts(xml_bytes: bytes, limit: int) -> list[dict[str, str]]:
    root = ET.fromstring(xml_bytes)
    posts: list[dict[str, str]] = []

    for item in root.findall("./channel/item"):
        title = (item.findtext("title") or "").strip()
        url = (item.findtext("link") or "").strip()
        pub_date = (item.findtext("pubDate") or "").strip()

        if not title or not url:
            continue

        posts.append(
            {
                "title": title,
                "url": url,
                "pubDate": pub_date,
            }
        )

        if len(posts) >= limit:
            break

    return posts


def main() -> int:
    xml_bytes = fetch_rss(RSS_URL)
    posts = parse_posts(xml_bytes, MAX_POSTS)

    if not posts:
        print("Error: RSS feed returned zero valid posts; keeping existing file.", file=sys.stderr)
        return 1

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(json.dumps(posts, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Wrote {len(posts)} posts to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
