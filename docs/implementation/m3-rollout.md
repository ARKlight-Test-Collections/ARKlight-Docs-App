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

## Stage 4 — `/settings`

Re-skin the settings rows as Material 3 list items (`md-icon-btn`-style
leading icons instead of the current letter-in-a-circle placeholders,
real elevation on `.settings-card`), and resolve the double
theme-toggle noted in Stage 1 by deciding which one is authoritative
(most likely: keep the row-level control, since it carries the
"Light or dark" label context the bare AppBar icon doesn't, and drop
the AppBar's).

## Stage 5 — Cleanup

Once every page is on `PageShell`, `components/nav.py` and
`components/footer.py` have no remaining callers — delete them rather
than leave dead code. Likewise `site.py`'s pre-M3 tokens that Home no
longer reads (`eyebrow`, `hero-card`, `shelf-card`, `cta-card`,
`search-link`, `row-header`, `view-all`) can be removed once Stage 2/3
confirm no other page still depends on them.

## Why staged instead of all at once

Each of Stages 2-4 touches a different page's own content model (plain
prose, reactive chip-filtered grid, grouped settings list) — bundling
them risks a single large, hard-to-review diff where a mistake in one
page's re-skin blocks shipping the other two. Stage 1 (this patch) is
deliberately the "boring" half: it's pure plumbing (swap the wrapper,
keep the content), so it's low-risk to land everywhere at once, which
is why it — unlike 2 through 4 — isn't broken down further per page.
