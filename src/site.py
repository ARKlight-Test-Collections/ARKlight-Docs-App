# include <stdlib.ARKlight>
# include <markdown.ARKlight>

from pages.home import home
from pages.about import about
from pages.docs_browse import docs_browse
from pages.docs_foundational import docs_foundational

site = Site()


# The real @site.page(...) decorators live here, not in pages/*.py --
# static discovery (arklight.parser.discover) only looks at the entry
# file's own source. The three content/docs/foundational/*.md pages
# are NOT registered here on purpose: they come from
# content/docs/foundational/*.md instead, discovered at build time
# (arklight.content.discovery.discover_content) and routed per each
# file's own front-matter `route:`, enabled by the
# `# include <markdown.ARKlight>` above.


@site.page("/")
def home_page():
    return home()


@site.page("/about")
def about_page():
    return about()


@site.page("/docs")
def docs_page():
    return docs_browse()


@site.page("/docs/foundational")
def docs_foundational_page():
    return docs_foundational()
