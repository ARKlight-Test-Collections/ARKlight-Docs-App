# include <stdlib.ARKlight>
"""Material 3 building blocks, carried over from arkster's Home screen
(feature/home/HomeScreen.kt) and its color scheme (core/design/AppTheme.kt).

Everything is scoped under one wrapper class, `.md-app`, so these styles
cannot reach pages that don't opt in. As of the Stage 1 rollout (see
docs/implementation/m3-rollout.md) every Python-authored page opts in
via `PageShell(...)`, not just Home -- the *shell* (AppBar + NavRail)
is shared, even where a page's inner content hasn't been re-skinned to
match yet. Tokens are Material 3 *roles* (primary, on-primary-container,
surface-variant, ...) with arkster's exact hex values; dark mode reuses
the site's existing `.theme-dark` body toggle, so the theme button in
the top bar behaves exactly like the one on the other pages.

Window-size classes follow Material 3: compact (< 600px) is arkster's
phone layout as-is; from 600px a navigation rail appears; from 840px
(expanded) the content widens and cards grow.
"""

# --- arkster AppTheme.kt: lightColorSchemeApp() / darkColorSchemeApp() ---
LIGHT = {
    "--md-primary": "#71601B",
    "--md-on-primary": "#FFFCEA",
    "--md-primary-container": "#F7E9A9",
    "--md-on-primary-container": "#634D00",
    "--md-secondary-container": "#EBE6CD",
    "--md-on-secondary-container": "#59543D",
    "--md-surface": "#FAF9F6",
    "--md-on-surface": "#36342A",
    "--md-surface-variant": "#E6E4DA",
    "--md-on-surface-variant": "#626057",
    "--md-outline-variant": "#B5B2A9",
}

DARK = {
    "--md-primary": "#D6CC9C",
    "--md-on-primary": "#4D400D",
    "--md-primary-container": "#605526",
    "--md-on-primary-container": "#F3E8B8",
    "--md-secondary-container": "#433F27",
    "--md-on-secondary-container": "#C8C3AA",
    "--md-surface": "#100F0A",
    "--md-on-surface": "#E9E7DD",
    "--md-surface-variant": "#29281E",
    "--md-on-surface-variant": "#AEABA2",
    "--md-outline-variant": "#4B4940",
}

# Material elevation levels 1 and 2
EL1 = "0 1px 2px rgba(0,0,0,0.30), 0 1px 3px 1px rgba(0,0,0,0.15)"
EL2 = "0 1px 2px rgba(0,0,0,0.30), 0 2px 6px 2px rgba(0,0,0,0.15)"

ICONS = [
    "search", "settings", "contrast", "home", "docs", "info", "bolt",
    "terminal", "shield", "description", "chevron-right",
]

_FLEX_CENTER = {"display": "flex", "align-items": "center", "justify-content": "center"}


def _mix(color, pct, over="transparent"):
    return f"color-mix(in srgb, {color} {pct}%, {over})"


