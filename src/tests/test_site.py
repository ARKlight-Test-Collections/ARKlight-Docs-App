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
# "/docs", "/docs/foundational", "/settings" and its four sub-pages are
# Python-authored (pages/*.py); the three content/docs/foundational/*.md
# pages are Markdown-authored -- all go through the same pipeline and
# end up in the same mapping. ("/settings" itself was missing from this
# table even before the Stage 4 Settings-index rework -- added now
# along with its new sub-pages rather than carrying the gap forward.)
ROUTES = {
    "/": "index.html",
    "/about": "about.html",
    "/docs": "docs.html",
    "/docs/foundational": "docs/foundational.html",
    "/docs/foundational/what-arklight-is": "docs/foundational/what-arklight-is.html",
    "/docs/foundational/getting-started": "docs/foundational/getting-started.html",
    "/docs/foundational/cli-reference": "docs/foundational/cli-reference.html",
    "/settings": "settings.html",
    "/settings/themes": "settings/themes.html",
    "/settings/privacy": "settings/privacy.html",
    "/settings/terms": "settings/terms.html",
    "/settings/about": "settings/about.html",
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
    "output_file",
    [
        "index.html",
        "about.html",
        "docs.html",
        "docs/foundational.html",
        "settings.html",
        "settings/themes.html",
        "settings/privacy.html",
        "settings/terms.html",
        "settings/about.html",
    ],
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


@pytest.mark.parametrize(
    "output_file",
    ["index.html", "about.html", "docs.html", "docs/foundational.html", "settings.html"],
)
def test_appbar_has_no_theme_toggle_icon(built, output_file):
    # Stage 4 resolved the Stage 1 double theme-toggle by dropping the
    # AppBar's own icon *button* (components/m3.py's `AppBar`) -- the
    # one real, live control now lives only on /settings/themes.
    # `md-ic-contrast` alone isn't a safe needle on settings.html: the
    # Settings index's own Theme row legitimately reuses the same
    # icon as a plain (non-button) row icon. What Stage 4 actually
    # removed is the icon-*button* shape specifically.
    html = (built / output_file).read_text(encoding="utf-8")
    assert 'class="md-icon-btn md-ic md-ic-contrast"' not in html


def test_settings_themes_page_has_the_live_theme_toggle(built):
    html = (built / "settings" / "themes.html").read_text(encoding="utf-8")
    assert "Toggle theme" in html
    assert 'class="theme-swatch-light"' in html
    assert 'class="theme-swatch-dark"' in html


def test_settings_index_links_to_its_four_sub_pages(built):
    # Internal Link(...) hrefs are rewritten to relative output-file
    # paths at build time (component-vocabulary.md), not left as the
    # route strings passed to Link(href=...).
    html = (built / "settings.html").read_text(encoding="utf-8")
    for href in (
        "settings/themes.html",
        "settings/privacy.html",
        "settings/terms.html",
        "settings/about.html",
    ):
        assert f'href="{href}"' in html


def test_settings_about_matches_the_top_level_about_page(built):
    # pages/settings_about.py imports its copy from pages/about.py
    # rather than re-typing it -- assert the built output actually
    # carries the same source-attribution text, not just that both
    # pages happen to exist.
    about_html = (built / "about.html").read_text(encoding="utf-8")
    settings_about_html = (built / "settings" / "about.html").read_text(encoding="utf-8")
    needle = "github.com/ARKlight-Test-Collections/ARKlight-Docs-App"
    assert needle in about_html
    assert needle in settings_about_html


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
