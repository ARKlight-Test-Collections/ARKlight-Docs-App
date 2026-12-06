# Design system

Translated from arkster's `core/design/AppTheme.kt` — a Material 3
scheme calibrated (HCT/SchemeTonalSpot) from a warm-gold seed
(`#71601B`), chosen specifically to avoid colliding with: green (reads
as a second "nature" identity), Material's stock purple (the default
this reseed exists to get away from), the sepia warm-paper mode, the
blue tertiary, and the brick-red error color.

ARKlight has no `ColorScheme` role system (`primaryContainer`,
`onSurfaceVariant`, etc.) — `site.style(...)` just registers flat CSS
class dicts. So instead of porting 20+ named roles, this project picks
the small subset that actually gets used across the mapped screens and
names them plainly:

| Token (style dict key) | Hex | arkster origin |
|---|---|---|
| `--ark-bg` (via `Site(bg=...)`) | `#FAF9F6` light / `#100F0A` dark | `AppTheme.kt`'s `background`/`onBackground` pair, both themes |
| `brand` (primary accent, links, active tab) | `#71601B` light / `#D6CC9C` dark | `AppTheme.kt`'s `primary` (same literal hex) |
| `brand-container` (chip/badge fill) | `#F7E9A9` light / `#605526` dark | `AppTheme.kt`'s `primaryContainer` |
| `surface-card` | `#FFFFFF` light / `#1B1A14` dark | `AppTheme.kt`'s `surface`, lightened/darkened one step for contrast against `--ark-bg` since ARKlight has no elevation-overlay system |
| `category-foundational` / `-implementation` / `-proposal` badge tints | tertiary blue `#406280`, a muted green, a warm orange | Only the "status badge" *pattern* is kept from arkster's Reading/Done/New badges (orange `#FF9800` for in-progress) — the actual hues are reassigned per doc category since there's no reading-progress concept here (see `ui-ux-mapping.md`) |
| reading-mode "sepia" background | `#F5ECD9` / text `#3E2C1C` | `ReaderScreen.kt`'s hardcoded sepia pair, carried verbatim — this is the one place arkster's Reader hardcodes a color outside its M3 scheme, and this project does the same for the same reason (a dedicated warm paper tone, not meant to react to light/dark) |

## Typography

arkster: serif justified body text in the reader specifically,
sans-serif (Material default) everywhere else; headline-small for
section titles, title-large for novel titles in cards, label-small for
metadata.

Here: a serif stack for doc *body* copy (`Georgia, 'Times New Roman',
serif`, matching the serif-for-long-form-reading reasoning, not
justified — justified text is harder to render evenly in a browser's
variable-width layout than in Compose's text engine, so this project
left-aligns instead), a monospace accent for metadata/labels/code
(category badges, breadcrumbs, timestamps), and the rest in whatever
sans-serif `Site(font_family=...)` sets as the base.

## Spacing / shape

arkster: 8–12dp rounded corners, 48dp minimum touch targets, subtle
elevation on cards. Here: `0.5rem`–`0.75rem` border-radius on cards and
chips, generous (`0.75rem`+) padding on anything clickable, and a
1px border instead of elevation/shadow — matching the flat,
border-driven card look the `Field-Notes` reference ARKlight project
uses (see the `arklight-examples` skill), since box-shadow elevation
reads as slightly dated against ARKlight's other reference sites.

## Known gap, stated plainly

arkster's own `ui-design.md` flags that its reader palette and theme
picker aren't consistently sourced from one `MaterialTheme` — and its
full code read-through (see that project's own session notes) found
the gap is worse than documented: a *third*, actually-wired copy of
the theme functions lives in `MainActivity.kt`, never imported from
the theme file the docs point at. This project's `site.py` is small
enough so far that an equivalent drift hasn't had room to happen (one
`STYLES` dict, one place), but it's worth stating as a thing to watch
for as this grows past the scaffold stage — see
`docs/implementation/site-structure.md`.
