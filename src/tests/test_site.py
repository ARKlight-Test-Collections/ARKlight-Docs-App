"""Build smoke tests. Run with `pytest` (`pip install pytest` first).

They build the real site into a temp directory, so a broken import, a
misspelled component, a missing required prop, or a route collision
between a Markdown file and `@site.page(...)` fails here in
milliseconds instead of at deploy time. Add a Python-authored page to
site.py, or a new content/*.md file -> add its output file to ROUTES.
"""

from pathlib import Path

import pytest

from arklight.compiler.pipeline import build

SITE = Path(__file__).resolve().parent.parent / "site.py"

# route -> the file `arklight build` writes for it. "/", "/about",
# "/docs" and "/docs/foundational" are Python-authored (pages/*.py);
# the three content/docs/foundational/*.md pages are Markdown-authored
# -- all go through the same pipeline and end up in the same mapping.
ROUTES = {
    "/": "index.html",
    "/about": "about.html",
    "/docs": "docs.html",
    "/docs/foundational": "docs/foundational.html",
    "/docs/foundational/what-arklight-is": "docs/foundational/what-arklight-is.html",
    "/docs/foundational/getting-started": "docs/foundational/getting-started.html",
    "/docs/foundational/cli-reference": "docs/foundational/cli-reference.html",
}


@pytest.fixture(scope="module")
def built(tmp_path_factory):
    out_dir = tmp_path_factory.mktemp("ARK")
    build(SITE, out_dir)
    return out_dir


@pytest.mark.parametrize("output_file", ROUTES.values())
def test_every_route_builds(built, output_file):
    assert (built / output_file).exists()


@pytest.mark.parametrize(
    "output_file", ["index.html", "about.html", "docs.html", "docs/foundational.html"]
)
def test_python_authored_page_has_the_m3_shell(built, output_file):
    # Stage 1 of the M3 rollout (docs/implementation/m3-rollout.md) put
    # every Python-authored page on the shared PageShell (AppBar +
    # NavRail), replacing the old NavBar()/footer() pair this test used
    # to check for. There is no longer a page that renders the old
    # `.nav`/`<footer>` markup to assert on.
    html = (built / output_file).read_text(encoding="utf-8")
    assert 'class="md-app"' in html
    assert 'class="md-rail"' in html
    assert 'class="md-topbar"' in html
    assert "<footer" not in html


def test_markdown_authored_pages_render_their_content(built):
    html = (built / "docs" / "foundational" / "what-arklight-is.html").read_text(
        encoding="utf-8"
    )
    assert "What ARKlight Is" in html


def test_docs_browse_page_has_category_chips(built):
    # Stage 3 of the M3 rollout (docs/implementation/m3-rollout.md)
    # re-skinned the chip row/card grid as Material 3 (`.md-chip-row`,
    # `.md-doc-grid`) in place of the old `.chip-row`/`.card-grid`.
    html = (built / "docs.html").read_text(encoding="utf-8")
    assert 'class="md-chip-row"' in html
    assert 'class="md-doc-grid"' in html


def test_assets_are_copied_into_the_build(built):
    assert (built / "assets" / "icon.svg").exists()
