# Task Workspace Teaching Card Example

This example is a Claude Design generated HTML card that recreates the feel of the imagegen reference while keeping all text as real DOM text.

Files:

- `card.html`: example poster.
- `reference-imagegen.png`: original imagegen-style reference.
- `preview-zh.png`, `preview-en.png`, `zoom-solution.png`: review screenshots.
- `full-zh.jpg`, `full-en.jpg`: full-card review screenshots.

Render the poster element:

```bash
python3 ../../scripts/render_html_card.py \
  --html card.html \
  --output /tmp/task-workspace-card-zh.png \
  --lang zh
```

Render English:

```bash
python3 ../../scripts/render_html_card.py \
  --html card.html \
  --output /tmp/task-workspace-card-en.png \
  --lang en
```

