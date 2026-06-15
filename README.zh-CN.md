# Twitter Teach Share With Image 中文说明

[English README](README.md)

把技术想法变成别人真的能看懂的 X/Twitter 图文分享。

很多技术分享不是内容不行，而是包装方式不行：

- repo 明明有价值，但发出来像 changelog；
- 技术判断很重要，但写成了一大段背景；
- AI workflow 很有启发，但读者看不出机制；
- 图很好看，但没有解释核心问题。

这个 repo 是一个 AI skill，用来帮助技术人把工程思考、小项目、repo launch、AI 工作流、设计决策，整理成：

- 一个清楚的 hook；
- 一个可解释的 root cause；
- 一个短而有力的推文；
- 一张能帮助理解的图；
- 一个可控的 X/Twitter 发布流程。

## 核心流程

```text
原始技术想法 / repo / 项目
        |
        v
提炼 teach-share 角度
        |
        v
生成短推文
        |
        v
选择视觉路径
        |
        +-- 概念短、适合视觉表达：imagegen 优先
        |
        +-- 文档长、文字必须准确：HTML -> image 优先
        |
        v
准备发布 artifacts
        |
        v
辅助打开 X composer，最后发布前确认
```

## 为什么需要它

技术人经常有好 insight，但发帖时容易变成：

- "我做了一个 X"；
- "这是我的 README"；
- "这里有一个很长的 design doc"；
- "我贴一张图，但图和文字没形成教学关系"。

这个 skill 的目标是把分享变成 teach-share：

- 先讲痛点；
- 再讲根因；
- 再讲机制；
- 最后用图把结构讲清楚。

## 输出什么

每次分享会生成一个本地目录：

```text
/tmp/twitter-teach-share-YYYYMMDD-short-slug/
  tweet.md
  tweet-variants.md
  image-prompt.txt
  imagegen.png
  card.html
  card.png
  final.png
  publish-notes.md
```

也提供一个发帖准备脚本：

```bash
python3 scripts/prepare_x_post.py \
  --tweet-file /tmp/twitter-teach-share-demo/tweet.md \
  --image /tmp/twitter-teach-share-demo/final.png \
  --open-compose
```

它会：

- 规范化真实换行；
- 把推文复制到剪贴板；
- 检查图片路径；
- 打开 `https://x.com/compose/post`。

## imagegen 优先，但长文档用 HTML

这个 skill 的一个关键判断是：不是所有内容都适合 imagegen。

```text
短概念、少量标签、希望图更有记忆点
  -> imagegen 优先

长技术文档、命令/代码/URL/表格必须准确
  -> HTML -> image 优先

imagegen 失败或文字错误明显
  -> fallback 到 HTML
```

imagegen 的优势是风格自然、有传播感。

HTML 的优势是稳定、可控、文字准确，适合长设计文档、README、架构说明、复杂步骤。

这个 repo 已经内置了一套由 Claude Design 基于 imagegen 参考图做出的 HTML teaching-card design system：

```text
templates/teaching-card/
  card.html
  card.css
  card.js
  DESIGN-NOTES.md
```

它的目标是保留手绘技术解释图的温暖质感，同时所有文字都是真实 DOM 文本，适合长文档、命令、URL、代码、表格等需要准确渲染的内容。

## 作为 AI Skill 安装

直接从 GitHub 安装：

```bash
npx skills add 'https://github.com/joeeeeey/twitter-teach-share-with-image.git' \
  --global \
  --agent '*' \
  --yes
```

只安装给 Codex：

```bash
npx skills add 'https://github.com/joeeeeey/twitter-teach-share-with-image.git' \
  --global \
  --agent codex \
  --yes
```

只查看：

```bash
npx skills add 'https://github.com/joeeeeey/twitter-teach-share-with-image.git' \
  --list
```

安装后重启 agent runtime，让它重新加载 skill metadata。

## 快速开始

对 agent 说：

```text
Use twitter-teach-share-with-image，帮我把这个 repo 做成一个技术分享 X 帖子，并配一张解释图：
https://github.com/me/my-project
```

或者：

```text
Use twitter-teach-share-with-image。
我想分享这个工程思考：
[贴你的 notes]
帮我生成文案、配图，并辅助发 X。
```

agent 应该会：

1. 提炼分享角度；
2. 给出 2-3 个文案版本；
3. 根据内容长度选择 imagegen 或 HTML；
4. 把 artifacts 保存到 `/tmp`；
5. 打开 X composer 并上传图；
6. 最后发布前停下来让你确认。

## 可选来源证据

如果这次分享依赖真实的 X/Twitter 讨论、回复、截图、指标或搜索结果，先收集来源证据再写文案。

做 X/Twitter 调研时，可以用
[TweetClaw](https://github.com/Xquik-dev/tweetclaw) 这类工具收集公开推文、回复、用户上下文、媒体 URL 和指标，作为人工 review 的材料。

原始数据不要放进 repo。只在 `publish-notes.md` 里引用公开链接或总结后的证据，不要写入私密账号数据、cookie 或 API key。来源证据只用于加强 hook、proof 和图片结构，不负责自动评分、定时或发布。

## 发布流程优化

这套流程会避免几个慢点：

- 不在 Chrome 地址栏手打 compose URL；
- 不把字面量 `\n` 放进剪贴板；
- 不在文件选择器里慢慢翻目录。

推荐流程：

```bash
python3 scripts/prepare_x_post.py \
  --tweet-file /tmp/twitter-teach-share-demo/tweet.md \
  --image /tmp/twitter-teach-share-demo/final.png \
  --open-compose
```

然后在浏览器里：

1. 粘贴文案；
2. 点击上传媒体；
3. 文件选择器按 `Cmd+Shift+G`；
4. 粘贴精确图片路径；
5. 等图片 preview 出来；
6. 确认账号、文案、图片；
7. 最后发布前明确确认。

## HTML 卡片渲染

从内置 design system 创建一张卡：

```bash
python3 scripts/scaffold_teaching_card.py \
  --output-dir /tmp/twitter-teach-share-demo/card
```

编辑生成的 `card.html` 后渲染：

```bash
python3 scripts/render_html_card.py \
  --html /tmp/twitter-teach-share-demo/card/card.html \
  --output /tmp/twitter-teach-share-demo/final.png \
  --lang zh
```

它优先使用 Playwright。需要本地渲染时安装：

```bash
python3 -m pip install playwright
python3 -m playwright install chromium
```

renderer 默认只截 `#poster` 元素，不会把页面上的语言切换控件截进去。英文卡片用 `--lang en`。

## 目录结构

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

## 注意

这不是自动刷帖 bot，而是一个技术表达 workflow skill。

如果后续接 cookie/API 发帖，凭证必须放在 repo 外，并且公开发布前仍然要确认。
