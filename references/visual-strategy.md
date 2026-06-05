# Visual Strategy

The skill should choose the visual medium based on reliability, not novelty.

## Use Imagegen First When

- the idea is compact,
- the image needs emotional texture or hand-drawn warmth,
- there are only a few labels,
- the user wants a shareable infographic style,
- exact wording is less important than memorable structure.

Recommended format:

```text
1024x1536 vertical poster
warm paper background
hand-drawn black outlines
pastel section blocks
large title
5 or fewer major sections
bottom takeaway
```

## Use HTML First When

- the source is long, roughly more than 1,000 words,
- there are more than 6 sections,
- exact text matters,
- code, commands, URLs, or tables must be correct,
- the user wants a long poster,
- imagegen repeatedly produces wrong text.

HTML should trade painterly charm for correctness and readability.

Use `templates/teaching-card/` as the default HTML design system. It was designed to match a warm hand-drawn imagegen explainer while preserving exact DOM text.

Create a working copy:

```bash
python3 scripts/scaffold_teaching_card.py --output-dir /tmp/twitter-teach-share-demo/card
```

Render:

```bash
python3 scripts/render_html_card.py \
  --html /tmp/twitter-teach-share-demo/card/card.html \
  --output /tmp/twitter-teach-share-demo/final.png \
  --lang zh
```

## Hybrid Path

For long content with a hand-drawn desired style:

1. Ask a design agent to create an HTML design system from an imagegen reference.
2. Review the HTML card visually.
3. Use `scripts/render_html_card.py` to render.
4. Publish the HTML-rendered card.
