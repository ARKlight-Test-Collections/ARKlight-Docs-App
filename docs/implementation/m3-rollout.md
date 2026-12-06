# Material 3 rollout

How the arkster-derived Material 3 treatment (`components/m3.py`,
`docs/foundational/ui-ux-mapping.md`) is spreading from the Home page
to the rest of the site. Staged rather than one big patch, so each
step is independently buildable/testable and the diff for any one
stage stays reviewable.

## Stage 0 — Home (shipped)

`pages/home.py` is a full, bespoke M3 port: AppBar, NavRail, search
pill, featured hero, "continue" shelf, browse-all card — see that
file's own docstring and `components/m3.py`.

## Stage 1 — Shared shell on every Python-authored page (this patch)

`components/m3.py` gained `PageShell(active, title, *content)`:
AppBar + NavRail wrapping arbitrary content, factored out of Home's
own layout. `pages/about.py`, `pages/docs_browse.py`,
`pages/docs_foundational.py`, and `pages/settings.py` now build on
`PageShell` instead of the old `NavBar()` + `footer()` pair, so every
page shares the same top bar / nav rail chrome as Home.

Deliberately **not** done this stage: each page's *inner* content
(headings, cards, chips, settings rows) is carried over byte-for-byte
in its old, pre-M3 markup and CSS classes. That's why, right now:

- The AppBar title and each page's own `Heading(...)` say the same
  thing twice (e.g. "About" in the top bar, "About" again just below
  it) — Stage 2 below removes the duplicate once each page's content
  is actually re-laid-out, rather than guessing at a final heading
  treatment now.
- `/docs`'s chip row and card grid are still `.chip-row`/`.card-grid`,
  not Material 3 chips/cards — `test_docs_browse_page_has_category_chips`
  in `tests/test_site.py` still checks for `.chip-row` on purpose.
- `/settings` has two independent theme-toggle controls on screen at
  once (the AppBar's icon button, and the page's own row-level
  `ThemeToggle()`) — both flip the same `.theme-dark` body class, so
  this is redundant, not broken.

This is the same tradeoff `Product-Showcase`'s service-oriented layout
vs. its (obsolete) workarounds makes in the `arklight-examples` skill:
reuse the shape that's still good (the shell), don't drag forward
what still needs real rework (the content), and don't block the
first on the second.

## Stage 2 — `/about` (shipped)

Re-laid the About copy as Material 3 body text: dropped the duplicate
`Heading("About")` now that the AppBar alone carries the title, and
added `.md-body` (body-large, the primary "what this is" paragraph)
and `.md-body-muted` (body-medium/muted, the source-attribution line)
to `components/m3.py`, replacing the old `.muted`/plain-`Text`
treatment. Lowest-risk page to start with — no interactive state, no
chip/card grid to redesign — which is why it went first.

## Stage 3 — `/docs` (browse) and `/docs/foundational`

Re-skin the category chip row and the card grids as Material 3 filter
chips and `ContinueCard`/`md-card`-style cards (extending
`components/m3.py` with a `FilterChip` and a plain `DocCard` rather
than reusing Home's `ContinueCard` verbatim, since these grids are
longer than Home's two-item shelf and don't need the icon thumbnail).
`docs_browse.py`'s `State("category", "all")` + `Show(Predicate...)`
reactive filtering carries over unchanged — only the visual treatment
of the chips/cards changes, not the filtering mechanism.
`test_docs_browse_page_has_category_chips` gets updated alongside the
markup change, in the same patch that makes it, not before.

## Stage 4 — `/settings` (shipped, reshaped beyond original scope)

