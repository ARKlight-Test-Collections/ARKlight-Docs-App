# Content pipeline

How a doc topic becomes a page, and the current hand-maintained list
that exists specifically because Markdown and Python pages don't share
a route registry (see `site-structure.md`).

## Authoring-mode decision rule

- **Hand-written Python page** (in `site.py` or a module it imports and
  calls from an in-entry-file `@site.page(...)`): anything with
  interactive state — filter chips, tabs, the reading-prefs panel. This
  is everything under `/`, `/docs`, `/docs/{category}` today.
- **Markdown page** (`content/**/*.md`, discovered via
  `# include <markdown.ARKlight>`): prose-only reference material with
  no interactive chrome of its own, reached by drilling into a category
  page. This is everything under `/docs/{category}/{page-slug}` today.

## Current page list

| Route | Authoring mode | Source |
|---|---|---|
| `/` | Python | `site.py: home()` |
| `/docs` | Python | `site.py: browse()` |
| `/docs/foundational` | Python | `site.py: foundational_category()` |
| `/docs/implementation` | Python | `site.py: implementation_category()` |
| `/about` | Python | `site.py: about()` |
| `/docs/foundational/getting-started` | Markdown | `content/foundational/getting-started.md` |
| `/docs/foundational/component-vocabulary` | Markdown | `content/foundational/component-vocabulary.md` |
| `/docs/implementation/script-extension` | Markdown | `content/implementation/script-extension.md` |

Every Markdown file above has its back-link to its category page
hand-written into its own frontmatter/body (see each file) — per
`site-structure.md`, this doesn't happen automatically.

**When adding a page:** add the file, add its back-link inside the
file itself, and add its row to the table above in the same commit —
this table is the closest thing this project has to the single
route list ARKlight itself doesn't maintain across both authoring
modes yet.
