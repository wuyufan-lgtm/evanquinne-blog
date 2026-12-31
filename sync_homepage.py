#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Keep the homepage's latest three blog cards in sync with published posts."""
from __future__ import annotations

import argparse
import html
import re
from datetime import datetime
from pathlib import Path

BLOG = Path(__file__).resolve().parent
POSTS = BLOG / "content" / "posts"
DEFAULT_HOME = Path(r"C:\Users\yufan\WorkBuddy\2026-09-09-14-08-48\homepage\index.html")
DEFAULT_OUTPUT = DEFAULT_HOME
BASE = "https://blog.evanquinne.com"


def field(text: str, name: str) -> str:
    match = re.search(rf"^{re.escape(name)}:\s*(.+?)\s*$", text, re.M)
    if not match:
        return ""
    value = match.group(1).strip()
    if value.startswith('"') and value.endswith('"'):
        return value[1:-1].replace('\\"', '"').replace('\\\\', '\\')
    return value


def clean_excerpt(body: str) -> str:
    paragraphs = []
    for block in re.split(r"\n\s*\n", body):
        text = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", block)
        text = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", text)
        text = re.sub(r"<[^>]+>", "", text)
        text = re.sub(r"[*_`#>]", "", text)
        text = re.sub(r"\s+", " ", text).strip()
        if not text or text.startswith("视频来源：") or text.startswith("---"):
            continue
        if re.match(r"^[一二三四五六七八九十]+、", text):
            continue
        paragraphs.append(text)
    return " ".join(paragraphs[:2])


def cards() -> str:
    posts = []
    for path in POSTS.glob("*.md"):
        text = path.read_text(encoding="utf-8")
        if not text.startswith("---") or "\n---\n" not in text:
            continue
        front, body = text.split("\n---\n", 1)
        front = front[3:]
        if field(front, "draft").lower() == "true":
            continue
        slug = field(front, "slug")
        title = field(front, "title")
        date = field(front, "date")
        if not slug or not title or not date:
            continue
        excerpt = field(front, "description") or clean_excerpt(body)
        posts.append((datetime.fromisoformat(date), slug, title, excerpt))
    posts.sort(reverse=True)
    output = []
    for date, slug, title, excerpt in posts[:3]:
        output.extend([
            f'      <a class="post" href="{BASE}/posts/{html.escape(slug, quote=True)}/" target="_blank" rel="noopener">',
            f'        <div class="pd">{date:%Y.%m.%d}</div>',
            f'        <div class="pt">{html.escape(title)}</div>',
            f'        <div class="px">{html.escape(excerpt)}</div>',
            '        <div class="parr">阅读全文 <i>→</i></div>',
            '      </a>',
        ])
    return "\n".join(output)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--home", type=Path, default=DEFAULT_HOME)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    source = args.home.read_text(encoding="utf-8")
    replacement = cards()
    pattern = r'(<div class="posts">).*?(</div>\s*</section>)'
    updated, count = re.subn(pattern, lambda m: m.group(1) + "\n" + replacement + "\n    " + m.group(2), source, count=1, flags=re.S)
    if count != 1:
        raise SystemExit("Could not locate homepage latest-posts section")
    if args.check:
        if updated != source:
            raise SystemExit("Homepage latest three posts are out of date")
        print("Homepage latest three posts are up to date")
        return
    args.output.write_text(updated, encoding="utf-8")
    print(f"Updated latest three posts in {args.output}")


if __name__ == "__main__":
    main()
