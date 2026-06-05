# Design Handoff Brief

Use this when handing the HTML card design system work to a design agent.

## Goal

Create or modify an HTML/CSS visual system for technical X/Twitter teaching posters that feels consistent with a warm hand-drawn imagegen explainer, while keeping text exact and readable.

The current bundled baseline lives in:

```text
templates/teaching-card/
```

Prefer extending that system before inventing a new one.

## Inputs To Provide

- reference image from an imagegen output,
- topic and target audience,
- one long technical document or README,
- intended card size, usually `1024px` wide,
- whether the card should be one long image or split into multiple images.

## Requirements

- Use HTML/CSS, not SVG-only illustrations.
- Text must be selectable in source and exact in render.
- Layout must support long content without overlap.
- Use a consistent section system: hook, root cause, mechanism, workflow, takeaway.
- Keep a hand-drawn educational feel: paper background, ink-like borders, pastel blocks, doodle accents.
- Avoid tiny text and dense paragraphs.
- Avoid decorative complexity that hurts compression or readability.

## Deliverables

- `card.html`
- any local CSS/assets if needed
- exported PNG preview
- short design notes explaining typography, colors, spacing, and reusable components

## Review Criteria

- Does the visual explain the idea faster than prose?
- Is all important text readable at X/Twitter preview sizes?
- Are code/commands/URLs exact?
- Does the long layout breathe instead of cramming?
- Does it feel related to the imagegen reference without copying errors?
