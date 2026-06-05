# Teaching Card Design System

Reusable HTML/CSS system for long-form technical X/Twitter teaching posters.

This design system was created from a hand-drawn imagegen reference. It keeps the warm explainer-card feel while rendering exact text in real DOM.

## Files

- `card.html`: editable starter poster.
- `card.css`: design tokens and reusable components.
- `card.js`: language toggle helper.
- `DESIGN-NOTES.md`: design rationale from the design handoff.
- `screenshots/`: reference previews and the source imagegen reference.

## Use It

Scaffold a working copy:

```bash
python3 scripts/scaffold_teaching_card.py \
  --output-dir /tmp/twitter-teach-share-demo/card
```

Edit `/tmp/twitter-teach-share-demo/card/card.html`.

Render:

```bash
python3 scripts/render_html_card.py \
  --html /tmp/twitter-teach-share-demo/card/card.html \
  --output /tmp/twitter-teach-share-demo/final.png \
  --lang zh
```

Use `--lang en` for English.

## Design Rules

- Keep all important text in DOM, not inside images.
- Keep section rhythm: hook, Q/A, root cause, solution, mechanism, payoff, code, takeaway.
- Use large body text and avoid dense paragraphs.
- Preserve the `#poster` element; the renderer captures it by default.
- Prefer extending existing `.block`, `.sec-head`, `.flowstack`, `.iconlist`, `.code-block`, and `.ribbon` components.

## Font Notes

The sample loads Google Fonts and LXGW WenKai from CDNs. If those are unavailable, the CSS falls back to local CJK/system fonts. For final publishing, visually inspect the rendered PNG.

