"""
Reference only -- not imported anywhere, not required for anything to
work. content/*.md already renders styled without this file; it exists
purely so the classes ARKlight's Markdown pipeline uses are visible
somewhere in this project, the same way components/nav.py and
components/footer.py make the Python-authored side's pieces visible.

Every block a content/*.md file produces gets one of these classes
automatically (arklight.content.markdown, Stage M6 of the design
record in docs/Foundational/DESIGN-NOTES.md, "Design record: Markdown
as first-class content") -- nothing to write,
nothing to opt into:

    ark-md-h1 .. ark-md-h6    headings (each also gets a slugged id=,
                              for [text](#fragment) anchor links)
    ark-md-p                  paragraphs
    ark-md-list               ark-md-ordered-list    ark-md-item
    ark-md-pre                ark-md-code-block
    ark-md-blockquote         ark-md-hr               ark-md-img
    ark-md-table  ark-md-thead  ark-md-tbody  ark-md-tr
    ark-md-th  ark-md-td
    ark-md-strong  ark-md-em  ark-md-code  ark-md-link
        (inline markup normally reached via a descendant selector off
        the paragraph/cell/blockquote class above -- these three exist
        for the rare case where a whole paragraph is just one of them,
        e.g. a line that is only "**bold**")

ARKlight ships default styling for all of them already
(arklight/backend/css/markdown_defaults.py) -- that's what content/
about.md and content/guide.md look like out of the box, with nothing
written here.

THEMING: `Site(markdown_theme=...)` picks one of three built-in
presets wholesale, no site.style_selector(...) needed at all
(arklight/backend/css/markdown_presets.py):

    "light"    ARKlight's stock bright/indigo default -- what you get
               today even without setting markdown_theme at all.
    "dark"     A near-black, warm-tinted background (#16140f) with
               the exact clay/tan/taupe accent palette ARKlight's own
               `arklight search` CLI already renders Markdown in at
               the terminal (arklight/cli/mdrender.py) -- one-to-one
               with that ANSI color scheme, not a separate invention.
    "reading"  A pale amber/parchment background with dark warm ink
               and a narrower measure + taller line-height for long-
               form reading comfort -- its own design, not modeled on
               light or dark.

Set it in site.py:

    site = Site(markdown_theme="reading")

DISCLAIMER: beyond picking one of those three named presets, this is
still default styling only, for now. There is no dedicated, supported
way yet to hand-tune a preset's individual colors, or to swap in a
*fourth*, fully custom Markdown theme -- only the same
allow_redefine=True escape hatch every other built-in utility class
(.card, .nav, ...) already has, since these classes are reserved the
same protected way. Uncomment and edit whichever line below you want
to try, on top of whichever markdown_theme (if any) you picked above:

    # site.style_selector(
    #     "ark-md-h1",
    #     {"color": "#cc785c"},
    #     allow_redefine=True,
    # )

Add that call (with your own `site = Site()` import) wherever site.py
already calls other site.*(...) setup, not here -- this module is
documentation, not wiring.
"""
