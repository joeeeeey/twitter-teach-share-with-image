# Teaching-card design system — notes

A reusable HTML/CSS system for technical X/Twitter teaching posters. Hand-drawn
educational feel, but **all text lives in real selectable DOM** and renders exactly
(no text baked into images). First card faithfully rebuilds the *Task Workspace*
reference poster.

## Files
- `card.html` — the poster (1024px wide, one long vertical image).
- `card.css` — tokens + components.
- `card.js` — i18n toggle (ZH default, EN in `data-en`).
- `screenshots/` — exported PNG previews.

## Internationalization
Every translatable element carries `data-i18n="key"` and `data-en="…"`. The authored
**Chinese is the canonical text in the DOM** (selectable, exact, directly editable);
`card.js` snapshots it into `data-zh` on load and swaps `innerHTML` when you pick EN.
Add a language by giving each node another `data-xx` attribute and a button in
`.controls` — the system is content-agnostic. To localize a new poster, only the
text attributes change; layout and doodles stay put.

## Typography
- **Headlines** — `ZCOOL KuaiLe` (CN) / `Permanent Marker` (EN): bold rounded marker voice.
- **Body** — `LXGW WenKai` (霞鹜文楷), a highly legible handwritten kai; falls back to
  `Patrick Hand` / system CJK. Min body size **23px** — no tiny text.
- **Code/commands/URLs** — `JetBrains Mono`, exact and unaltered, in tinted ink-bordered
  blocks. Flags (`--repo`, `--capture-patch`) tint warm; URLs tint blue; line-continuation
  `\` is muted so the real command stays scannable.

## Color
Warm paper (`--paper #f4ead0`) + warm ink (`--ink #2c2823`). Each section gets a pastel
fill and a matching marker-ink border (peach/rose/blue/amber/purple/green). One warm brand
accent `--brand #ef6c2e` (a nod to Final Round AI's orange) punctuates highlights only —
never wallpaper. The yellow takeaway ribbon is the single loud surface.

## Hand-drawn feel without hurting readability
- Boxes use an **asymmetric `border-radius`** (`20px 14px 22px 16px / …`) so every corner
  reads as a slightly wobbly ink line — cheap, compresses well, distorts no text.
- Doodles are **inline SVG** (`<symbol>` sprite) run through one shared `feTurbulence +
  feDisplacementMap` `#rough` filter for a sketched-pen jitter. No external image assets.
- Faint multiply paper grain overlays the whole poster at low opacity.

## Section system (fixed template)
`hook (header) → 1 Q → 2 A → 3 root cause → 4 solution/mechanism → 5 core mechanism →
6 payoff → install/run code → one-line takeaway ribbon`. Numbered circles + colored
headings give consistent rhythm; rows are CSS grid with `gap` (4/8/16/22/24 spacing).

## Spacing
Strict 4 / 8 / 16 / 22 / 24 / 28 rhythm. Rows separated by 22px; in-block elements 12–16px.

## Reusable components
`.block`(+ color modifier) · `.sec-head`/`.sec-num`/`.sec-title` · `.checklist` ·
`.flowstack`/`.flow-card`/`.annot` (labelled pipeline rows) · `.iconlist` (icon + 2-line) ·
`.code-tab` + `.code-block` · `.ribbon`. Compose these for any new topic.

## Export
Open `card.html`, pick a language, screenshot the `#poster` element to PNG (1024px wide).
For X: post as one tall image, or slice the row groups into 4:5 cards for a carousel.
