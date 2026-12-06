# UI/UX mapping: arkster → ARKlight Docs

Source: a full line-by-line read of arkster's `feature/*` screens,
`core/design/AppTheme.kt`, and `core/navigation/*` (see that repo's
own `docs/arkster/foundational/ui-design.md`). Each row below says
what arkster screen/pattern it came from, what it became here, and —
important — what was dropped and why, since not everything about a
novel-reading app transfers to a documentation site.

## Carried over

| arkster | ARKlight Docs | Why it transfers |
|---|---|---|
| **Home screen**: top bar + search, Featured hero, Continue Reading row, Trending row, New Releases row, "Browse All" CTA card | **`/` landing page**: top bar + search, one featured/spotlight doc card, "Pick up where the docs leave off" row (Foundational entry points), a "Recently updated" row, a "Browse all docs" CTA card | A docs site has the exact same problem Home solves: don't dump the whole tree on first load, but don't make someone hunt for the obvious entry point either. "Continue Reading" → "straight into Foundational" is the same "resume the thing you're most likely here for" idea. |
| **Fiction Browse screen**: 2-col grid, Sort chip + Filter chip, active-filter chip row, status badges | **`/docs` browse page**: card grid of every doc page, category filter chips (Foundational / Implementation / Proposal / Reference) driven by `State`/`Show(Predicate.*)`, a badge per card for its category | Filtering "all novels" by reading status maps directly onto filtering "all docs" by category — same one-dimension chip-filter UX, just a different dimension. Sort is dropped (see below). |
| **Novel Detail screen**: arc tabs (cover-card strip), chapter list, "Start Reading" CTA, chapter search | **Doc category page** (e.g. `/docs/foundational`): a tab strip across the category's sub-sections, a page list under the active tab, a "Start here" CTA linking the first page, a filter-as-you-type search over that category's page list | Arc tabs are literally "a named sub-grouping of ordered items with its own count" — that's identical to a doc category's list of pages. The cover-card visual treatment is simplified to a plain label+count tab since doc pages have no cover art. |
| **Reader screen**: persistent "Reader Preferences" pill (font size / line height / light-sepia-dark), tap-to-hide top bar, Previous/Next chapter row, serif justified body text | **Doc page template**: persistent "Reading preferences" pill (comfortable/compact text density via a class toggle, light/dark theme toggle), Previous/Next page row at top and bottom, prose-width constrained body text | This is the single most direct carry-over: a long document benefits from exactly the same in-place reading controls a long chapter does. ARKlight has no scroll-position tap-to-hide equivalent in its closed vocabulary, so the top bar stays always-visible rather than faking an immersive mode with `script-extension`. |
| **Settings → Theme screen**: card-per-option picker with a swatch preview, radio-style selection | **`/settings/themes`**: a dedicated page with the swatch-preview pair + a single light/dark `Button(on_click="toggle", toggle_class=...)` | Originally collapsed into a bare nav toggle (see `docs/implementation/m3-rollout.md`'s Stage 4 note) because a two-state switch didn't justify a whole page on its own when Settings had nowhere else to route to. Now that Settings is an index with Privacy/Terms/About as real siblings (below), a dedicated Theme destination is consistent with the rest of the index rather than a special case — the control itself still has only two states and still needs zero hand-written JS, only *where it lives* changed. |
| **Settings screen** (the index itself: Theme / Privacy Policy / Terms & Conditions / About, each a row with a leading icon and trailing chevron) | **`/settings`**: a Material 3 list-item index linking to `/settings/themes`, `/settings/privacy`, `/settings/terms`, `/settings/about` | Direct carry-over once Settings stopped being a single page: arkster's own Settings screen is exactly this shape (a destination picker, not inline controls), and a docs site benefits from the same "one place to find preferences/legal/about" affordance a reading app does. |
| **Privacy Policy screen** / **Terms & Conditions screen** | **`/settings/privacy`** / **`/settings/terms`** | Previously dropped at the scaffold stage (`docs/foundational/architecture.md`'s route table, `docs/proposal/roadmap.md`'s "Open questions" — both now out of date on this point) on the reasoning that a no-accounts/no-collection static site doesn't need either. That premise still holds — there's still no server, no accounts — so rather than invent legal boilerplate, Privacy states the real, checked-against-the-code facts (no persisted state, no third-party scripts) and Terms just restates this repo's own MIT/ARKlight-GPLv3 licensing split. |
| **AppTheme.kt's warm-gold M3 palette** | **`site.style(...)` design tokens** | See `design-system.md` — same seed-color reasoning (pick a hue that doesn't collide with an existing semantic color), re-expressed as ARKlight style dicts instead of Compose `ColorScheme` roles. |

## Deliberately dropped

| arkster feature | Why it doesn't carry over |
|---|---|
| Author page (bio, stats, "About the author" card) | Docs have no author-attribution browsing model; ARKlight's own `docs/Foundational/` is maintained collectively, not per-author. Nothing to browse here. |
| Chapter Editor (reorder/rename/mark-arc-boundary) | This site has no user-editable content — docs content is authored in `content/` and rebuilt, not edited in-browser. ARKlight has no accounts/write-backend to persist an edit anyway (see `arklight-sites` skill: "no server/database/auth"). |
| "Fetch info" / Google Books metadata lookup + match dialog | No equivalent external metadata source exists for doc pages — there's nothing to "fetch." |
| Per-novel pagination size (10/20/50/100) | Doc categories here are small enough (single/low-double-digit page counts) that pagination adds a tap without solving a real problem arkster's hundred-chapter novels have. |
| Reading-status badges (Reading/Done/New) computed from personal progress | Would require per-visitor state ARKlight has no backend to persist (`Provider`/accounts are out of scope — see `what-is-this.md`). The category *badge* survived; the *progress* badge didn't. |
| Sort control (Recently Updated / Most Popular / Highest Rated / Newest) | arkster's own code candidly marks three of its four sort modes as placeholder (`.shuffled()`, "would use view count/rating in production" — see the arkster UI read-through). Nothing here has an analogous real signal either (no view counts), so rather than repeat a fake-data control, Sort was dropped and the Browse page always sorts by category then page order — simple and honest about what data actually exists. |
| Splash screen | A static site has no cold-start launch moment to brand — the first paint *is* the landing page. |

## One structural difference worth stating plainly

arkster's navigation is a real back stack (Navigation-Compose,
`NavController`) with IDs-only routes re-deriving state from a local
database on every destination. ARKlight's routes are static,
pre-built pages — there is no database, no "re-derive from DB", and
state that needs to persist across a click (the theme toggle, the
reading-density toggle) lives in a CSS class on an always-present
wrapper element, toggled by the built-in `toggle` behavior, not in a
`ViewModel`-backed `StateFlow`. The *information architecture*
(home → browse → detail → content, with a persistent prefs
affordance) transfers; the state-management mechanism underneath it
necessarily doesn't, because the two platforms have nothing in
common there. See `architecture.md` for the concrete routing table.
