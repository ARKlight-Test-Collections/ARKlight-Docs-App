# include <stdlib.ARKlight>

from components.m3 import PageShell

# One real category exists so far (Foundational, with 3 pages).
# Implementation/Proposal are the route table's other named categories
# (docs/foundational/architecture.md) but have no content yet -- see
# docs/proposal/roadmap.md. Kept out of CATEGORIES entirely rather than
# shown as empty/disabled chips, since a chip that filters to nothing
# is worse UX than no chip at all.
CATEGORIES = [("all", "All"), ("foundational", "Foundational")]

PAGES = [
    ("foundational", "What ARKlight Is", "/docs/foundational/what-arklight-is",
     "The project's own definition of itself."),
    ("foundational", "Getting Started", "/docs/foundational/getting-started",
     "Installing ARKlight and building your first site."),
    ("foundational", "CLI Reference", "/docs/foundational/cli-reference",
     "The shipped arklight subcommands, in brief."),
]


def docs_browse():
    """/docs -- carries over arkster's Fiction Browse screen shape (see
    docs/foundational/ui-ux-mapping.md): a card grid filtered by a
    chip row. This is the one place real ARKlight reactive state
    (State + Show(Predicate.equals(...)) + Action.set(...)) is used
    rather than a plain class toggle, because "which cards are
    visible" is a value more than one card needs to read.

    Stage 1 of the M3 rollout (docs/implementation/m3-rollout.md): on
    the shared `PageShell` now instead of `NavBar()`/`footer()`. The
    chip row and card grid are NOT yet re-skinned to Material 3 chips/
    cards -- that's Stage 2, tracked in the rollout doc -- so
    `test_docs_browse_page_has_category_chips` still looks for the
    original `.chip-row` class on purpose."""
    chips = [
        Button(
            label,
            on_click=Action.set("category", value),
            class_name="chip",
        )
        for value, label in CATEGORIES
    ]

    cards = []
    for category, title, href, blurb in PAGES:
        cards.append(
            Show(
                Predicate.one_of("category", ["all", category]),
                Container(
                    Heading(title, level=3),
                    Text(blurb, class_name="muted"),
                    Text(category, class_name="badge badge-foundational"),
                    Link("Read", href=href),
                    class_name="card",
                ),
            )
        )

    return Page(
        State("category", "all"),
        PageShell(
            "docs",
            "Browse all docs",
            Heading("Browse all docs"),
            Container(*chips, class_name="chip-row"),
            Container(*cards, class_name="card-grid"),
        ),
        title="Browse docs — ARKlight Docs",
        description="Every ARKlight doc page, filterable by category.",
        favicon="assets/icon.svg",
    )
