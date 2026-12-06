# src — ARKlight-Docs-App

The ARKlight-authored site source for this repo's documentation
project (see the top-level `README.md` for the project's own framing:
an ARKlight docs site whose UI/UX repurposes the
[`arkster`](https://github.com/rae-ark/arkster) Android reading app's
shelf/detail/preferences navigation). This directory is the output of
`arklight new <name> --template markdown-production`, then folded into
`src/` to match the layout the top-level README documents.

## Layout

```
site.py               routes -- the one @site.page(...) decorator lives here
components/
  nav.py                 a registered @component (checked "active" prop)
  footer.py               a plain function -- both work, mix freely
  markdown_style.py       reference only -- the ark-md-* classes content/*.md
                          already gets styled with, see its own docstring
pages/
  home.py                 Python-authored: the "/" route
content/
  about.md                Markdown-authored: routed to "/about" automatically
  guide.md                Markdown-authored: routed to "/guide" automatically
assets/                  icon, images, fonts -- copied into the build
tests/                   build smoke tests (pytest)
arklight.config.py       optional project settings, all commented out
```

This layout mixes both authoring formats on purpose: `/` is a
Python-authored page (`pages/home.py`, sharing `components/nav.py`/
`components/footer.py`), while `/about` and `/guide` are
Markdown-authored (`content/about.md`, `content/guide.md`) -- no
Python, HTML, or CSS needed for either. Both go through the exact same
`arklight build`; nothing about the output tells them apart.

## Build it

`# include <markdown.ARKlight>` (used by `content/*.md`) is
alpha-only as of this writing — build against the `ARKlight-Alpha`
venv at the repo root, not the `main`-pinned `arklight` elsewhere in
this environment. **Standard path** (what this project was scaffolded
and built with — see the top-level README's "Building" section for
the full rationale):

```
pip install arklight                           # once, if not already installed
arklight --upgrade-alpha                       # from the repo root: sets up ../ARKlight-Alpha + ../ARKlight-Alpha-venv
source ../ARKlight-Alpha-venv/bin/activate
cd src                                          # if not already here
ARKLIGHT_ACCEPT_LICENSE=1 arklight build site.py -o ARK --no-open
```

With that venv active, `arklight search --help` is worth reading once:
this is an editable source checkout, so (unlike a plain wheel install)
`arklight search --retrieve-doc [--foundational|--proposals|...] [--file NAME [--section QUERY]]`
pulls real content straight out of the installed ARKlight-Alpha
`docs/` tree — the thing to reach for before writing a new
`content/*.md` page from memory.

This writes `ARK/index.html`, `ARK/about.html`, `ARK/guide.html`,
`ARK/styles.css`, and `ARK/arklight.js`, then opens `ARK/index.html`
in your default browser (pass `--no-open` to skip that). Anything in
`assets/` is copied into `ARK/assets/` automatically.

While editing, `arklight live-streaming --subscribe site.py` rebuilds
and reloads on every save.

## Test it

```
pip install pytest
pytest
```

`tests/test_site.py` builds the real site, so a broken import, a
misspelled component, a missing required prop, or a route collision
between a Markdown file and `@site.page(...)` fails there.

## Adding a page

**Markdown-authored** (the usual way for an ordinary content page):
add a new file under `content/` -- its route is derived from its path
(`content/pricing.md` -> `/pricing`) unless its own front matter sets
`route: /somewhere-else`. Nothing else to wire up; `arklight build`
discovers it automatically. Add its output file to `ROUTES` in
`tests/test_site.py`.

**Python-authored** (for a page that needs real logic, state, or a
component the Markdown mapping table does not cover):

1. Add `pages/<name>.py` with a function that returns `Page(...)`
   (copy `pages/home.py` as a starting point).
2. In `site.py`, import it and add a decorated wrapper:

   ```python
   from pages.<name> import <name>

   @site.page("/<route>")
   def <name>_page():
       return <name>()
   ```
3. Add the route to `ROUTES` in `tests/test_site.py`.

Either way, a route claimed twice -- by two Markdown files, or by a
Markdown file and a `@site.page(...)` function -- is a build error
naming both sources, never a silent "last one wins."

## Make it installable (PWA)

```
arklight build site.py -o ARK
arklight pwa ARK --name "docs_app_scaffold" --icon assets/icon.svg:any
```

Re-run `arklight pwa` after every `arklight build`.

## Reference material: real ARKlight projects

Since this site's whole job is documenting ARKlight itself, its
content should draw on actual ARKlight projects rather than invented
examples. Cloned locally for reference (not vendored into this repo)
from the `ARKlight-Ecosystem` and `ARKlight-Test-Collections` GitHub
orgs — summarized here so `content/*.md` can cite real, checkable
behavior instead of guessing:

- **`ARKlight-Ecosystem/.github`** — the org profile README: the
  ecosystem's own framing ("write Python, ship a plain
  dependency-free website") and a pointer to the C sibling project,
  `carklight` (a separate compiled C library sharing ARKlight's name
  and lineage, under its own GPLv3 + linking-exception terms — not
  something this docs site covers).
- **`ARKlight-Test-Collections/Field-Notes`** — the cleanest minimal
  "production" template in the wild: `site.py` with routes only,
  `pages/`/`components/`/`content/`/`assets/` split exactly like this
  project's own layout above. Good source for a "project structure"
  doc page.
- **`ARKlight-Test-Collections/Sketchboard`** — an Excalidraw-style
  local-first drawing board (selection, move/resize/rotate, grouping,
  freehand/shape tools, undo/redo, JSON/PNG export, local autosave).
  The canonical real example of the `script-extension` escape hatch —
  its canvas/pointer-handling code lives in one large registered
  `ScriptExtension` subclass. Good source for an "escape hatches /
  when the closed vocabulary isn't enough" doc page.
- **`ARKlight-Test-Collections/Clipboard-Reader-For-Markdown-Files`**
  — a native Android app (Markdown clipboard reader with
  text-to-speech) authored entirely in ARKlight, zero hand-written
  Kotlin/Java. Hits the same closed-vocabulary wall as Sketchboard, for
  clipboard access and TTS instead of canvas. Good source for a
  "mobile/Android packaging" doc page.
- **`ARKlight-Test-Collections/Notepad-for-Linux`** — an ARKlight
  frontend (Python-in, HTML-out, no hand-written JS) in front of a
  real Flask backend that does the actual filesystem/editing work;
  vendors the real Notepad++ source read-only as a behavior reference.
  Good source for a "when to pair ARKlight with a real backend instead
  of faking one with `script-extension`" doc page — this is the
  pattern the compiler's own docs recommend.
- **`ARKlight-Test-Collections/Product-Showcase`** — a "production
  track" demo: three products, a comparison page, a gallery, one
  source shipping three ways (plain web build, installable PWA, and a
  single portable offline `.ark` file). Good source for a "packaging
  and distribution" doc page (`pack`/`unpack`/`pwa`).
- **`ARKlight-Test-Collections/News-Website`** — an in-progress,
  page-by-page ARKlight rebuild of freeCodeCamp's news site, with the
  original Eleventy/Ghost source kept under `Source/` for side-by-side
  comparison. Useful for a "migrating an existing site to ARKlight"
  doc page, precisely because the before/after is preserved rather
  than replaced.
- **`ARKlight-Test-Collections/Petit-Four`** — not yet inventoried
  past its README; check before citing.

Version caveat, straight from the `arklight-sites` skill: several
third-party ARKlight projects in the wild pin old compiler versions
and document workarounds for bugs long since fixed upstream. Before
citing a pattern from any of the above as current ARKlight behavior,
check it against the version actually installed here
(`arklight --version` / `ARKlight-Alpha-venv`'s own), not just against
what that project's own README claims.
