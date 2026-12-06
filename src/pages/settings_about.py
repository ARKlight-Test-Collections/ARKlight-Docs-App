# include <stdlib.ARKlight>

from components.m3 import PageShell
from pages.about import ABOUT_BODY, ABOUT_SOURCE


def settings_about():
    """/settings/about -- the same "what is this, where's the source"
    content as the top-level `/about` page (imported from
    `pages.about`, not re-typed), reached through Settings as well as
    through the NavRail's own About item. Having both isn't a
    duplication bug: arkster itself exposes an app's "about" info from
    more than one place (a dedicated screen, plus Settings -> About),
    and this mirrors that rather than forcing a single entry point."""
    return Page(
        PageShell(
            "settings",
            "About",
            Text(ABOUT_BODY, class_name="md-body"),
            Text(ABOUT_SOURCE, class_name="md-body-muted"),
        ),
        title="About — ARKlight Docs",
        description="What this site is, and where its source lives.",
        favicon="assets/icon.svg",
    )
