# include <stdlib.ARKlight>

from components.m3 import DocCard, FilterChip, PageShell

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

    Stage 3 of the M3 rollout (docs/implementation/m3-rollout.md): the
    chip row and card grid are now Material 3 (`FilterChip`/`DocCard`,
    components/m3.py) instead of the old plain `.chip`/`.card`/`.badge`
    markup Stage 1 left in place, and the duplicate
    `Heading("Browse all docs")` is dropped now that the AppBar carries
    the title -- same reasoning as Stage 2's `/about` port. The
    `State`/`Show(Predicate...)` reactive filtering itself is
    unchanged; only the visual treatment of what gets shown/hidden
    changed. `test_docs_browse_page_has_category_chips` now checks for
    `.md-chip-row` instead of the old `.chip-row`."""
    chips = [FilterChip(label, value) for value, label in CATEGORIES]

    cards = []
    for category, title, href, blurb in PAGES:
        cards.append(
            Show(
                Predicate.one_of("category", ["all", category]),
                DocCard(title, blurb, href, badge=category),
            )
        )

    return Page(
        State("category", "all"),
        PageShell(
            "docs",
            "Browse all docs",
            Container(*chips, class_name="md-chip-row"),
            Container(*cards, class_name="md-doc-grid"),
        ),
        title="Browse docs — ARKlight Docs",
        description="Every ARKlight doc page, filterable by category.",
        favicon="assets/icon.svg",
    )
