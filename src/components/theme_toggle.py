# include <stdlib.ARKlight>


def ThemeToggle():
    """Collapsed per docs/foundational/ui-ux-mapping.md: arkster needed a
    full Settings->Theme screen for four options; a static site only has
    two realistic states, so this is one Button with the built-in
    `toggle` behavior, no State(...) or dedicated page needed."""
    return Button(
        "Toggle theme",
        on_click="toggle",
        behavior_target="#app-root",
        toggle_class="theme-dark",
        class_name="theme-toggle",
    )