def register_m3(site):
    """Register every Material style once, from site.py."""

    # ---- app frame --------------------------------------------------
    site.style(
        "md-app",
        {
            **LIGHT,
            "display": "flex",
            "min-height": "100vh",
            "background": "var(--md-surface)",
            "color": "var(--md-on-surface)",
            "font-family": "Roboto, system-ui, -apple-system, Segoe UI, Arial, sans-serif",
            "font-size": "14px",
            "line-height": "20px",
        },
    )
    site.style_selector(".theme-dark .md-app", DARK)
    # ARKlight's default <body> has its own margin/padding/max-width. A
    # Material app is edge-to-edge, so drop them -- but only on a page
    # that actually contains .md-app, so every other page is untouched.
    site.style_selector(
        "body:has(.md-app)",
        {"margin": "0", "padding": "0", "max-width": "none"},
    )
    site.style("md-main", {"flex": "1 1 auto", "min-width": "0", "display": "flex", "flex-direction": "column"})
    # one centered column holds the top bar AND the content, so the title
    # and the cards share a left edge at every window size
    site.style("md-column", {"width": "100%", "max-width": "1040px", "margin": "0 auto"})
    site.style(
        "md-content",
        {
            "width": "100%",
            "box-sizing": "border-box",
            "padding": "0 16px 32px",
            "display": "flex",
            "flex-direction": "column",
            "gap": "20px",
        },
    )

    # ---- icons: every icon is a tinted CSS mask of a local SVG ----------
    site.style_selector(
        ".md-ic::before",
        {
            "content": '""',
            "display": "block",
            "flex": "0 0 auto",
            "width": "24px",
            "height": "24px",
            "background-color": "currentColor",
            "mask-size": "contain",
            "mask-repeat": "no-repeat",
            "mask-position": "center",
        },
    )
    for name in ICONS:
        site.style_selector(
            f".md-ic-{name}::before",
            {"mask-image": f"url(assets/icons/{name}.svg)"},
        )

    # ---- top app bar --------------------------------------------------
    site.style(
        "md-topbar",
        {
            "display": "flex",
            "align-items": "center",
            "gap": "4px",
            "height": "64px",
            "box-sizing": "border-box",
            "padding": "0 4px 0 16px",
            "position": "sticky",
            "top": "0",
            "z-index": "5",
            "background": "var(--md-surface)",
        },
    )
    site.style(
        "md-title",
        {
            "flex": "1 1 auto",
            "margin": "0",
            "font-size": "22px",
            "line-height": "28px",
            "font-weight": "400",
            "color": "var(--md-on-surface)",
            "white-space": "nowrap",
            "overflow": "hidden",
            "text-overflow": "ellipsis",
        },
    )
    site.style(
        "md-icon-btn",
        {
            **_FLEX_CENTER,
            "position": "relative",
            "width": "48px",
            "height": "48px",
            "padding": "0",
            "margin": "0",
            "border": "none",
            "border-radius": "50%",
            "background": "transparent",
            "color": "var(--md-on-surface-variant)",
            "font-size": "0",
            "line-height": "0",
            "cursor": "pointer",
            "text-decoration": "none",
            "box-shadow": "none",
        },
    )
    site.style_selector(
        ".md-icon-btn:hover",
        {"background": _mix("var(--md-on-surface)", 8), "color": "var(--md-on-surface)", "text-decoration": "none"},
    )

    # ---- plain body text (Stage 2: /about) -----------------------------
    # Material 3 body-large / body-medium, for pages that are mostly
    # prose rather than cards/chips/rows -- see docs/implementation/
    # m3-rollout.md Stage 2.
    site.style(
        "md-body",
        {
            "margin": "0",
            "font-size": "16px",
            "line-height": "24px",
            "font-weight": "400",
            "color": "var(--md-on-surface)",
        },
    )
    site.style(
        "md-body-muted",
        {
            "margin": "0",
            "font-size": "14px",
            "line-height": "20px",
            "font-weight": "400",
            "color": "var(--md-on-surface-variant)",
        },
    )

    # ---- search bar (pill) ---------------------------------------------
    site.style(
        "md-search",
        {
            "display": "flex",
            "align-items": "center",
            "gap": "12px",
            "height": "56px",
            "box-sizing": "border-box",
            "padding": "0 16px",
            "border-radius": "28px",
            "background": "var(--md-surface-variant)",
            "color": "var(--md-on-surface-variant)",
            "font-size": "16px",
            "line-height": "24px",
            "text-decoration": "none",
        },
    )
    site.style_selector(".md-search:hover", {"box-shadow": EL1, "text-decoration": "none", "color": "var(--md-on-surface)"})

    # ---- featured hero ---------------------------------------------------
    site.style(
        "md-hero",
        {
            "position": "relative",
            "box-sizing": "border-box",
            "min-height": "200px",
            "padding": "16px",
            "border-radius": "12px",
            "overflow": "hidden",
            "display": "flex",
            "flex-direction": "column",
            "justify-content": "space-between",
            "gap": "24px",
            # arkster: primary @ 20% -> 50% vertical gradient over surfaceVariant
            "background": (
                f"linear-gradient(180deg, {_mix('var(--md-primary)', 20)}, "
                f"{_mix('var(--md-primary)', 50)}), var(--md-surface-variant)"
            ),
        },
    )
    site.style_selector(".md-hero:hover", {"box-shadow": EL2})
    site.style(
        "md-label",
        {
            "display": "block",
            "margin": "0",
            "font-size": "11px",
            "line-height": "16px",
            "font-weight": "500",
            "letter-spacing": "0.5px",
            "color": "var(--md-primary)",
        },
    )
    site.style(
        "md-hero-title",
        {
            "display": "block",
            "margin": "0",
            "font-size": "24px",
            "line-height": "32px",
            "font-weight": "700",
            "color": "var(--md-on-surface)",
            "text-decoration": "none",
        },
    )
    site.style(
        "md-hero-body",
        {
            "margin": "4px 0 0",
            "font-size": "14px",
            "line-height": "20px",
            "color": "var(--md-on-surface-variant)",
            "max-width": "56ch",
        },
    )

    # whole-card click target on one real link (a Link can only hold text)
    site.style_selector(
        ".md-stretch::after",
        {"content": '""', "position": "absolute", "top": "0", "right": "0", "bottom": "0", "left": "0"},
    )
    site.style_selector(
        ".md-stretch:focus-visible::after",
        {"outline": "2px solid var(--md-primary)", "outline-offset": "-2px", "border-radius": "inherit"},
    )

    # ---- section header + horizontal shelf ---------------------------------
    site.style(
        "md-row-header",
        {"display": "flex", "align-items": "center", "justify-content": "space-between", "gap": "16px", "margin": "0 0 8px"},
    )
    site.style(
        "md-section-title",
        {"margin": "0", "font-size": "24px", "line-height": "32px", "font-weight": "700", "color": "var(--md-on-surface)"},
    )
    site.style(
        "md-view-all",
        {
            "flex": "0 0 auto",
            "white-space": "nowrap",
            "font-size": "12px",
            "line-height": "16px",
            "font-weight": "500",
            "color": "var(--md-primary)",
            "text-decoration": "none",
        },
    )
    site.style_selector(".md-view-all:hover", {"text-decoration": "underline"})
    site.style(
        "md-shelf",
        {
            "display": "flex",
            "gap": "12px",
            "overflow-x": "auto",
            "padding": "2px 2px 16px",
            "margin": "0 -2px",
            "scroll-snap-type": "x proximity",
            "scrollbar-width": "none",
        },
    )

    # ---- "continue" card (NovelContinueCard) --------------------------------
    site.style(
        "md-card",
        {
            "position": "relative",
            "flex": "0 0 auto",
            "width": "160px",
            "box-sizing": "border-box",
            "padding": "12px",
            "border-radius": "8px",
            "display": "flex",
            "flex-direction": "column",
            "justify-content": "space-between",
            "gap": "12px",
            "scroll-snap-align": "start",
            # elevated card: surface + 5% primary tint (M3 surfaceTint) + level-1 shadow
            "background": _mix("var(--md-primary)", 5, "var(--md-surface)"),
            "box-shadow": EL1,
        },
    )
    site.style_selector(".md-card:hover", {"box-shadow": EL2})
    site.style("md-card-top", {"display": "flex", "gap": "8px", "align-items": "flex-start"})
    site.style(
        "md-thumb",
        {
            **_FLEX_CENTER,
            "flex": "0 0 auto",
            "width": "40px",
            "height": "56px",
            "border-radius": "4px",
            "background": _mix("var(--md-primary)", 10),
            "color": "var(--md-primary)",
        },
    )
    site.style("md-card-text", {"min-width": "0"})
    site.style(
        "md-card-title",
        {
            "display": "block",
            "font-size": "11px",
            "line-height": "16px",
            "font-weight": "700",
            "letter-spacing": "0.5px",
            "color": "var(--md-on-surface)",
            "text-decoration": "none",
        },
    )
    site.style(
        "md-card-sub",
        {"margin": "0", "font-size": "10px", "line-height": "16px", "letter-spacing": "0.5px", "color": "var(--md-on-surface-variant)"},
    )
    site.style(
        "md-btn",
        {
            **_FLEX_CENTER,
            "position": "relative",
            "z-index": "1",
            "height": "40px",
            "box-sizing": "border-box",
            "padding": "0 24px",
            "border-radius": "20px",
            "background": "var(--md-primary)",
            "color": "var(--md-on-primary)",
            "font-size": "12px",
            "font-weight": "500",
            "letter-spacing": "0.1px",
            "text-decoration": "none",
        },
    )
    site.style_selector(
        ".md-btn:hover",
        {"box-shadow": EL1, "text-decoration": "none", "color": "var(--md-on-primary)", "filter": "brightness(1.1)"},
    )

    # ---- browse-all card -------------------------------------------------------
    site.style(
        "md-browse",
        {
            **_FLEX_CENTER,
            "height": "80px",
            "box-sizing": "border-box",
            "padding": "16px",
            "border-radius": "12px",
            "background": "var(--md-primary-container)",
            "color": "var(--md-on-primary-container)",
            "font-size": "22px",
            "line-height": "28px",
            "font-weight": "700",
            "text-decoration": "none",
            "box-shadow": EL1,
        },
    )
    site.style_selector(
        ".md-browse:hover",
        {"box-shadow": EL2, "text-decoration": "none", "color": "var(--md-on-primary-container)"},
    )

    # ---- filter chips (Stage 3: /docs browse/category pages) -----------------
    site.style("md-chip-row", {"display": "flex", "flex-wrap": "wrap", "gap": "8px"})
    site.style(
        "md-chip",
        {
            **_FLEX_CENTER,
            "height": "32px",
            "box-sizing": "border-box",
            "padding": "0 16px",
            "border-radius": "8px",
            "border": f"1px solid var(--md-outline-variant)",
            "background": "transparent",
            "color": "var(--md-on-surface-variant)",
            "font-size": "14px",
            "font-weight": "500",
            "cursor": "pointer",
        },
    )
    site.style_selector(".md-chip:hover", {"background": _mix("var(--md-on-surface)", 8)})

    # ---- doc cards (Stage 3: /docs browse + /docs/foundational grids) --------
    # Distinct from `md-card`/`md-card-title` above (Home's narrow,
    # icon-thumbnail "continue" cards) -- these are full-width, text-only
    # list cards for a longer grid, so they get their own, slightly
    # larger type scale rather than reusing Home's 11px card title.
    site.style(
        "md-doc-grid",
        {"display": "grid", "grid-template-columns": "repeat(auto-fill, minmax(240px, 1fr))", "gap": "16px"},
    )
    site.style(
        "md-doc-card",
        {
            "position": "relative",
            "box-sizing": "border-box",
            "padding": "16px",
            "border-radius": "12px",
            "display": "flex",
            "flex-direction": "column",
            "gap": "8px",
            "background": _mix("var(--md-primary)", 5, "var(--md-surface)"),
            "box-shadow": EL1,
        },
    )
    site.style_selector(".md-doc-card:hover", {"box-shadow": EL2})
    site.style(
        "md-doc-card-title",
        {"margin": "0", "font-size": "16px", "line-height": "22px", "font-weight": "500", "color": "var(--md-on-surface)", "text-decoration": "none"},
    )
    site.style(
        "md-badge",
        {
            "align-self": "flex-start",
            "font-size": "11px",
            "font-weight": "700",
            "letter-spacing": "0.5px",
            "text-transform": "uppercase",
            "padding": "2px 8px",
            "border-radius": "999px",
            "background": "var(--md-secondary-container)",
            "color": "var(--md-on-secondary-container)",
        },
    )

    # ---- Settings index + sub-pages (Stage 4) -------------------------------
    # Replaces the old plain `.settings-*` markup (letter-in-a-circle
    # placeholder icons, no trailing affordance) with real Material 3
    # list items -- see `SettingsRow` below and
    # docs/implementation/m3-rollout.md's Stage 4 entry.
    site.style(
        "md-settings-section-label",
        {
            "display": "block",
            "margin": "4px 0 0",
            "font-size": "11px",
            "line-height": "16px",
            "font-weight": "700",
            "letter-spacing": "0.5px",
            "text-transform": "uppercase",
            "color": "var(--md-primary)",
        },
    )
    site.style(
        "md-settings-card",
        {
            "box-sizing": "border-box",
            "padding": "0 16px",
            "border-radius": "12px",
            "background": "var(--md-surface-variant)",
            "box-shadow": EL1,
        },
    )
    site.style(
        "md-settings-row",
        {
            "position": "relative",
            "display": "flex",
            "align-items": "center",
            "gap": "16px",
            "padding": "14px 0",
        },
    )
    # a divider between consecutive rows sharing one card, without a
    # last-row flag to thread through every call site
    site.style_selector(
        ".md-settings-row + .md-settings-row",
        {"border-top": "1px solid var(--md-outline-variant)"},
    )
    site.style(
        "md-settings-icon",
        {
            **_FLEX_CENTER,
            "flex": "0 0 auto",
            "width": "24px",
            "height": "24px",
            "color": "var(--md-on-surface-variant)",
        },
    )
    site.style("md-settings-text", {"flex": "1 1 auto", "min-width": "0"})
    site.style(
        "md-settings-title",
        {
            "display": "block",
            "margin": "0",
            "font-size": "16px",
            "line-height": "22px",
            "font-weight": "500",
            "color": "var(--md-on-surface)",
            "text-decoration": "none",
        },
    )
    site.style(
        "md-settings-chevron",
        {"flex": "0 0 auto", "width": "20px", "height": "20px", "color": "var(--md-on-surface-variant)"},
    )
    # the Theme page's own control row -- same shape as a settings row,
    # but no href/chevron since it's a live control, not a destination
    site.style(
        "md-settings-control-row",
        {
            "display": "flex",
            "align-items": "center",
            "gap": "16px",
            "padding": "16px",
        },
    )
    site.style("md-settings-footnote", {"display": "block", "margin-top": "4px"})

    # ---- navigation rail (medium + expanded only) ---------------------------------
    site.style(
        "md-rail",
        {
            "display": "none",
            "flex-direction": "column",
            "align-items": "center",
            "gap": "12px",
            "flex": "0 0 auto",
            "width": "80px",
            "box-sizing": "border-box",
            "padding-top": "64px",
            "position": "sticky",
            "top": "0",
            "align-self": "flex-start",
            "height": "100vh",
        },
    )
    site.style(
        "md-rail-item",
        {"position": "relative", "display": "flex", "flex-direction": "column", "align-items": "center", "gap": "4px", "width": "80px", "padding": "6px 0"},
    )
    site.style(
        "md-pill",
        {**_FLEX_CENTER, "width": "56px", "height": "32px", "border-radius": "16px", "color": "var(--md-on-surface-variant)"},
    )
    site.style(
        "md-rail-label",
        {"font-size": "12px", "line-height": "16px", "font-weight": "500", "color": "var(--md-on-surface-variant)", "text-decoration": "none"},
    )
    site.style_selector(".md-rail-item:hover .md-pill", {"background": _mix("var(--md-on-surface)", 8)})
    site.style_selector(".md-rail-label:hover", {"text-decoration": "none"})
    site.style_selector(
        ".md-rail-item.active .md-pill",
        {"background": "var(--md-secondary-container)", "color": "var(--md-on-secondary-container)"},
    )
    site.style_selector(".md-rail-item.active .md-rail-label", {"color": "var(--md-on-surface)", "font-weight": "700"})

    # ---- Material window-size classes ------------------------------------------------
    # medium (>= 600px): navigation rail appears, a little more air
    site.media_query("(min-width: 600px)", "md-rail", {"display": "flex"})
    site.media_query("(min-width: 600px)", "md-content", {"padding": "0 24px 40px"})
    site.media_query("(min-width: 600px)", "md-topbar", {"padding": "0 12px 0 24px"})
    # expanded (>= 840px): taller hero, wider cards
    site.media_query("(min-width: 840px)", "md-hero", {"min-height": "240px", "padding": "24px"})
    site.media_query("(min-width: 840px)", "md-card", {"width": "200px"})


