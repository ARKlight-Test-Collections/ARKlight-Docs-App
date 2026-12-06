# include <stdlib.ARKlight>

from components.m3 import PageShell

# Shared with pages/settings_about.py -- Settings' own About destination
# (docs/implementation/m3-rollout.md's Stage 4 Settings-index rework)
# shows this exact copy rather than a reworded duplicate, since both
# routes answer the same "what is this, where's the source" question.
ABOUT_BODY = (
    "ARKlight Docs is a documentation site for ARKlight, "
    "built in ARKlight -- whose UI/UX repurposes the arkster "
    "Android reading app's shelf/detail/preferences shape "
    "for browsing docs instead of novels."
)
ABOUT_SOURCE = "Source: github.com/ARKlight-Test-Collections/ARKlight-Docs-App"


def about():
    """/about -- kept from arkster's AboutRoute per
    docs/foundational/architecture.md ("same 'what is this, who made
    it, where's the source' role"). Minimal stub: NavBar links here
    from every page, so a missing page here would halt the build on
    an unresolved link rather than just being an empty roadmap item.
    Expand with real project/attribution copy as the roadmap
    (docs/proposal/roadmap.md) calls for.

    Stage 2 of the M3 rollout (docs/implementation/m3-rollout.md): the
    duplicate `Heading("About")` Stage 1 left in place is gone now that
    the AppBar alone carries the page title, and both paragraphs use
    the new `.md-body`/`.md-body-muted` Material 3 body-text styles
    (components/m3.py) instead of the old `.muted`/plain-`Text`
    treatment -- body-large for the real "what this is" copy, body-
    medium/muted for the source-attribution line, matching how arkster
    itself de-emphasizes secondary metadata under a primary line."""
    return Page(
        PageShell(
            "about",
            "About",
            Text(ABOUT_BODY, class_name="md-body"),
            Text(ABOUT_SOURCE, class_name="md-body-muted"),
        ),
        title="About — ARKlight Docs",
        description="What this site is, and where its source lives.",
        favicon="assets/icon.svg",
    )
