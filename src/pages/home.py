# include <stdlib.ARKlight>

from components.footer import footer
from components.nav import NavBar


def home():
    """/ landing page. Carries over arkster's Home screen shape (see
    docs/foundational/ui-ux-mapping.md): a featured/spotlight card, a
    "pick up where the docs leave off" row, and a browse-all CTA.
    Real search and a genuine "recently updated" signal are left for
    the roadmap (docs/proposal/roadmap.md) -- this is the minimum real
    content that stands the shape up, not the full thing."""
    return Page(
        Container(
            NavBar(active="home"),
            Container(
                Heading("ARKlight Docs"),
                Text(
                    "A documentation site for ARKlight, built in ARKlight.",
                    class_name="muted",
                ),
                class_name="hero",
            ),
            Container(
                Heading("Start here", level=2),
                Container(
                    Heading("What ARKlight Is", level=3),
                    Text("The project's own definition of itself, and why none of the familiar labels quite fit."),
                    Link("Read it", href="/docs/foundational/what-arklight-is"),
                    class_name="card",
                ),
                class_name="section",
            ),
            Container(
                Heading("Pick up where the docs leave off", level=2),
                Container(
                    Link("Getting Started", href="/docs/foundational/getting-started"),
                    Link("CLI Reference", href="/docs/foundational/cli-reference"),
                    class_name="card-row",
                ),
                class_name="section",
            ),
            Container(
                Link("Browse all docs", href="/docs", class_name="cta"),
                class_name="section",
            ),
            footer(),
            id="app-root",
        ),
        title="ARKlight Docs",
        description="A documentation site for ARKlight, built in ARKlight.",
        favicon="assets/icon.svg",
    )
