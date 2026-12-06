# include <stdlib.ARKlight>

from components.m3 import PageShell, SettingsRow


def settings():
    """/settings -- Stage 4 of the M3 rollout
    (docs/implementation/m3-rollout.md), reshaped beyond what that
    stage originally scoped: Settings is now an INDEX of destinations
    (Theme, Privacy, Terms & Conditions, About) rather than one page
    mixing an inline theme control with inline About rows.

    Each row is a real Material 3 list item -- leading icon, title,
    subtitle, trailing chevron, the whole row one click target --
    replacing the old letter-in-a-circle placeholder icons
    (`Text("T")`, `Text("A")`, `Text("S")`) Stage 1 left in place. See
    `components.m3.SettingsRow`.

    This also resolves the double theme-toggle Stage 1 flagged: the
    AppBar's own toggle icon is gone (see `components.m3.AppBar`) and
    the one real, live control now lives on its own `/settings/themes`
    page, reached from the row below like every other Settings
    destination -- so there is exactly one theme control on screen at
    any point, not two.

    Privacy and Terms & Conditions were dropped at the original
    scaffold stage as unnecessary for a fully static, no-collection
    site (`docs/foundational/architecture.md`'s route table,
    `docs/proposal/roadmap.md`'s "Open questions"). Both are real
    pages again now, each a plain, honest statement of what a fully
    static site with no accounts, no server, and no analytics
    actually does and doesn't do -- see `pages/settings_privacy.py`
    and `pages/settings_terms.py`."""
    return Page(
        PageShell(
            "settings",
            "Settings",
            Text("Preferences", class_name="md-settings-section-label"),
            Container(
                SettingsRow("contrast", "Theme", "Light or dark", "/settings/themes"),
                class_name="md-settings-card",
            ),
            Text("Legal", class_name="md-settings-section-label"),
            Container(
                SettingsRow(
                    "shield", "Privacy",
                    "What this site does and doesn't collect",
                    "/settings/privacy",
                ),
                SettingsRow(
                    "description", "Terms & Conditions",
                    "Terms for using this site and its source",
                    "/settings/terms",
                ),
                class_name="md-settings-card",
            ),
            Text("About", class_name="md-settings-section-label"),
            Container(
                SettingsRow(
                    "info", "About",
                    "What this site is and where it comes from",
                    "/settings/about",
                ),
                class_name="md-settings-card",
            ),
            Text("Built with ARKlight.", class_name="md-body-muted md-settings-footnote"),
        ),
        title="Settings — ARKlight Docs",
        description="Theme, privacy, terms, and about.",
        favicon="assets/icon.svg",
    )
