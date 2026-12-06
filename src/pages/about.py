# include <stdlib.ARKlight>

from components.footer import footer
from components.nav import NavBar


def about():
    """/about -- kept from arkster's AboutRoute per
    docs/foundational/architecture.md ("same 'what is this, who made
    it, where's the source' role"). Minimal stub: NavBar links here
    from every page, so a missing page here would halt the build on
    an unresolved link rather than just being an empty roadmap item.
    Expand with real project/attribution copy as the roadmap
    (docs/proposal/roadmap.md) calls for."""
    return Page(
        Container(
            NavBar(active="about"),
            Heading("About"),
            Text(
                "ARKlight Docs is a documentation site for ARKlight, "
                "built in ARKlight -- whose UI/UX repurposes the arkster "
                "Android reading app's shelf/detail/preferences shape "
                "for browsing docs instead of novels.",
                class_name="muted",
            ),
            Text(
                "Source: github.com/ARKlight-Test-Collections/ARKlight-Docs-App"
            ),
            footer(),
            id="app-root",
        ),
        title="About — ARKlight Docs",
        description="What this site is, and where its source lives.",
        favicon="assets/icon.svg",
    )
