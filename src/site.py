# include <stdlib.ARKlight>
# include <markdown.ARKlight>

from pages.home import home
from pages.about import about
from pages.docs_browse import docs_browse
from pages.docs_foundational import docs_foundational
from pages.settings import settings
from pages.settings_themes import settings_themes
from pages.settings_privacy import settings_privacy
from pages.settings_terms import settings_terms
from pages.settings_about import settings_about
from components.m3 import register_m3

# app_shell=True: puts hx-boost="true" on <body>, so same-origin
# navigation goes through htmx's AJAX + DOM-swap instead of a full
# document reload. The tab's JS context (and any persisted
# State(persist=True, scope="global")) is never torn down between
# pages. This stays entirely inside ARKlight's closed vocabulary --
# no client router, no new JS written by us, no component tree that
# survives navigation: see ARKlight-Alpha's
# docs/Foundational/WHAT-ARKLIGHT-IS.md, Section 4 ("app_shell=True
# makes navigation *feel* smoother; it does not make ARKlight's
# output an SPA in the technical sense") and
# docs/Implementation/APP-SHELL-ADDENDUM.md for exactly which parts
# of htmx are vendored in already vs. still staged (view-transitions
# and key-scoped reactive DOM diffing are PLANNED, not shipped at
# this installed version, 0.70.6).
site = Site(
    app_shell=True,
    bg="#FAF9F6",
    button_text="#FFFBEA",
    grid_min="14rem",
)

# ---------------------------------------------------------------------
# `--ark-border`, translated from arkster's core/design/AppTheme.kt --
# see docs/foundational/design-system.md. Stage 5 of the M3 rollout
# (docs/implementation/m3-rollout.md) trimmed this block down to the
# one variable still read anywhere (the Theme page's swatch-preview
# border below) once every Python page's own markup moved onto the
# `--md-*` tokens in components/m3.py instead -- `--ark-text`,
# `--ark-muted`, `--ark-accent`, `--ark-accent-hover`,
# `--ark-surface-card`, `--ark-brand-container`, `--ark-bg`, and
# `--ark-button-text`, plus the `.card`/`.page-title` utility classes
# that read some of them, were confirmed dead by grep and removed
# rather than left to rot.
# ---------------------------------------------------------------------
site.style_selector(":root", {"--ark-border": "#E4DFCB"}, allow_redefine=True)
site.style_selector(".theme-dark", {"--ark-border": "#3A3626"}, allow_redefine=True)

# Fix for the Markdown-authoring side (content/*.md, via
# `# include <markdown.ARKlight>`): ARKlight's generic base stylesheet
# styles a bare `<pre>` as a dark code block (`pre { background:
# #1a1a2e; color: #e5e5f0 }`, with `pre code { color: inherit }`
# carrying that light color onto the `<code>` inside it) -- meant for
# a hand-written `Pre(...)` on a Python-authored page. The Markdown
# pipeline's own `.ark-md-pre`/`.ark-md-code-block` classes
# (arklight/backend/css/markdown_defaults.py) override that rule's
# `background` to the light, theme-aware `--ark-code-bg` translucent
# tint, but never override `color` -- so every fenced code block in
# content/*.md inherits that leftover near-white `#e5e5f0`, rendering
# as all but invisible text on the now-light background (confirmed by
# sampling a built page's code-block pixels: text color came back as
# literal `#e5e5f0`, not `--ark-text`). Pinning `color` here closes
# that gap the same `allow_redefine=True` way `--ark-border` above
# does; `--ark-code-bg`'s own fallback already keeps the background
# readable against it in both themes.
site.style_selector(".ark-md-pre", {"color": "var(--ark-text)"}, allow_redefine=True)

# Settings' Theme page swatch preview (pages/settings_themes.py) --
# kept as a plain, non-M3-prefixed pair of styles since it's a literal
# color preview rather than a Material-role-driven surface.
site.style(
    "theme-swatch-pair",
    {"display": "flex", "gap": "0.5rem", "flex": "0 0 auto"},
)

_swatch_base = {
    "width": "1.6rem",
    "height": "1.6rem",
    "border-radius": "999px",
    "border": "1px solid var(--ark-border)",
}
site.style("theme-swatch-light", {**_swatch_base, "background": "#FAF9F6"})
site.style("theme-swatch-dark", {**_swatch_base, "background": "#100F0A"})


# Material 3 styles for every Python-authored page (scoped to .md-app
# -- see components/m3.py). Stage 5 of the M3 rollout
# (docs/implementation/m3-rollout.md) removed this file's own
# pre-M3 tokens (`eyebrow`, `hero-card`, `shelf-card`, `cta-card`,
# `search-link`, `row-header`, `view-all`, and the old flat
# `settings-*` row/card/icon tokens) once grepping the page modules
# confirmed none of them had a caller left.
register_m3(site)


# The real @site.page(...) decorators live here, not in pages/*.py --
# static discovery (arklight.parser.discover) only looks at the entry
# file's own source. The three content/docs/foundational/*.md pages
# are NOT registered here on purpose: they come from
# content/docs/foundational/*.md instead, discovered at build time
# (arklight.content.discovery.discover_content) and routed per each
# file's own front-matter `route:`, enabled by the
# `# include <markdown.ARKlight>` above.


@site.page("/")
def home_page():
    return home()


@site.page("/about")
def about_page():
    return about()


@site.page("/docs")
def docs_page():
    return docs_browse()


@site.page("/docs/foundational")
def docs_foundational_page():
    return docs_foundational()


@site.page("/settings")
def settings_page():
    return settings()


@site.page("/settings/themes")
def settings_themes_page():
    return settings_themes()


@site.page("/settings/privacy")
def settings_privacy_page():
    return settings_privacy()


@site.page("/settings/terms")
def settings_terms_page():
    return settings_terms()


@site.page("/settings/about")
def settings_about_page():
    return settings_about()
