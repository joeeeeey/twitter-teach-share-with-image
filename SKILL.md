---
name: twitter-teach-share-with-image
description: Create high-signal X/Twitter teaching-share posts for technical ideas, engineering notes, AI workflows, repo launches, and small projects, with a clear explanatory image. Use this whenever the user wants to draft, generate, prepare, or publish a technical social post with imagegen-first visuals, HTML-card fallback, or assisted X/Twitter posting.
---

# Twitter Teach Share With Image

Use this skill to turn technical ideas into posts people can understand quickly.

The goal is not "write a tweet." The goal is to package an engineering idea as:

- a sharp teaching angle,
- a short post,
- a visual explanation,
- and a reliable publishing handoff.

## Default Model

```text
technical idea / repo / project
        |
        v
teaching angle and post draft
        |
        v
visual strategy
        |
        +-- short concept: imagegen / GPT Image style infographic
        |
        +-- long or text-heavy concept: built-in HTML teaching-card system
        |
        v
publish-ready artifacts
        |
        v
X/Twitter composer or API handoff
```

## When To Use

Use this skill when the user asks to:

- share a technical thought on X/Twitter,
- announce or explain a repo or small project,
- turn a design doc, README, architecture note, or AI workflow into a social post,
- create a visual explainer for a technical idea,
- generate an image for a post,
- prepare a post with a local image and publish it through browser automation,
- or create a repeatable "technical sharing" workflow.

Do not use it for private messages, non-technical marketing copy, or casual replies without an image or publishing workflow.

## Step 1: Find The Teach-Share Angle

Identify these before writing:

- Audience: who should care?
- Pain: what confusion, friction, or hidden failure does this solve?
- Claim: what is the one thing readers should remember?
- Mechanism: why does it work?
- Proof: repo link, example, screenshot, workflow, benchmark, or concrete artifact.
- CTA: usually a repo link, demo link, or "try this pattern."

