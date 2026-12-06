# include <stdlib.ARKlight>

from components.footer import footer
from components.nav import NavBar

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
    docs/proposal/roadmap.md for Implementation/Proposal)."""
    items = []
    for title, href, blurb in PAGES:
        items.append(
            Container(
                Heading(title, level=3),
                Text(blurb, class_name="muted"),
                Link("Read", href=href),
                class_name="card",
            )
        )

    return Page(
        Container(
            NavBar(active="docs"),
            Heading("Foundational"),
            Text(
                "The core reading for how ARKlight works and why it's built this way.",
                class_name="muted",
            ),
            Link("Start here", href=PAGES[0][1], class_name="cta"),
            Container(*items, class_name="card-grid"),
            footer(),
            id="app-root",
        ),
        title="Foundational docs — ARKlight Docs",
        description="The core reading for how ARKlight works and why it's built this way.",
        favicon="assets/icon.svg",
    )