# --------------------------------------------------------------------------
# Components
# --------------------------------------------------------------------------


def IconButton(label, icon, href=None, toggle_theme=False):
    """48dp touch target. `label` is real text (screen readers read it) but
    is drawn at font-size 0 so only the icon shows."""
    classes = f"md-icon-btn md-ic md-ic-{icon}"
    if toggle_theme:
        return Button(
            label,
            on_click="toggle",
            behavior_target="body",
            toggle_class="theme-dark",
            class_name=classes,
        )
    return Link(label, href=href, class_name=classes)


def AppBar(title):
    """arkster's TopAppBar: title + a Settings action icon.

    Stage 4 of the M3 rollout (docs/implementation/m3-rollout.md)
    resolves the double theme-toggle Stage 1 flagged (this bar's own
    icon button *and* the Settings page's row both flipped the same
    `.theme-dark` class): the AppBar's toggle icon is gone, and the
    one real control now lives on its own `/settings/themes` page,
    reached through the Settings icon below like any other Settings
    destination. See `docs/foundational/ui-ux-mapping.md`'s updated
    "Settings -> Theme screen" entry for why a dedicated page makes
    sense again now that Settings itself has sub-pages to route
    between."""
    return Container(
        Heading(title, level=1, class_name="md-title"),
        IconButton("Settings", "settings", href="/settings"),
        class_name="md-topbar",
    )


