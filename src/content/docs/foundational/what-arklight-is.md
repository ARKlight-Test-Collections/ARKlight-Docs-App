---
title: What ARKlight Is
description: Why ARKlight calls itself a compiler framework, not a static-site generator or a frontend framework.
route: /docs/foundational/what-arklight-is
---

## What ARKlight Is

ARKlight's own foundational docs are explicit that it resists the
obvious labels. It isn't a static-site generator (those template
existing HTML; ARKlight compiles a closed Python component vocabulary
down to HTML/CSS/JS from scratch). It isn't a frontend framework in
the React/Vue/Svelte sense either, because there is no client-side
runtime evaluating your code — by the time a page reaches a browser,
the Python is gone.

The stated goal is day-to-day ergonomics comparable to a frontend
framework — component calls, props, a reactive core, a real dev
loop — without loosening the one rule everything else follows:
**compiler first, runtime last.** Anything a frontend framework would
resolve at runtime with an arbitrary expression, ARKlight resolves at
build time through a fixed, closed primitive (`State`, `Action.*`,
`Derive.*`, `Predicate.*`, `Watch`) — or it simply isn't offered yet.
There is no escape hatch that lets ARKlight-authored code execute
arbitrary logic in the browser; `script-extension` (see the CLI
reference and the project's own `EXPERIMENTAL-APIS.md`) is the one
sanctioned way to hand-write JavaScript, and it's deliberately
separate from the closed vocabulary rather than a crack in it.

Two audiences are named explicitly as the reason this project exists
in this shape at all: Python developers who want to ship a UI without
adopting a second language's tooling, and educators who want students
to see the whole pipeline — Python in, plain HTML/CSS/JS out — without
a bundler or a virtual DOM obscuring what's actually happening.

[Back to Foundational](/docs/foundational) · [Browse all docs](/docs)
