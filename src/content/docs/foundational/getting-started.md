---
title: Getting Started
description: Installing ARKlight and building your first site.
route: /docs/foundational/getting-started
---

## Getting Started

The standard install is straightforward:

```
pip install arklight
```

That gets you the stable, `main`-pinned compiler — enough for every
Python-authored page, but not for Markdown-authored content, since the
`# include <markdown.ARKlight>` preamble this very project relies on
is alpha-only. The installed CLI has its own built-in way to set that
up without disturbing the stable install:

```
arklight --upgrade-alpha
source ARKlight-Alpha-venv/bin/activate
```

That clones the separate `ARKlight-Alpha` repository and creates an
isolated virtual environment for it next to your project, leaving your
original `arklight` install untouched. Once activated, `arklight` in
that shell runs the alpha compiler instead.

From there, scaffolding a new project is one command:

```
arklight new my-site --template markdown-production
cd my-site
ARKLIGHT_ACCEPT_LICENSE=1 arklight build site.py -o ARK --no-open
```

`ARKLIGHT_ACCEPT_LICENSE=1` is required for any non-interactive build —
a scripted session, a CI job, or an agent like the one that assembled
this site — because ARKlight's license terms can't be accepted through
an interactive y/N prompt when there's no terminal to prompt. Four
templates are available: `simple` and `production` for Python-only
sites, `markdown-simple` and `markdown-production` for sites that mix
in Markdown-authored content the way this one does.

[Back to Foundational](/docs/foundational) · [Browse all docs](/docs)