Re-skinned the settings rows as Material 3 list items — real leading
icons (`components/m3.py`'s `.md-ic-*` mask system) instead of the old
letter-in-a-circle placeholders (`Text("T")`/`Text("A")`/`Text("S")`),
a trailing chevron, real elevation (`.md-settings-card`) — via the new
`SettingsRow(icon, title, subtitle, href)` component.

This stage was originally scoped as "re-skin the existing rows in
place." It ended up going further: **Settings is now an index of
destinations** (Theme, Privacy, Terms & Conditions, About), not a
single page mixing an inline theme control with inline About rows —
see `pages/settings.py`, `pages/settings_themes.py`,
`pages/settings_privacy.py`, `pages/settings_terms.py`, and
`pages/settings_about.py`. This also reverses two earlier scaffold
decisions that are now out of date:

- **The Theme destination is back.** `docs/foundational/
  ui-ux-mapping.md`'s "Settings → Theme screen" row previously
  collapsed Theme into a bare nav toggle because a two-state switch
  didn't justify a whole page on its own. That reasoning held only
  while Settings had nothing else to route to; now that Settings is a
  real index with Privacy/Terms/About as siblings, a dedicated
  `/settings/themes` page is consistent with the rest of the index
  rather than a special case. The control itself (`ThemeToggle()`,
  the swatch-preview pair) didn't change — only where it lives.
- **Privacy and Terms & Conditions exist again.**
  `docs/foundational/architecture.md`'s route table and
  `docs/proposal/roadmap.md`'s "Open questions" both dropped these at
  the original scaffold stage as unnecessary for a fully static,
  no-collection site. That premise hasn't changed — there's still no
  server, no accounts, no `Provider` integration — so rather than ship
  placeholder legal boilerplate, `pages/settings_privacy.py` states
  the real, checked-against-the-code facts (no `State(persist=True)`
  anywhere in this project, no third-party scripts/fonts), and
  `pages/settings_terms.py` just restates this repo's own MIT
  licensing (and ARKlight's separate GPLv3 terms) rather than
  inventing new terms.
- **The double theme-toggle Stage 1 flagged is resolved**, per the
  "most likely" guess this stage originally made: `AppBar` (components/
  m3.py) no longer renders a theme-toggle icon at all — the one real,
  live control lives only on `/settings/themes`, reached from the
  Settings icon like any other destination.
- **About has two entry points on purpose.** `/settings/about` shows
  the exact same copy as the top-level `/about` (imported from
  `pages.about`, not re-typed) rather than being collapsed into one
  route — arkster itself exposes "about" info from more than one
  place (a dedicated screen, plus Settings → About), and this mirrors
  that.

## Stage 5 — Cleanup (shipped)

`components/nav.py` and `components/footer.py` had no remaining
callers once every page was confirmed on `PageShell` (grep-checked,
not assumed) — deleted rather than left as dead code. `site.py`'s
pre-M3 tokens Home no longer read (`eyebrow`, `hero-card`,
`shelf-card`, `cta-card`, `search-link`, `row-header`, `view-all`) and
the old flat `settings-*` row/card/icon tokens Stage 4 replaced were
removed the same way, along with the `.card`/`.page-title` utility
classes and most of the `--ark-*` custom-property block — all
confirmed to have zero remaining callers by grep before deletion.
`--ark-border` is the one variable kept: the Theme page's swatch
preview (`pages/settings_themes.py`) still reads it, and it also
turned out to be one of ARKlight's own *built-in* default-stylesheet
tokens (confirmed in the built `ARK/styles.css`), not something this
project invented standalone — removing it would have also changed the
border color on anything still rendered by ARKlight's default rules
(e.g. Markdown-authored pages' built-in blockquote/card borders).

## Why staged instead of all at once

Each of Stages 2-4 touches a different page's own content model (plain
prose, reactive chip-filtered grid, grouped settings list) — bundling
them risks a single large, hard-to-review diff where a mistake in one
page's re-skin blocks shipping the other two. Stage 1 (this patch) is
deliberately the "boring" half: it's pure plumbing (swap the wrapper,
keep the content), so it's low-risk to land everywhere at once, which
is why it — unlike 2 through 4 — isn't broken down further per page.
