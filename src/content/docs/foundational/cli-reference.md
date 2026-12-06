---
title: CLI Reference
description: The shipped arklight subcommands, in brief.
route: /docs/foundational/cli-reference
---

## CLI Reference

The installed `arklight` command exposes ten subcommands (verified
directly against this project's own ARKlight-Alpha install, `arklight
--help`, rather than copied from memory):

| Command | What it does |
| --- | --- |
| `build` | Compiles a `site.py` entry file to static HTML + CSS + JS. |
| `pack` | Packs a build directory into a single sealed `.ark` bundle — an HTML/archive polyglot that opens directly in a browser, no server or unzip step. |
| `unpack` | Reverses `pack`, extracting a bundle's archive half back into a build directory. |
| `pwa` | Turns a build directory into an installable PWA (manifest + service worker). |
| `android` | Packages a build directory as a native Android app (`scaffold`, templating only, no JDK/SDK required; `sync` re-syncs an already-scaffolded project's assets). Alpha-only — not on ARKlight's stable `main`. |
| `desktop` | Packages a build directory as a native desktop app, Linux only for now (`scaffold` templates a GTK3 + WebKit2GTK host project; `build` shells out to its generated `make`). Alpha-only — not on ARKlight's stable `main`. |
| `deploy` | Builds the site, then hands off to a hosting provider's own CLI — currently only Cloudflare Workers via Wrangler — rather than reimplementing deployment logic itself. |
| `new` | Scaffolds a new project from one of four built-in templates. |
| `search` | Looks up a component, behavior, `Action.*`, `Derive.*`, or `Predicate.*` entry's exact schema — the single highest-leverage command for checking a prop name instead of guessing from memory. |
| `live-streaming` | Alpha-only dev tool: rebuilds and reloads the browser on every save. |

This site's own build used a few of these directly. `arklight new
<name> --template markdown-production` scaffolded the original
`src/` layout. `arklight build site.py -o ARK` is the one that matters
day to day. `arklight search --retrieve-doc`, run from inside an
editable ARKlight-Alpha checkout rather than a plain installed wheel,
pulled the real foundational documentation this page and its siblings
are based on — a plain `pip install` wheel doesn't ship the `docs/`
tree at all. Every component this site itself uses (`Container`,
`Heading`, `Text`, `Link`, `Button`, `Footer`, `State`, `Show`, plus
`Action.set` and `Predicate.one_of` on the `/docs` browse page) was
checked this same way against the installed compiler's own schema
rather than assumed.

One flag worth knowing beyond the subcommands themselves:
`arklight --upgrade-alpha`, covered on the
[Getting Started](/docs/foundational/getting-started) page, which sets
up the isolated alpha checkout this whole site depends on.

[Back to Foundational](/docs/foundational) · [Browse all docs](/docs)