RAIL_ITEMS = [
    ("home", "Home", "/", "home"),
    ("docs", "Docs", "/docs", "docs"),
    ("about", "About", "/about", "info"),
    ("settings", "Settings", "/settings", "settings"),
]


def NavRail(active):
    """Material navigation rail -- only displayed from 600px up (see the
    media queries above); phones keep arkster's top-bar-only layout."""
    items = []
    for key, label, href, icon in RAIL_ITEMS:
        items.append(
            Container(
                Container(class_name=f"md-pill md-ic md-ic-{icon}"),
                Link(label, href=href, class_name="md-rail-label md-stretch"),
                class_name="md-rail-item active" if key == active else "md-rail-item",
            )
        )
    return Container(*items, class_name="md-rail")


def SearchBar(placeholder, href):
    """arkster's SearchBar pill. Real doc search is on the roadmap; until
    then it opens the Browse screen, where the category filtering lives."""
    return Link(placeholder, href=href, class_name="md-search md-ic md-ic-search")


def FeaturedCard(title, blurb, href):
    return Container(
        Text("FEATURED", class_name="md-label"),
        Container(
            Link(title, href=href, class_name="md-hero-title md-stretch"),
            Text(blurb, class_name="md-hero-body"),
        ),
        class_name="md-hero",
    )


