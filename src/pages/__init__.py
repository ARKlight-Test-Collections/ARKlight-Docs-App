"""One module per Python-authored route. Each exposes a plain function
that returns a `Page(...)` -- the real `@site.page(...)` decorator
lives in site.py, which imports this and wires it up (see site.py for
why). Markdown-authored routes (content/*.md) have no module here at
all; they are discovered directly from content/."""
