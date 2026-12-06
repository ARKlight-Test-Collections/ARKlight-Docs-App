<div align="center">

<img src="src/assets/icon.svg" width="150" alt="Icon">

<h1>ARKlight Docs Web App</h1>

![Version](https://img.shields.io/badge/Version-V1-blue?style=for-the-badge)
![Built With ARKlight](https://img.shields.io/badge/Built%20with-ARKlight-7B68EE?style=for-the-badge&logo=python&logoColor=white)

![Markdown Authoring](https://img.shields.io/badge/Authoring-Markdown%20%7C%20Alpha-blue)
![Last verified](https://img.shields.io/badge/Build%20last%20verified-2026--12--06-4B95DE?style=flat)

</div>

<h4 align="center">
  <a href="docs/foundational/ui-ux-mapping.md">UI/UX mapping</a> |
  <a href="docs">Documentation</a> |
  <a href="docs/proposal/roadmap.md">Roadmap</a>
</h4>

A documentation website for ARKlight itself — built in ARKlight — whose UI/UX is a deliberate repurposing of the [`arkster`](https://github.com/rae-ark/arkster) Android reading app's frontend. ARKster organizes a folder of novels into a private, Royal-Road-style reading shelf; this project reuses the same shapes (a landing page with featured/continue/browse sections, a tabbed detail page, a persistent reading-preferences panel, a light/dark theme toggle) to organize ARKlight's own documentation instead.

Nothing here is a fork of arkster's code — Kotlin/Compose and ARKlight's Python-to-static-HTML model are unrelated runtimes. What's reused is the design language and navigation structure: see [`docs/foundational/ui-ux-mapping.md`](docs/foundational/ui-ux-mapping.md) for the full screen-by-screen mapping and why each choice did or didn't carry over.

<details>
<summary><b>Screenshots</b></summary>

<table>
  <tr>
    <td colspan="2">
      <img src="assets/screenshots/home.png" alt="Home page" width="100%">
    </td>
  </tr>
  <tr>
    <td colspan="2" align="center"><sub>Home — featured doc + "pick up where you left off" cards</sub></td>
  </tr>
  <tr>
    <td width="50%"><img src="assets/screenshots/docs-browse.png" alt="Browse all docs page"></td>
    <td width="50%"><img src="assets/screenshots/doc-detail.png" alt="Doc detail page"></td>
  </tr>
  <tr>
    <td align="center"><sub>Browse all docs (chip-filtered grid)</sub></td>
    <td align="center"><sub>Doc detail — "What ARKlight Is"</sub></td>
  </tr>
  <tr>
    <td width="50%"><img src="assets/screenshots/about.png" alt="About page"></td>
    <td width="50%"><img src="assets/screenshots/settings.png" alt="Settings page"></td>
  </tr>
  <tr>
    <td align="center"><sub>About</sub></td>
    <td align="center"><sub>Settings</sub></td>
  </tr>
</table>

Captured with Playwright against a real `arklight build` output, served locally — not mockups. Re-capture after any UI change (build `src/`, serve the `ARK/` output, screenshot each route) so these don't drift from the live site; see "Keeping this README honest" below.

</details>

## Why this pairing

- ARKster's UI is built around browsing a shelf of long-form things you come back to (novels, chapters, arcs) — structurally the same problem as browsing a documentation tree (topics, pages, sections).
- ARKster already solved the exact navigation problems a docs site has: a landing page that surfaces what's new/important without dumping the whole tree, a filterable all-items browse view, a detail page with grouped sub-sections (arcs → doc categories), and a persistent "reading preferences" affordance that doesn't require leaving the content to use.
- Repurposing a reading app's UI for a reading app (long technical docs) is a closer fit than, say, a dashboard or e-commerce template.

## Status

Building, with real content: `src/` holds a working ARKlight-Alpha project — `site.py` (five routes: `/`, `/about`, `/docs`, `/docs/foundational`, `/settings`), `pages/` (`home`, `about`, `docs_browse`, `docs_foundational`, `settings`, all Python-authored), `components/` (`nav`, `footer`, `theme_toggle`, `markdown_style`), `content/docs/foundational/` (three Markdown-authored pages: What ARKlight Is, Getting Started, CLI Reference), `assets/`, and `arklight.config.py`. `ARKLIGHT_ACCEPT_LICENSE=1 arklight build site.py -o ARK --no-open` (from inside `src/`) succeeds and emits **8 HTML pages** — `index.html`, `about.html`, `docs.html`, `docs/foundational.html`, `settings.html`, and the three Markdown pages under `docs/foundational/`, discovered straight from `content/docs/foundational/*.md` via `# include <markdown.ARKlight>` — plus `styles.css`, `arklight.js`, `robots.txt`, `og-image.svg`, a build `sbom.txt`, and the icon/asset set, 22 files in total. `tests/test_site.py` (pytest) covers every route. Every component the site uses has been checked against the installed compiler's own schema with `arklight search`, not assumed from memory.

> [!NOTE]
> A `/settings` route exists in `site.py` and builds today (see the screenshots above), even though [`docs/foundational/ui-ux-mapping.md`](docs/foundational/ui-ux-mapping.md) currently argues a dedicated settings page is unnecessary ceremony for a two-state theme toggle. That project doc hasn't caught up to the code yet — treat `site.py` and a real build as the source of truth over any one foundational doc if the two disagree, and see [`docs/implementation/m3-rollout.md`](docs/implementation/m3-rollout.md) for the settings page's own history.

Still not the full ARKlight documentation set — only the Foundational category has real pages so far; Implementation and Proposal are named in the IA but have no content yet. See [`docs/proposal/roadmap.md`](docs/proposal/roadmap.md) for what's left.

## Keeping this README honest

The numbers above (route count, page count, file list, screenshots) are read off a real build, not typed from memory, and they will drift the moment `site.py` changes. Before trusting this section — or re-generating it — re-run the build and look:

```bash
cd src
source ARKlight-Alpha-venv/bin/activate      # or re-create it: arklight --upgrade-alpha
ARKLIGHT_ACCEPT_LICENSE=1 arklight build site.py -o ARK --no-open
find ARK -type f | sort                      # the actual current file/page list
```

Then serve `src/ARK/` (e.g. `python3 -m http.server`) and screenshot each route (Playwright, or any browser) to refresh `assets/screenshots/`. The "Build last verified" badge at the top of this file should get bumped to the date that was last done.

## Repo layout

```text
ARKlight-Docs-App/
├── README.md                 - this file
├── assets/screenshots/        - README screenshots, captured from a real build
│                                (see "Keeping this README honest")
├── .github/workflows/
│   └── native-wrappers.yml   - manual-dispatch: scaffold + build Android/Desktop
│                                wrappers of the built site (evaluation only)
├── docs/                     - this PROJECT's own design/process docs
│   ├── foundational/         - what this is, UI/UX mapping, architecture
│   ├── implementation/       - how the site is actually built
│   └── proposal/             - roadmap / not-yet-done
├── src/
│   ├── site.py                - the ARKlight entry file (routes: /, /about, /docs,
│   │                             /docs/foundational, /settings)
│   ├── pages/                 - Python-authored pages (home, about, docs_browse,
│   │                             docs_foundational, settings)
│   ├── components/            - shared ARKlight components (nav, footer, theme
│   │                             toggle, markdown-class reference)
│   ├── content/docs/foundational/ - Markdown-authored doc pages (alpha-only
│   │                             `# include <markdown.ARKlight>`)
│   ├── assets/                - images/icons referenced by site.py
│   ├── tests/test_site.py     - build smoke tests (pytest)
│   ├── arklight.config.py     - build config (see docs/implementation)
│   └── README.md
```

Don't confuse `docs/` (this project's own design notes, written for humans maintaining this repo) with `content/` (the ARKlight-compiled documentation pages that become the actual website). That split mirrors arkster's own repo, which keeps `docs/arkster/` (its design docs) entirely separate from its app code.

## Building

This targets ARKlight-Alpha specifically (not `main`), because the Markdown-authoring preamble (`# include <markdown.ARKlight>`) used for `content/` pages is alpha-only as of this writing. See [`docs/implementation/site-structure.md`](docs/implementation/site-structure.md) for why, and what breaks if you build this against `main` instead.

**Standard path** — `pip install` the stable package, then let its own `--upgrade-alpha` flag set up an isolated ARKlight-Alpha checkout + venv next to your project, without touching that install. This is what this repo was scaffolded and built with, and is the path to default to:

```bash
pip install arklight                           # stable main, needs Python >= 3.10
arklight --upgrade-alpha                       # confirms, then creates ./ARKlight-Alpha + ./ARKlight-Alpha-venv
source ARKlight-Alpha-venv/bin/activate        # swap in ARKlight-Alpha for this shell
cd src
ARKLIGHT_ACCEPT_LICENSE=1 arklight build site.py -o ARK --no-open
```

Once the alpha venv is activated, `arklight search --help` is worth a look: in an editable/source checkout like this one (unlike a plain wheel install) `arklight search --retrieve-doc` works, so `arklight search --retrieve-doc --foundational` (etc.) pulls real doc-tree content straight from the installed ARKlight-Alpha source — useful when writing this project's own `content/*.md` pages against something checkable rather than from memory.

Manual alternative, only if you specifically want to manage the ARKlight-Alpha checkout yourself instead of letting `--upgrade-alpha` do it (same end state, more steps):

```bash
pip install arklight
git clone https://github.com/ARKlight-Ecosystem/ARKlight-Alpha.git
cd ARKlight-Alpha && pip install -e .
cd ../src
ARKLIGHT_ACCEPT_LICENSE=1 arklight build site.py -o ARK --no-open
```

## Native wrappers (evaluation only)

[`.github/workflows/native-wrappers.yml`](.github/workflows/native-wrappers.yml) is a manual-dispatch (`workflow_dispatch`, never runs on push) workflow that builds `src/site.py`, then runs `arklight android scaffold` and `arklight desktop scaffold` against the output and uploads a debug APK and a smoke-tested Linux desktop binary as artifacts. `android`/`desktop` are alpha-only subcommands (not on ARKlight's stable `main`), consistent with this whole project's ARKlight-Alpha dependency above. It's modeled directly on [`ARKlight-Ecosystem/Data_Viz_With_ARKlight_Alpha_Compiler`](https://github.com/ARKlight-Ecosystem/Data_Viz_With_ARKlight_Alpha_Compiler)'s own `native-wrappers.yml`, minus its chart-asset generation step (this project has none). It exists to produce something a human can download and look at, not as a merge gate.

## Badge 

[![Built with ARKlight](https://raw.githubusercontent.com/ARKlight-Ecosystem/ARKlight/main/arklight-badge.svg)](https://github.com/ARKlight-Ecosystem/ARKlight)

## License

This repo's own content (docs, Python site source, design notes) is MIT — see intent in `docs/foundational/README.md`. ARKlight itself is GPLv3 with attribution terms; read `ARKlight-Alpha`'s own `LICENSE` before distributing a built site.
