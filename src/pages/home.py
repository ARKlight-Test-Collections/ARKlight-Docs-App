# include <stdlib.ARKlight>

from components.m3 import (
    AppBar,
    BrowseCard,
    ContinueCard,
    FeaturedCard,
    NavRail,
    SearchBar,
    Shelf,
)


def home():
    """/ landing page -- a carbon copy of arkster's Home screen layout
    (feature/home/HomeScreen.kt), Material 3, phone-first with a
    navigation rail from 600px up:

        top app bar (title + theme + settings)
        search pill
        Featured hero card
        horizontal shelf of "continue" cards
        Browse-all card

    arkster's Trending / New Releases shelves are deliberately NOT
    carried over: they rank novels by popularity/recency, and a docs
    site has neither signal (see docs/foundational/ui-ux-mapping.md).
    """
    return Page(
        Container(
            NavRail(active="home"),
            Container(
                AppBar("ARKlight Docs"),
                Container(
                    SearchBar("Search docs", "/docs"),
                    FeaturedCard(
                        "What ARKlight Is",
                        "The project's own definition of itself, and why none "
                        "of the familiar labels quite fit.",
                        "/docs/foundational/what-arklight-is",
                    ),
                    Shelf(
                        "Pick up where the docs leave off",
                        "/docs/foundational",
                        [
                            ContinueCard(
                                "Getting Started",
                                "Foundational",
                                "/docs/foundational/getting-started",
                                "bolt",
                            ),
                            ContinueCard(
                                "CLI Reference",
                                "Foundational",
                                "/docs/foundational/cli-reference",
                                "terminal",
                            ),
                        ],
                    ),
                    BrowseCard("Browse All Docs", "/docs"),
                    class_name="md-content",
                ),
                class_name="md-main",
            ),
            class_name="md-app",
            id="app-root",
        ),
        title="ARKlight Docs",
        description="A documentation site for ARKlight, built in ARKlight.",
        favicon="assets/icon.svg",
    )
