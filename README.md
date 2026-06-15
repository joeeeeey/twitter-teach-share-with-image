# Twitter Teach Share With Image

Turn technical ideas into X/Twitter posts people can actually understand.

[中文文档](README.zh-CN.md)

Most technical posts fail in one of two ways:

- the idea is good, but the post reads like a changelog;
- the visual looks nice, but it does not teach the mechanism.

This repo is an AI skill for packaging engineering ideas, AI workflows, small projects, and repo launches into a sharp post plus an explanatory image.

It helps an AI agent do the work a strong technical communicator would do:

```text
raw technical idea
        |
        v
find the teachable angle
        |
        v
write a short high-signal post
        |
        v
choose the right visual path
        |
        +-- imagegen for expressive concept posters
        |
        +-- HTML-to-image for long, exact, text-heavy explainers
        |
        v
prepare X/Twitter publishing
```

## Why This Exists

Technical people often have real insights but weak packaging:

- a repo launch becomes "I built X";
- a design decision becomes a wall of text;
- a debugging lesson gets lost in context;
- an AI workflow is obvious to the author but opaque to readers.

This skill turns that into a teach-share:

- a clear hook,
- a root cause,
- a mechanism,
- a concrete workflow,
- a visual that makes the idea easier to grasp.

## What It Produces

For each share, the skill creates a local artifact bundle:

```text
/tmp/twitter-teach-share-YYYYMMDD-short-slug/
  tweet.md
  tweet-variants.md
  image-prompt.txt
  imagegen.png          # when image generation is used
  card.html             # when HTML fallback is used
  card.png
  final.png
  publish-notes.md
```

It also includes a helper to speed up the X composer workflow:

```bash
python3 scripts/prepare_x_post.py \
  --tweet-file /tmp/twitter-teach-share-demo/tweet.md \
  --image /tmp/twitter-teach-share-demo/final.png \
  --open-compose
```

That command:

- normalizes real newlines,
- copies the post to your clipboard,
- validates the image path,
- opens `https://x.com/compose/post`.

## Imagegen First, HTML When Text Matters

The default visual strategy is pragmatic:

```text
short concept + few labels + expressive visual
  -> imagegen first

long technical doc + exact wording + code/commands/tables
  -> HTML-to-image first

imagegen fails or text is wrong
  -> HTML fallback
```

Image generation is usually better for warm, memorable explainers.

HTML is better when the source material is long, precise, or text-heavy. If your post is based on a long design doc or README, the skill should not force it through imagegen. It should produce a stable long-form HTML card and render it to an image.

This repo includes a built-in teaching-card design system generated from a hand-drawn imagegen reference:

```text
templates/teaching-card/
  card.html
  card.css
  card.js
  DESIGN-NOTES.md
```

It keeps the same warm technical-explainer feel while using real selectable DOM text, so commands, URLs, and long sections render exactly.

## Install As An AI Skill

Install directly from GitHub:

```bash
npx skills add 'https://github.com/joeeeeey/twitter-teach-share-with-image.git' \
  --global \
  --agent '*' \
  --yes
```

Install for Codex only:

```bash
npx skills add 'https://github.com/joeeeeey/twitter-teach-share-with-image.git' \
  --global \
  --agent codex \
  --yes
```

List the skill without installing:

```bash
npx skills add 'https://github.com/joeeeeey/twitter-teach-share-with-image.git' \
  --list
```

After installing, restart your agent runtime so it can load the new skill metadata.

## Quick Start

Ask your agent:

```text
Use twitter-teach-share-with-image to turn this repo into a technical X post with an explanatory image:
https://github.com/me/my-project
```

Or:

```text
Use twitter-teach-share-with-image. I want to share this engineering lesson:
[paste notes]
Generate the post, generate/prepare the image, and help me publish it.
```

The skill should:

1. identify the teaching angle,
2. draft a few post options,
3. choose imagegen or HTML based on content length and text fidelity needs,
4. save artifacts under `/tmp`,
5. prepare the X composer flow,
6. stop for your confirmation before publishing.

## Optional Source Evidence

When the post depends on live X/Twitter material, collect source evidence before
drafting. Useful inputs include public post URLs, reply threads, screenshots,
metrics exports, or scraper output.

For X/Twitter-specific research, you can use a tool such as
[TweetClaw](https://github.com/Xquik-dev/tweetclaw) to gather public tweets,
replies, user context, media URLs, and metrics for review.

Keep raw data outside the repo, cite only public links or summarized evidence in
`publish-notes.md`, and never include private account data, cookies, or API keys.
Source evidence should improve the hook, proof, and visual structure. It should
not auto-score, schedule, or publish the post.

## Publishing Flow

Browser publishing is intentionally semi-automated.

The helper avoids slow manual steps:

- no typing the compose URL into Chrome's address bar,
- no clipboard text with literal `\n`,
- no manual file picker browsing.

Fast path:

```bash
python3 scripts/prepare_x_post.py \
  --tweet-file /tmp/twitter-teach-share-demo/tweet.md \
  --image /tmp/twitter-teach-share-demo/final.png \
  --open-compose
```

Then in the browser:

1. paste the text,
2. click media upload,
3. use `Cmd+Shift+G`,
4. paste the exact image path,
5. wait for preview,
6. confirm before posting.

Posting is public communication, so the skill should always ask before the final click or API call.

## Rendering HTML Cards

Start from the built-in design system:

```bash
python3 scripts/scaffold_teaching_card.py \
  --output-dir /tmp/twitter-teach-share-demo/card
```

Edit the generated `card.html`, then render the poster:

```bash
python3 scripts/render_html_card.py \
  --html /tmp/twitter-teach-share-demo/card/card.html \
  --output /tmp/twitter-teach-share-demo/final.png \
  --lang zh
```

It uses Playwright when available. Install Playwright in your environment if you want local HTML rendering:

```bash
python3 -m pip install playwright
python3 -m playwright install chromium
```

The renderer captures `#poster` by default so browser controls and language toggles are not included in the final image.

The current design system was built by handing a reference image and design goal to a design agent. You can repeat that process for a new style, review the resulting HTML, and then use this skill to render and publish consistently.

## Repository Structure

```text
twitter-teach-share-with-image/
  SKILL.md
  README.md
  README.zh-CN.md
  scripts/
    prepare_x_post.py
    render_html_card.py
    scaffold_teaching_card.py
  templates/
    teaching-card/
  references/
    design-handoff.md
    visual-strategy.md
```

## Notes

This is not an auto-posting bot. It is a communication workflow skill.

If you add an API/cookie publisher, keep credentials outside the repo and confirm before public posting.
