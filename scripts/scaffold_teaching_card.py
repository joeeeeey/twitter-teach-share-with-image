#!/usr/bin/env python3
"""Copy the built-in teaching-card design system into a working directory."""

from __future__ import annotations

import argparse
import shutil
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
TEMPLATE_DIR = ROOT / "templates" / "teaching-card"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, required=True, help="Directory to receive card.html, card.css, and card.js")
    parser.add_argument("--force", action="store_true", help="Overwrite existing files")
    args = parser.parse_args()

    output_dir = args.output_dir.expanduser().resolve()
    output_dir.mkdir(parents=True, exist_ok=True)

    for name in ["card.html", "card.css", "card.js"]:
        src = TEMPLATE_DIR / name
        dst = output_dir / name
        if dst.exists() and not args.force:
            raise SystemExit(f"refusing to overwrite existing file: {dst} (use --force)")
        shutil.copy2(src, dst)

    print(f"scaffolded teaching card: {output_dir}")
    print(f"edit: {output_dir / 'card.html'}")
    print(
        "render: python3 scripts/render_html_card.py "
        f"--html {output_dir / 'card.html'} --output {output_dir / 'card.png'} --lang zh"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
