# include <stdlib.ARKlight>

from components.theme_toggle import ThemeToggle


@component(props={"active": Prop(default=None)})
def NavBar(active=None):
    """The shared nav bar for Python-authored pages. `active` is one of
    "home"/"docs"/"about" -- pass it from each page so the current link
    gets highlighted. Doc category/page routes under /docs/* are
    Markdown- or Python-authored depending on the page; NavBar does not
    care which authoring format backs a route. Carries the persistent
    theme toggle per docs/foundational/ui-ux-mapping.md's "Reader
    Preferences pill" row -- the one state-like control every page
    needs, so it lives here rather than per-page."""
    return Container(
        Link("Home", href="/", class_name="active" if active == "home" else None),
        Link("Docs", href="/docs", class_name="active" if active == "docs" else None),
        Link("About", href="/about", class_name="active" if active == "about" else None),
        Link("Settings", href="/settings", class_name="active" if active == "settings" else None),
        ThemeToggle(),
        class_name="nav",
        id="site-nav",
        shell_persistent=True,
    )
