# include <stdlib.ARKlight>

from components.m3 import DocCard, PageShell

PAGES = [
    ("What ARKlight Is", "/docs/foundational/what-arklight-is",
     "The project's own definition of itself, and why the familiar labels don't quite fit."),
    ("Getting Started", "/docs/foundational/getting-started",
     "Installing ARKlight and building your first site."),
    ("CLI Reference", "/docs/foundational/cli-reference",
     "The shipped arklight subcommands, in brief."),
]


def docs_foundational():
    """/docs/foundational -- carries over arkster's Novel Detail screen
    shape (see docs/foundational/ui-ux-mapping.md): a "Start here" CTA
    plus a list of the category's pages. Arc tabs are dropped: with one
    category live so far there is nothing to tab between yet (see
    docs/proposal/roadmap.md for Implementation/Proposal).

    Stage 3 of the M3 rollout (docs/implementation/m3-rollout.md): on
    `DocCard` (components/m3.py) instead of the old plain `.card`
    markup Stage 1 left in place, `.md-body` instead of `.muted` for
    the intro line, and `.md-btn` instead of `.cta` for "Start here" --
    same Material 3 pieces Stage 3 added for `/docs`. The duplicate
    `Heading("Foundational")` is dropped now that the AppBar carries
    the title, matching Stage 2's `/about` port."""
    items = [DocCard(title, blurb, href) for title, href, blurb in PAGES]

    return Page(
        PageShell(
            "docs",
            "Foundational",
            Text(
                "The core reading for how ARKlight works and why it's built this way.",
                class_name="md-body",
            ),
            Link("Start here", href=PAGES[0][1], class_name="md-btn"),
            Container(*items, class_name="md-doc-grid"),
        ),
        title="Foundational docs — ARKlight Docs",
        description="The core reading for how ARKlight works and why it's built this way.",
        favicon="assets/icon.svg",
    )
