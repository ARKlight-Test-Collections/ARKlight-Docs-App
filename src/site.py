# include <stdlib.ARKlight>
# include <markdown.ARKlight>

from pages.home import home
from pages.about import about
from pages.docs_browse import docs_browse
from pages.docs_foundational import docs_foundational

# app_shell=True: puts hx-boost="true" on <body>, so same-origin
# navigation goes through htmx's AJAX + DOM-swap instead of a full
# document reload. The tab's JS context (and any persisted
# State(persist=True, scope="global")) is never torn down between
# pages. This stays entirely inside ARKlight's closed vocabulary --
# no client router, no new JS written by us, no component tree that
# survives navigation: see ARKlight-Alpha's
# docs/Foundational/WHAT-ARKLIGHT-IS.md, Section 4 ("app_shell=True
# makes navigation *feel* smoother; it does not make ARKlight's
# output an SPA in the technical sense") and
# docs/Implementation/APP-SHELL-ADDENDUM.md for exactly which parts
# of htmx are vendored in already vs. still staged (view-transitions
# and key-scoped reactive DOM diffing are PLANNED, not shipped at
# this installed version, 0.70.6).
site = Site(app_shell=True)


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
