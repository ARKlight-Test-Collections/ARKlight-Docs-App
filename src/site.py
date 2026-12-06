# include <stdlib.ARKlight>
# include <markdown.ARKlight>

from pages.home import home
from pages.about import about
from pages.docs_browse import docs_browse
from pages.docs_foundational import docs_foundational
from pages.settings import settings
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
# Design tokens, translated from arkster's core/design/AppTheme.kt --
# see docs/foundational/design-system.md for the full token table and
# where each hex value comes from. ARKlight's own default stylesheet
# already exposes every one of these names as an inherited CSS custom
# property (arklight/backend/css, confirmed by reading the built
# ARK/styles.css this project's own build produces), so overriding them
# once here reaches every built-in utility class (.card, .nav, .cta,
# .chip, buttons, links, ...) without having to re-style each one by
# hand -- and the same handful of overrides repeated inside a
# `.theme-dark` scope is the whole dark-mode story, since every
# built-in rule already reads from these variables rather than a
# literal color.
# ---------------------------------------------------------------------
site.style_selector(
    ":root",
    {
        "--ark-text": "#201C12",
        "--ark-muted": "#6B6350",
        "--ark-accent": "#71601B",
        "--ark-accent-hover": "#5C4E16",
        "--ark-border": "#E4DFCB",
        "--ark-surface-card": "#FFFFFF",
        "--ark-brand-container": "#F7E9A9",
    },
    allow_redefine=True,
)

site.style_selector(
    ".theme-dark",
    {
        "--ark-bg": "#100F0A",
        "--ark-text": "#ECE8DA",
        "--ark-muted": "#9A927A",
        "--ark-accent": "#D6CC9C",
        "--ark-accent-hover": "#C5BB85",
        "--ark-border": "#3A3626",
        "--ark-surface-card": "#1B1A14",
        "--ark-brand-container": "#605526",
        "--ark-button-text": "#241F10",
    },
    allow_redefine=True,
)

# ARKlight's own .card is border-only (no fill) -- arkster's `surface`
# role needs a real background, since cards sit on top of the page's
# own `background` tone rather than blending into it.
site.style(
    "card",
    {
        "border": "1px solid var(--ark-border)",
        "border-radius": "12px",
        "padding": "1.25rem 1.5rem",
        "margin": "1em 0",
        "background": "var(--ark-surface-card)",
    },
    allow_redefine=True,
)

# A small heading used in place of a full display-size <h1> on every
# page -- arkster's screens never show a giant marketing headline,
# just a TopAppBar title. This is that title's static-site equivalent.
site.style("page-title", {"font-size": "1.25rem", "margin": "0 0 1rem"})

# Home page: hero / "Continue"-row / "Recently updated"-row / CTA --
# see pages/home.py and docs/foundational/ui-ux-mapping.md.
site.style(
    "eyebrow",
    {
        "display": "block",
        "font-size": "0.75rem",
        "font-weight": "700",
        "letter-spacing": "0.08em",
        "text-transform": "uppercase",
        "color": "var(--ark-accent)",
        "margin-bottom": "0.4rem",
    },
)

site.style(
    "hero-card",
    {
        "background": "linear-gradient(160deg, var(--ark-brand-container), var(--ark-surface-card) 70%)",
        "border-radius": "16px",
        "padding": "2rem",
        "margin": "1em 0",
    },
)

site.style("shelf-card", {"width": "15rem", "flex": "0 0 auto"})

site.style(
    "row-header",
    {
        "display": "flex",
        "align-items": "baseline",
        "justify-content": "space-between",
        "gap": "1rem",
    },
)

site.style("view-all", {"font-size": "0.85rem", "font-weight": "600"})

site.style(
    "cta-card",
    {
        "background": "var(--ark-brand-container)",
        "border": "none",
        "border-radius": "16px",
        "padding": "2rem",
        "text-align": "center",
        "margin": "1em 0",
    },
)

site.style(
    "search-link",
    {
        "display": "block",
        "border": "1px solid var(--ark-border)",
        "border-radius": "999px",
        "padding": "0.7em 1.2em",
        "color": "var(--ark-muted)",
        "background": "var(--ark-surface-card)",
        "font-weight": "500",
        "margin": "0 0 1.5rem",
    },
)

site.style_selector(
    ".search-link:hover",
    {
        "color": "var(--ark-text)",
        "border-color": "var(--ark-accent)",
        "text-decoration": "none",
    },
)

# Settings page -- see pages/settings.py and arkster's
# feature/settings/SettingsScreen.kt + ThemeSettingsScreen.kt.
site.style(
    "settings-section-label",
    {
        "display": "block",
        "font-size": "0.78rem",
        "font-weight": "700",
        "letter-spacing": "0.08em",
        "text-transform": "uppercase",
        "color": "var(--ark-accent)",
        "margin": "1.5rem 0 0.6rem",
    },
)

site.style(
    "settings-card",
    {
        "border": "1px solid var(--ark-border)",
        "border-radius": "12px",
        "background": "var(--ark-surface-card)",
        "padding": "0.25rem 1rem",
    },
)

_settings_row_base = {
    "display": "flex",
    "align-items": "center",
    "gap": "0.9rem",
    "padding": "0.9rem 0",
}

site.style("settings-row", {**_settings_row_base, "border-bottom": "1px solid var(--ark-border)"})
site.style("settings-row-last", _settings_row_base)

site.style(
    "settings-icon",
    {
        "display": "flex",
        "align-items": "center",
        "justify-content": "center",
        "width": "2.4rem",
        "height": "2.4rem",
        "border-radius": "999px",
        "background": "var(--ark-brand-container)",
        "flex": "0 0 auto",
        "font-weight": "700",
    },
)

site.style("settings-row-text", {"flex": "1 1 auto", "min-width": "0"})
site.style("settings-row-title", {"font-weight": "600", "font-size": "1rem"})

site.style(
    "theme-swatch-pair",
    {"display": "flex", "gap": "0.5rem", "margin": "0 0.75rem", "flex": "0 0 auto"},
)

_swatch_base = {
    "width": "1.6rem",
    "height": "1.6rem",
    "border-radius": "999px",
    "border": "1px solid var(--ark-border)",
}
site.style("theme-swatch-light", {**_swatch_base, "background": "#FAF9F6"})
site.style("theme-swatch-dark", {**_swatch_base, "background": "#100F0A"})

site.style("settings-footnote", {"display": "block", "margin-top": "1.5rem", "font-size": "0.85rem"})


# Material 3 styles for the Home screen (scoped to .md-app -- see
# components/m3.py); other pages are unaffected.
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
