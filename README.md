
<div align="center">

<h1>ARKlight Docs Web App</h1>

![Version](https://img.shields.io/badge/Version-V1-blue?style=for-the-badge)
![Built With ARKlight](https://img.shields.io/badge/Built%20with-ARKlight-7B68EE?style=for-the-badge&logo=python&logoColor=white)

![Markdown Authoring](https://img.shields.io/badge/Authoring-Markdown%20%7C%20Alpha-blue)

</div>

A documentation website for ARKlight itself — built in ARKlight — whose UI/UX is a deliberate repurposing of the [`arkster`](https://github.com/rae-ark/arkster) Android reading app's frontend. ARKster organizes a folder of novels into a private, Royal-Road-style reading shelf; this project reuses the same shapes (a landing page with featured/continue/browse sections, a tabbed detail page, a persistent reading-preferences panel, a light/dark theme toggle) to organize ARKlight's own documentation instead.

Nothing here is a fork of arkster's code — Kotlin/Compose and ARKlight's Python-to-static-HTML model are unrelated runtimes. What's reused is the design language and navigation structure: see [`docs/foundational/ui-ux-mapping.md`](docs/foundational/ui-ux-mapping.md) for the full screen-by-screen mapping and why each choice did or didn't carry over.

## Why this pairing

- ARKster's UI is built around browsing a shelf of long-form things you come back to (novels, chapters, arcs) — structurally the same problem as browsing a documentation tree (topics, pages, sections).
- ARKster already solved the exact navigation problems a docs site has: a landing page that surfaces what's new/important without dumping the whole tree, a filterable all-items browse view, a detail page with grouped sub-sections (arcs → doc categories), and a persistent "reading preferences" affordance that doesn't require leaving the content to use.
- Repurposing a reading app's UI for a reading app (long technical docs) is a closer fit than, say, a dashboard or e-commerce template.

## Status

Scaffold stage: repo structure, design docs, and a working `site.py` skeleton demonstrating the mapping with a handful of real pages. Not yet the full ARKlight documentation set — see [`docs/proposal/roadmap.md`](docs/proposal/roadmap.md) for what's left.

## Repo layout

```text
ARKlight-Docs-App/
├── README.md                 - this file
├── docs/                     - this PROJECT's own design/process docs
│   ├── foundational/         - what this is, UI/UX mapping, architecture
│   ├── implementation/       - how the site is actually built
│   └── proposal/             - roadmap / not-yet-done
├── src/
│   └── content/              - the ARKlight documentation CONTENT (Markdown,
│                                alpha-only `# include <markdown.ARKlight>` pages)
│   └── components/           - shared ARKlight components (nav, cards, theme)
│   └── assets/               - images/icons referenced by site.py
│   └── site.py               - the ARKlight entry file (routes + pages)
│   └── arklight.config.py    - build config (see docs/implementation)
│   └── README.md
```

Don't confuse `docs/` (this project's own design notes, written for humans maintaining this repo) with `content/` (the ARKlight-compiled documentation pages that become the actual website). That split mirrors arkster's own repo, which keeps `docs/arkster/` (its design docs) entirely separate from its app code.

## Building

This targets ARKlight-Alpha specifically (not `main`), because the Markdown-authoring preamble (`# include <markdown.ARKlight>`) used for `content/` pages is alpha-only as of this writing. See [`docs/implementation/site-structure.md`](docs/implementation/site-structure.md) for why, and what breaks if you build this against `main` instead.

```bash
git clone https://github.com/ARKlight-Ecosystem/ARKlight-Alpha.git
cd ARKlight-Alpha && pip install -e .
cd ../arklight-docs
ARKLIGHT_ACCEPT_LICENSE=1 arklight build site.py -o ARK --no-open
```

## Badge 

[![Built with ARKlight](https://raw.githubusercontent.com/ARKlight-Ecosystem/ARKlight/main/arklight-badge.svg)](https://github.com/ARKlight-Ecosystem/ARKlight)

## License

This repo's own content (docs, Python site source, design notes) is MIT — see intent in `docs/foundational/README.md`. ARKlight itself is GPLv3 with attribution terms; read `ARKlight-Alpha`'s own `LICENSE` before distributing a built site.
