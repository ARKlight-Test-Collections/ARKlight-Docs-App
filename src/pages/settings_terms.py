# include <stdlib.ARKlight>

from components.m3 import PageShell


def settings_terms():
    """/settings/terms -- same reversal as settings_privacy.py's
    docstring: dropped at scaffold stage, revisited now that Settings
    has real sub-pages to route to. Content here matches what the
    top-level README's own License section already states (MIT for
    this repo's own content; ARKlight itself is separately GPLv3 +
    Additional Terms) rather than inventing new terms that could
    drift out of sync with it."""
    return Page(
        PageShell(
            "settings",
            "Terms & Conditions",
            Text(
                "This site's own content -- its documentation pages, design "
                "notes, and Python/Markdown source -- is MIT licensed. You're "
                "free to read, copy, and reuse it under those terms; see the "
                "repository's own LICENSE file for the exact text.",
                class_name="md-body",
            ),
            Text(
                "ARKlight itself -- the compiler this site is built with and "
                "documents -- is separately licensed: GPLv3 plus the ARKlight "
                "Additional Terms. That license covers the compiler and its "
                "embedded runtime, not this site's own content, and not any "
                "site you build with it.",
                class_name="md-body",
            ),
            Text(
                "This site is provided as-is, with no warranty of any kind, "
                "in line with the MIT license's own \u201cas is\u201d clause.",
                class_name="md-body-muted",
            ),
        ),
        title="Terms & Conditions — ARKlight Docs",
        description="Licensing terms for this site and the ARKlight compiler it's built with.",
        favicon="assets/icon.svg",
    )
