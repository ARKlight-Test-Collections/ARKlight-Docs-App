# include <stdlib.ARKlight>

from components.m3 import PageShell
from components.theme_toggle import ThemeToggle


def settings_themes():
    """/settings/themes -- the one live control the old flat /settings
    page carried inline, now on its own destination now that Settings
    is an index (docs/implementation/m3-rollout.md's Stage 4). Carries
    over the exact same `ThemeToggle()` component and swatch-preview
    markup earlier stages left in place -- only where it lives
    changed, not how it works or what it's built from.

    `docs/foundational/ui-ux-mapping.md`'s "Settings -> Theme screen"
    row previously collapsed this into a bare nav-level toggle because
    a two-state switch didn't justify a whole page by itself. That
    reasoning held *only* while Settings had nothing else to route to;
    now that Settings is an index with Privacy, Terms, and About as
    real siblings, a dedicated Theme destination is consistent with
    the rest of the index rather than a special case."""
    return Page(
        PageShell(
            "settings",
            "Theme",
            Container(
                Container(
                    Container(class_name="theme-swatch-light"),
                    Container(class_name="theme-swatch-dark"),
                    class_name="theme-swatch-pair",
                ),
                Container(
                    Text("Light or dark", class_name="md-body"),
                    Text(
                        "Applies everywhere on this site, instantly -- no reload.",
                        class_name="md-body-muted",
                    ),
                    class_name="md-settings-text",
                ),
                ThemeToggle(),
                class_name="md-settings-card md-settings-control-row",
            ),
        ),
        title="Theme — ARKlight Docs",
        description="Switch between light and dark.",
        favicon="assets/icon.svg",
    )
