#!/usr/bin/env python3
"""Render a local HTML card to PNG using Playwright."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--html", type=Path, required=True, help="Input HTML file")
    parser.add_argument("--output", type=Path, required=True, help="Output PNG path")
    parser.add_argument("--width", type=int, default=1100, help="Viewport width")
    parser.add_argument("--height", type=int, default=1800, help="Viewport height used before measuring full page")
    parser.add_argument("--scale", type=float, default=1.0, help="Device scale factor")
    parser.add_argument("--selector", default="#poster", help="Element selector to screenshot; use 'page' for full page")
    parser.add_argument("--lang", choices=["zh", "en"], help="Click a language toggle before capture when present")
    parser.add_argument("--no-full-page", action="store_true", help="Capture only the viewport instead of the full page")
    args = parser.parse_args()

    html = args.html.expanduser().resolve()
    output = args.output.expanduser().resolve()
    if not html.exists():
        print(f"error: html not found: {html}", file=sys.stderr)
        return 2

    try:
        from playwright.sync_api import sync_playwright
    except Exception:
        print(
            "error: Python Playwright is not installed.\n"
            "Install it with:\n"
            "  python3 -m pip install playwright\n"
            "  python3 -m playwright install chromium",
            file=sys.stderr,
        )
        return 3

    output.parent.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(
            viewport={"width": args.width, "height": args.height},
            device_scale_factor=args.scale,
        )
        page.goto(html.as_uri(), wait_until="networkidle")
        if args.lang:
            button = page.locator(f'[data-lang="{args.lang}"]').first
            if button.count() > 0:
                button.click()
                page.wait_for_timeout(150)
            else:
                page.evaluate(
                    """(lang) => {
                        document.documentElement.lang = lang;
                        document.body.classList.toggle('lang-en', lang === 'en');
                        document.body.classList.toggle('lang-zh', lang !== 'en');
                    }""",
                    args.lang,
                )
        if args.selector == "page":
            page.screenshot(path=str(output), full_page=not args.no_full_page)
        else:
            element = page.locator(args.selector).first
            if element.count() == 0:
                print(f"error: selector not found: {args.selector}", file=sys.stderr)
                browser.close()
                return 4
            element.screenshot(path=str(output))
        browser.close()

    print(f"rendered: {output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
