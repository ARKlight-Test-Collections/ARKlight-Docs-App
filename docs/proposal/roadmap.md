# Roadmap

Rough priority order, not commitments.

## Near-term

- **Real content.** Today's `content/` pages are stubs demonstrating
  the pipeline, not a faithful port of ARKlight's actual
  `docs/Foundational/`/`docs/reference/` trees. Porting real content
  is most of the remaining work here — the scaffold (nav, theme,
  browse/filter, page template) is the part that's done.
- **`/docs/proposal` and `/docs/reference` category pages**, matching
  ARKlight-Alpha's own `docs/` top-level split (`Backends`,
  `Far Future Concern`, `Foundational`, `Implementation`, `Proposals`,
  `reference`, `version history`) more completely — this project
  currently only has Foundational/Implementation wired up.
- **A real search**, since the category filter chips only filter by
  one dimension (category) and arkster's own chapter-search box
  (title-substring match) has no analog here yet.

## Open questions

- Whether to track ARKlight's upstream docs via a vendoring script
  (pull real `docs/Foundational/*.md` content in, rewritten for this
  site's nav) or keep this permanently a smaller, curated subset —
  undecided; vendoring risks drifting out of sync with the compiler's
  actual behavior the same way the old third-party example projects
  the `arklight-examples` skill tracks did.
- Whether the Markdown-authoring layout gap (no shared nav/footer —
  see `docs/implementation/site-structure.md`) gets fixed upstream
  before this project needs to scale past a handful of Markdown pages,
  or whether it's worth building a thin Python wrapper per Markdown
  page sooner to force the shared layout now.

**Resolved:** Privacy Policy / Terms page — previously dropped at
scaffold stage (`docs/foundational/architecture.md`) on the reasoning
that a fully static, no-collection site doesn't need either. Both
exist now, as `/settings/privacy` and `/settings/terms`, once Settings
was reshaped into a real index with somewhere to route them from (see
`docs/implementation/m3-rollout.md`'s Stage 4 note) — rather than
invent legal boilerplate, Privacy states the real,
checked-against-the-code facts and Terms restates this repo's own
MIT/ARKlight-GPLv3 licensing split. Revisit only if the "no
collection" premise itself stops being true (e.g. a real search
backend, analytics).

## Explicitly not planned

- User accounts, saved reading progress, or anything requiring a
  backend — out of scope for a static ARKlight site by construction
  (no server/database/auth in ARKlight's closed vocabulary).
- Live/interactive charts on any future "ARKlight feature comparison"
  page — if that's ever wanted, it follows the pre-rendered-image /
  `Meter` pattern documented in the `arklight-examples` skill, not a
  `script-extension` charting library.