If the share depends on live X/Twitter material, collect source evidence before
drafting. Accept public post URLs, reply threads, screenshots, metrics exports,
or scraper output such as
[TweetClaw](https://github.com/Xquik-dev/tweetclaw) results. Use the evidence to
improve the hook, proof, and visual structure. Do not use source tools to
auto-score, schedule, or publish the post.

Keep raw data outside this repo. Save only public links or concise summaries in
`publish-notes.md`, and never store account cookies, API keys, private messages,
or non-public audience data in artifacts.

Prefer a teachable root cause over a vague benefit.

Good shape:

```text
Q: Why does [common technical workflow] fail?

A: Because [root cause].

I built/summarized [thing]:
[mechanism + concrete benefit]

[link]
```

## Step 2: Draft Post Variants

Create 2-3 variants when useful:

- `Q/A`: best for teaching a misconception.
- `Pain bullets`: best for tool or repo launches.
- `Story`: best for "this came from my workflow" posts.

Pick one recommended variant and save the rest.

Keep the final post under the platform limit with margin. Images should carry detail; the post should carry the hook.

## Step 3: Choose Visual Strategy

Use this decision rule:

```text
short concept, few labels, visual metaphor matters
  -> imagegen first

long technical document, exact text matters, many sections, code/commands/tables
  -> HTML card first

imagegen fails, rate limits, or text is too wrong
  -> HTML card fallback

HTML looks too mechanical and text is short enough
  -> imagegen refinement
```

### Imagegen First

Use an image generator when the concept is compact and the image can be expressive.

Prompt structure:

```text
Create a vertical educational infographic poster for X/Twitter.
Style: hand-drawn technical explainer, warm off-white paper, black ink outlines,
pastel yellow/blue/green boxes, small doodle icons, friendly but technical.
Topic: [topic]
Title: [short title]
Sections:
1. [pain]
2. [root cause]
3. [mechanism]
4. [workflow]
5. [effect]
Bottom summary: [one-sentence takeaway]
Keep text large, sparse, and readable. Avoid dense paragraphs.
```

If the user has a preferred internal image generator or skill, use it. Otherwise, create the prompt and tell the user what to run with their image model.

### HTML First For Long Docs

Use HTML when the source material is long or text fidelity matters.

Choose HTML first if any of these are true:

- source doc is longer than about 1,000 words,
- there are more than 6 sections,
- exact code, commands, URLs, or tables must render correctly,
- the image needs many labels,
- the user needs a long poster or carousel-like vertical card,
- imagegen keeps producing text errors.

HTML card guidance:

- fixed-width vertical canvas, usually `1024px` wide,
- long enough for content; do not cram,
- use the built-in `templates/teaching-card/` design system when possible,
- clear hierarchy: hook, root cause, mechanism, workflow, code/commands, takeaway,
- large readable text,
- no tiny dense paragraphs,
- no overlapping text,
- render to PNG and visually inspect before use.

To start an HTML card from the bundled design system:

```bash
python3 /path/to/twitter-teach-share-with-image/scripts/scaffold_teaching_card.py \
  --output-dir /tmp/twitter-teach-share-YYYYMMDD-short-slug/card
```

Edit the generated `card.html`, keeping the component classes from `card.css`.

Render the exact poster element:

```bash
python3 /path/to/twitter-teach-share-with-image/scripts/render_html_card.py \
  --html /tmp/twitter-teach-share-YYYYMMDD-short-slug/card/card.html \
  --output /tmp/twitter-teach-share-YYYYMMDD-short-slug/final.png \
  --lang zh
```

For English cards, use `--lang en`.

## Step 4: Save Artifacts

Use a deterministic folder:

```bash
mkdir -p /tmp/twitter-teach-share-YYYYMMDD-short-slug
```

Save:

- `tweet.md`
- `tweet-variants.md`
- `image-prompt.txt`
- `imagegen.png` or `final.png`
- `card/` with `card.html`, `card.css`, and `card.js` if HTML is used
- `card.png` or `final.png`
- `publish-notes.md`

## Step 5: Prepare Browser Publishing

Use the bundled helper:

```bash
python3 /path/to/twitter-teach-share-with-image/scripts/prepare_x_post.py \
  --tweet-file /tmp/twitter-teach-share-YYYYMMDD-short-slug/tweet.md \
  --image /tmp/twitter-teach-share-YYYYMMDD-short-slug/final.png \
  --open-compose
```

This copies real newlines to the clipboard and opens `https://x.com/compose/post`.

Avoid slow UI paths:

- do not type the compose URL into the browser address bar manually,
- do not put literal `\n` into the clipboard,
- do not browse file picker directories manually.

Fast upload flow with Computer Use:

1. Paste tweet text with `Cmd+V`.
2. Click media upload.
3. In the file picker, press `Cmd+Shift+G`.
4. Enter the exact image path.
5. Press `Return`, then `Open`.
6. Wait for preview and no spinner.
7. Verify text, image, account, and remaining character count.

## Publishing Safety

Posting is public communication. Prepare everything, but ask for explicit final confirmation before the last `Post` / `发帖` click or before any API publish call.

Say:

```text
The post text and image are ready in X composer. The next click publishes publicly from @handle. Confirm and I will post it.
```

If the user says they posted manually, stop and do not click again.

## Optional API Publishing

If a user provides a working API/cookie publishing helper:

- keep cookies/tokens outside this repo,
- never print auth headers or session values,
- still generate and save the same artifacts,
- confirm final account, text, media, and destination before sending.

Use the browser flow unless the API helper already exists and is trusted.

## Quality Checklist

Before publishing:

- Hook is specific.
- Root cause or mechanism is clear.
- Post includes the relevant link.
- Final image is selected intentionally.
- Image text is readable.
- Long docs use HTML when exact text matters.
- HTML cards use the built-in teaching-card system unless there is a better user-provided design.
- Composer shows the image preview.
- Current account is correct.
- Final publish confirmation has been received.