def ContinueCard(title, subtitle, href, icon):
    return Container(
        Container(
            Container(class_name=f"md-thumb md-ic md-ic-{icon}"),
            Container(
                Link(title, href=href, class_name="md-card-title md-stretch"),
                Text(subtitle, class_name="md-card-sub"),
                class_name="md-card-text",
            ),
            class_name="md-card-top",
        ),
        Link("Read", href=href, class_name="md-btn"),
        class_name="md-card",
    )


def Shelf(title, view_all_href, cards):
    return Container(
        Container(
            Heading(title, level=2, class_name="md-section-title"),
            Link("View all", href=view_all_href, class_name="md-view-all"),
            class_name="md-row-header",
        ),
        Container(*cards, class_name="md-shelf"),
    )


def BrowseCard(label, href):
    return Link(label, href=href, class_name="md-browse")


def FilterChip(label, value):
    """Material 3 filter chip for the `/docs` category row. Wires to the
    same `State("category", ...)`/`Action.set(...)` mechanism the old
    plain `.chip` Button used -- only the visual treatment changes.
    No selected/active chip highlight: `settings.py`'s docstring
    documents `bind_class=Bind.when(...)` crashing on this installed
    ARKlight-Alpha (0.070.6) for every call shape tried, and that's the
    building block a "currently selected chip" state would need."""
    return Button(label, on_click=Action.set("category", value), class_name="md-chip")


