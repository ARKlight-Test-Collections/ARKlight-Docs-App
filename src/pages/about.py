# include <stdlib.ARKlight>

from components.m3 import PageShell


def about():
    """/about -- kept from arkster's AboutRoute per
    docs/foundational/architecture.md ("same 'what is this, who made
    it, where's the source' role"). Minimal stub: NavBar links here
    from every page, so a missing page here would halt the build on
    an unresolved link rather than just being an empty roadmap item.
    Expand with real project/attribution copy as the roadmap
    (docs/proposal/roadmap.md) calls for.

    Stage 1 of the M3 rollout (docs/implementation/m3-rollout.md): on
    the shared `PageShell` now instead of `NavBar()`/`footer()`. Inner
    content is untouched this stage -- see `PageShell`'s own docstring
    for why "About" currently appears twice (AppBar + inner Heading)."""
    return Page(
        PageShell(
            "about",
            "About",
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
        ),
        title="About — ARKlight Docs",
        description="What this site is, and where its source lives.",
        favicon="assets/icon.svg",
    )
