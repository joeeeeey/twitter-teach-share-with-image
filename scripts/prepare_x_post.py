#!/usr/bin/env python3
"""Prepare an X/Twitter post for browser-assisted publishing."""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path


COMPOSE_URL = "https://x.com/compose/post"


def normalize_text(text: str) -> str:
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    text = text.replace("\\n", "\n")
    lines = [line.rstrip() for line in text.split("\n")]
    while lines and not lines[0]:
        lines.pop(0)
    while lines and not lines[-1]:
        lines.pop()
    return "\n".join(lines) + "\n"


def copy_to_clipboard(text: str) -> None:
    try:
        subprocess.run(["pbcopy"], input=text.encode("utf-8"), check=True)
    except FileNotFoundError:
        raise SystemExit("pbcopy not found. This helper currently supports macOS clipboard setup.")


def open_compose() -> None:
    subprocess.run(["open", COMPOSE_URL], check=True)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--tweet-file", type=Path, help="Path to a text/Markdown file containing the final post")
    source.add_argument("--text", help="Post text. Prefer --tweet-file for multi-line drafts.")
    parser.add_argument("--image", type=Path, help="Image path to upload in the X/Twitter composer")
    parser.add_argument("--open-compose", action="store_true", help="Open https://x.com/compose/post")
    parser.add_argument("--max-chars", type=int, default=280, help="Warn if the normalized post exceeds this length")
    args = parser.parse_args()

    raw_text = args.tweet_file.read_text(encoding="utf-8") if args.tweet_file else args.text or ""
    text = normalize_text(raw_text)
    char_count = len(text.rstrip("\n"))

    if char_count > args.max_chars:
        print(f"warning: post is {char_count} chars, over {args.max_chars}", file=sys.stderr)

    image_path = None
    if args.image:
        image_path = args.image.expanduser().resolve()
        if not image_path.exists():
            print(f"error: image not found: {image_path}", file=sys.stderr)
            return 2

    copy_to_clipboard(text)
    if args.open_compose:
        open_compose()

    print("post copied to clipboard with real newlines")
    print(f"chars: {char_count}")
    if image_path:
        print(f"image: {image_path}")
        print("upload shortcut: in the file picker press Cmd+Shift+G, paste this image path, Return, Open")
    if args.open_compose:
        print(f"opened: {COMPOSE_URL}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