def DocCard(title, blurb, href, badge=None):
    """Material 3 doc-listing card for the longer `/docs` and
    `/docs/foundational` grids -- text-only, no icon thumbnail (unlike
    Home's `ContinueCard`, which only ever shows two items)."""
    children = [
        Link(title, href=href, class_name="md-doc-card-title md-stretch"),
        Text(blurb, class_name="md-body-muted"),
    ]
    if badge:
        children.append(Text(badge, class_name="md-badge"))
    return Container(*children, class_name="md-doc-card")


def SettingsRow(icon, title, subtitle, href):
    """Material 3 list-item row for the Settings index (Stage 4 of the
    M3 rollout, docs/implementation/m3-rollout.md): a real leading icon
    (this file's existing `.md-ic-*` mask system) in place of the old
    letter-in-a-circle placeholder, the whole row one click target via
    `.md-stretch`, and a trailing chevron so the row reads as "goes
    somewhere" rather than a dead-end label. Stack two or more inside
    one `Container(..., class_name="md-settings-card")` for an
    automatic divider between them (see `.md-settings-row +
    .md-settings-row` above) -- no `is_last`-style flag needed."""
    return Container(
        Container(class_name=f"md-settings-icon md-ic md-ic-{icon}"),
        Container(
            Link(title, href=href, class_name="md-settings-title md-stretch"),
            Text(subtitle, class_name="md-body-muted"),
            class_name="md-settings-text",
        ),
        Container(class_name="md-settings-chevron md-ic md-ic-chevron-right"),
        class_name="md-settings-row",
    )


def PageShell(active, title, *content):
    """The shared Material 3 app frame -- AppBar + NavRail -- wrapping
    arbitrary page content. Stage 1 of the M3 rollout
    (docs/implementation/m3-rollout.md) puts every Python-authored page
    on this shell in place of the old `NavBar()`/`footer()` pair, so
    the nav/top-bar chrome is consistent everywhere. It does NOT
    re-skin what's passed in as `content` -- a page ported this stage
    keeps its existing markup (`.card`, `.chip-row`, `.settings-*`,
    ...) verbatim, which is why `title` currently shows up twice on
    those pages (once in the AppBar, once as that page's own inner
    `Heading(...)`) until a later stage removes the duplicate. See the
    rollout doc for the per-page staging and why that's deliberate
    rather than an oversight."""
    return Container(
        NavRail(active=active),
        Container(
            AppBar(title),
            Container(*content, class_name="md-content"),
            class_name="md-main",
        ),
        class_name="md-app",
        id="app-root",
    )
