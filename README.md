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

Nothing here is a fork of arkster's code — Kotlin/Compose and ARKlight's Python-to-static-HTML model are unrelated runtimes. What's reused is the design language and navigation structure. Full rationale, scope, and non-goals live in [`docs/foundational/`](docs/foundational) — start at [`what-is-this.md`](docs/foundational/what-is-this.md) — rather than repeated here.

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

Captured with Playwright against a real `arklight build` output, served locally — not mockups. Re-capture after any UI change so these don't drift from the live site.

</details>

## Status

Building, with real content: five routes (`/`, `/about`, `/docs`, `/docs/foundational`, `/settings`), three Markdown-authored Foundational doc pages, and a passing `tests/test_site.py`. Only the Foundational doc category has real content so far — see [`docs/proposal/roadmap.md`](docs/proposal/roadmap.md) for what's left and why, and [`docs/implementation/`](docs/implementation) for exactly what a build produces today.

> [!NOTE]
> `docs/foundational/ui-ux-mapping.md` currently argues against a dedicated settings page, but `/settings` exists in `site.py` and builds today (see the screenshots above). Code + a real build win over a stale foundational doc — see [`docs/implementation/m3-rollout.md`](docs/implementation/m3-rollout.md) for how that page came to exist anyway.

Bump the "Build last verified" badge at the top of this file whenever you re-check the above.

## Repo layout

```text
ARKlight-Docs-App/
├── README.md                 - this file
├── assets/screenshots/        - README screenshots, captured from a real build
│                                (re-capture after UI changes)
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

This targets ARKlight-**Alpha**, not `main` (why: [`docs/implementation/site-structure.md`](docs/implementation/site-structure.md)).

```bash
pip install arklight                           # stable main, needs Python >= 3.10
arklight --upgrade-alpha                       # creates ./ARKlight-Alpha + ./ARKlight-Alpha-venv
source ARKlight-Alpha-venv/bin/activate
cd src
ARKLIGHT_ACCEPT_LICENSE=1 arklight build site.py -o ARK --no-open
```

Manual alternative and `arklight search --retrieve-doc` tips: [`docs/implementation/site-structure.md`](docs/implementation/site-structure.md).

## Native wrappers (evaluation only)

[`.github/workflows/native-wrappers.yml`](.github/workflows/native-wrappers.yml) is a manual-dispatch workflow that scaffolds Android/Desktop wrappers around the built site and uploads them as artifacts, for a human to look at — not a merge gate, and not documented further here; see the workflow file itself.

## Badge 

[![Built with ARKlight](https://raw.githubusercontent.com/ARKlight-Ecosystem/ARKlight/main/arklight-badge.svg)](https://github.com/ARKlight-Ecosystem/ARKlight)

## License

This repo's own content (docs, Python site source, design notes) is MIT — see intent in `docs/foundational/README.md`. ARKlight itself is GPLv3 with attribution terms; read `ARKlight-Alpha`'s own `LICENSE` before distributing a built site.
