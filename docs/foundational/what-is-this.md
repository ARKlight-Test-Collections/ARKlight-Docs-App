# What is this

A static documentation website for the ARKlight compiler, built using
ARKlight itself, whose navigation and visual design are adapted from
the `arkster` Android app (a local-first novel reader/organizer).

## Scope

- Document ARKlight: getting started, the component vocabulary, the
  CLI, the experimental-APIs escape hatches, alpha-vs-main differences.
- Present that documentation the way arkster presents a library of
  novels: a landing page that doesn't dump the whole tree at once, a
  filterable all-pages browse view, and a per-page reading experience
  with persistent (not buried-in-a-menu) reading-comfort controls.
- Stay a plain static site. No accounts, no server, no analytics — the
  same "offline-first, nothing collected" posture arkster's own
  Privacy Policy describes, because nothing here needs anything more.

## Non-goals

- Not a fork or port of arkster's Kotlin code. The two run on
  completely different stacks; only the *shape* of the UI carries
  over, re-expressed in ARKlight's own component vocabulary.
- Not a replacement for ARKlight's official docs site
  (`ARKlight.dev` / `arklight.arklight-compiler.workers.dev`) — this
  is a design exploration / alternate presentation, not a competing
  canonical source. Content here should stay faithful to what
  ARKlight's own `docs/Foundational/` tree says, not invent behavior.
- Not chasing feature parity with arkster's reader (no per-paragraph
  bookmarking, no multi-format chapter sources) — only the navigation
  and browsing patterns that genuinely transfer to a docs use case.

## Audience

Someone learning or referencing ARKlight who wants to browse docs the
way they'd browse a library shelf: skim what's new/important, drill
into a topic, adjust reading comfort once and have it stick, and get
back to "all docs" without losing their place.
