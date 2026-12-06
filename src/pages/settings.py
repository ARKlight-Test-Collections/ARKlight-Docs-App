# include <stdlib.ARKlight>

from components.m3 import PageShell
from components.theme_toggle import ThemeToggle


def settings():
    """/settings -- carries over arkster's Settings + Theme screens
    (feature/settings/SettingsScreen.kt, ThemeSettingsScreen.kt):
    section labels in small caps, grouped cards, icon-badged rows with
    a trailing affordance, and a per-option swatch preview for Theme.

    Real, hands-on-tested limitation worth stating plainly (same
    spirit as docs/foundational/ui-ux-mapping.md's "Deliberately
    dropped" table and design-system.md's "Known gap"): arkster's
    ThemeSettingsScreen makes Light/Dark/Warm Paper/System Default
    each its own independently-clickable, currently-highlighted
    option card, wired through a ViewModel. The reactive building
    block ARKlight's own component-vocabulary reference names for
    that shape -- `bind_class=Bind.when(...)` -- was tried here
    against this installed ARKlight-Alpha (0.070.6) in every call
    shape its own error messages pointed toward (a state name plus a
    literal, a state name plus a value/class-name mapping dict, a
    Predicate object) and every one either crashes the compiler
    (`TypeError: unhashable type: 'dict'` during AST normalization)
    or crashes the HTML renderer (`TypeError: sequence item 0:
    expected str instance, dict found`) rather than producing working
    output. That's a real alpha rough edge, not a design choice, so
    this page shows the two realistic states (this is a static site;
    arkster's Warm Paper/System Default need a persisted per-user
    ColorScheme and a device day/night signal neither of which exist
    here) as reference swatches next to the one proven, already-
    shipped control -- the shared NavBar's toggle button -- instead of
    faking independently-selectable cards that don't actually select
    anything.

    Stage 1 of the M3 rollout (docs/implementation/m3-rollout.md): on
    the shared `PageShell` now instead of `NavBar()`/`footer()`. The
    AppBar's own theme toggle and this page's row-level `ThemeToggle()`
    both flip the same `.theme-dark` body class, so having both on
    screen this stage is redundant but not broken -- Stage 4 is where
    the settings rows themselves get re-skinned and that redundancy
    gets resolved."""
    return Page(
        PageShell(
            "settings",
            "Settings",
            Heading("Settings", level=1, class_name="page-title"),

            Text("Preferences", class_name="settings-section-label"),
            Container(
                Container(
                    Container(Text("T"), class_name="settings-icon"),
                    Container(
                        Heading("Theme", level=4),
                        Text("Light or dark", class_name="muted"),
                        class_name="settings-row-text",
                    ),
                    Container(
                        Container(class_name="theme-swatch-light"),
                        Container(class_name="theme-swatch-dark"),
                        class_name="theme-swatch-pair",
                    ),
                    ThemeToggle(),
                    class_name="settings-row-last",
                ),
                class_name="settings-card",
            ),

            Text("About", class_name="settings-section-label"),
            Container(
                Container(
                    Container(Text("A"), class_name="settings-icon"),
                    Container(
                        Link("About this site", href="/about", class_name="settings-row-title"),
                        Text("What this is and where it comes from", class_name="muted"),
                        class_name="settings-row-text",
                    ),
                    class_name="settings-row",
                ),
                Container(
                    Container(Text("S"), class_name="settings-icon"),
                    Container(
                        Link(
                            "Source on GitHub",
                            href="https://github.com/ARKlight-Test-Collections/ARKlight-Docs-App",
                            class_name="settings-row-title",
                        ),
                        Text("Read or contribute to this project", class_name="muted"),
                        class_name="settings-row-text",
                    ),
                    class_name="settings-row-last",
                ),
                class_name="settings-card",
            ),

            Text("Built with ARKlight.", class_name="muted settings-footnote"),
        ),
        title="Settings \u2014 ARKlight Docs",
        description="Theme and preferences for ARKlight Docs.",
        favicon="assets/icon.svg",
    )
  
