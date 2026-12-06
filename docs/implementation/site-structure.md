# Site structure

```
site.py                  - entry file; every @site.page(...) lives here (required —
                            ARKlight's AST-only route discovery only scans the entry
                            file, not imported modules; see arklight-sites skill
                            gotcha #3)
components/
  nav.py                 - shared nav() + theme/density toggle buttons
  cards.py                - doc-card, category-tab, filter-chip helpers
  theme.py                - the STYLES dict (see docs/foundational/design-system.md)
content/
  foundational/*.md       - Markdown-authored doc pages (alpha-only, see below)
  implementation/*.md
assets/                   - images referenced by site.py / content pages
arklight.config.py        - build-time config (overdrive paths, if ever needed)
```

`site.py` itself stays a thin router: it imports page-building
functions from `components/` and a small number of hand-written page
modules, and holds only the `@site.page(...)`-decorated functions
themselves, per the mandatory entry-file pattern.

## The Markdown-content dependency, and its real rough edges

Two things pushed this project onto **ARKlight-Alpha** specifically:

1. `content/**/*.md` pages are discovered and built via
   `# include <markdown.ARKlight>` — alpha-only, confirmed unrecognized
   on a real `main` 0.70.2 build.
2. Everything else (`/`, `/docs`, `/about`, the nav/theme/density
   toggles) is ordinary ARKlight vocabulary that would build on
   `main` too.

This is a real, documented tradeoff, not a free convenience — the
`arklight-examples` skill's alpha-vs-main notes list three concrete
gaps this project inherits and has to work around:

- **No shared layout.** A Markdown-discovered page gets ARKlight's own
  synthesized minimal nav/footer, not this project's `nav()` component
  — so a doc page authored as Markdown looks visibly different from
  one authored as hand-written Python (`/about`, `/docs`). **Decision:**
  until that gets fixed upstream, keep Markdown authoring to true
  prose-only reference pages where the visual inconsistency is most
  tolerable, and keep anything with interactive chips/tabs (category
  pages, the home/browse pages) as hand-written Python.
- **The two authoring modes don't know about each other at build
  time.** Markdown routes are discovered after `site.py` already
  imported, so nothing here can programmatically assert "every
  Markdown doc file has a matching nav entry" — that has to be
  maintained by hand. `content-pipeline.md` tracks the current list.
- **The link is one-directional.** A Markdown page's synthesized nav
  only lists itself; every Markdown page needs an explicit
  hand-written `Link(...)` back to `/docs` or its category page
  placed in the Markdown source itself, or it's a dead end.

None of this is a reason to avoid Markdown authoring entirely — it's
a real, working feature, just a preview-quality one. It's scoped here
to the handful of reference pages listed in `content-pipeline.md`,
not the primary authoring path for the whole site.

## Build

```bash
ARKLIGHT_ACCEPT_LICENSE=1 arklight build site.py -o ARK --no-open
```

`arklight build --debug` for a full traceback if something fails to
register — see the `arklight-sites` skill's debugging checklist before
assuming a bug in this project's own code.
