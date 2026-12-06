# Architecture

How arkster's navigation graph (`core/navigation/Routes.kt` +
`AppNavHost.kt`) maps onto ARKlight's static route model
(`@site.page(...)` in `site.py`).

## Route table

| arkster route | ARKlight Docs route | Notes |
|---|---|---|
| `HomeRoute` (`home`) | `/` | Start destination on both. |
| `FictionBrowseRoute` (`browse`) | `/docs` | All-pages browse grid with category filter chips. |
| `NovelDetailRoute` (`novelDetail/{novelId}`) | `/docs/{category}` (e.g. `/docs/foundational`) | ID-parameterized in arkster (re-derives from a local DB); here it's a distinct statically-built page per category, since ARKlight builds every route at compile time — there's no runtime param resolution to replicate. |
| `ReaderRoute` (`reader/{novelId}/{chapterId}`) | `/docs/{category}/{page-slug}` (e.g. `/docs/foundational/getting-started`) | Same reasoning: one real static page per doc page, not a templated runtime route. |
| `ChapterLoadErrorRoute` | *(dropped)* | Exists in arkster because a chapter's backing file can fail to read at request time (moved/deleted SAF folder). A static site's content is resolved at build time — a missing page is a build failure (`arklight build` halts on an unresolved link), not a runtime state to render a fallback screen for. |
| `ChapterEditorRoute` | *(dropped)* | No editable content — see `ui-ux-mapping.md`. |
| `AuthorRoute` | *(dropped)* | No author-browsing model — see `ui-ux-mapping.md`. |
| `SettingsRoute` | `/settings` | Originally dropped, collapsed into a bare nav toggle — restored as a real Material 3 index page once Settings had more than one destination to route to (Theme, Privacy, Terms, About). See `docs/implementation/m3-rollout.md`'s Stage 4 note and `ui-ux-mapping.md`'s updated Settings rows. |
| `ThemeSettingsRoute` | `/settings/themes` | Same restoration as `SettingsRoute` above — the swatch-preview + toggle control itself is unchanged from the earlier nav-toggle version, only its own page is new. |
| `AboutRoute` | `/about` (and `/settings/about`, same copy) | Kept — same "what is this, who made it, where's the source" role, now reachable from two places (NavRail and Settings), matching arkster's own habit of exposing "about" info from more than one entry point. |
| `PrivacyPolicyRoute` / `TermsAndConditionsRoute` | `/settings/privacy` / `/settings/terms` | Previously dropped for the scaffold stage ("a no-accounts/no-collection static site arguably doesn't need either" — still true) but restored once Settings became a real index: rather than legal boilerplate, these state the real, checked-against-the-code facts about what this static site does and doesn't do. See `docs/proposal/roadmap.md`, now updated to match. |

## State model

arkster: `ViewModel` + `StateFlow`, re-derived from Room on every
destination, `SavedStateHandle`-scoped per `NavBackStackEntry`.

ARKlight Docs has none of that available (no server, no per-request
anything — see the `arklight-sites` skill's "no server/database/auth"
line) and doesn't need it: every piece of UI state this project uses
is per-visitor, client-only, and small enough for ARKlight's built-in
reactive primitives directly in the page tree:

- **Theme (light/dark)**: not `State`-tracked at all — a plain
  `Button(on_click="toggle", toggle_class="theme-dark",
  behavior_target="#app-root")` in the shared nav. No value to read
  back, so no `State(...)` declaration needed for it.
- **Reading density (comfortable/compact)**: same `toggle` pattern,
  scoped to the doc-page template's content wrapper rather than
  `#app-root`, so it doesn't fight the theme toggle for the same
  target element.
- **Category filter chips on `/docs`**: real `State("category",
  "all")` + `Show(Predicate.equals("category", "..."))` per card,
  updated by `Action.set("category", "...")` on each chip —
  this is the one place actual ARKlight reactive state (not just a
  class toggle) is used, because "which cards are visible" is a real
  value multiple cards need to read, not a single element's own class.

## Why ARKlight-Alpha, not `main`

Two category/doc pages are authored as plain Markdown under
`content/` via `# include <markdown.ARKlight>`, which is alpha-only
(confirmed against a real `main` 0.70.2 build: unrecognized directive
— see the `arklight-examples` skill's alpha-vs-main note). Every other
page (`/`, `/docs`, `/about`) is hand-written Python and would build
fine on `main`; the Markdown-authoring convenience is the sole alpha
dependency, and `docs/implementation/site-structure.md` covers the
real tradeoffs of relying on it at this stage (it's confirmed
genuinely rough: no shared layout, no automatic back-link into
hand-written nav — see that file).
