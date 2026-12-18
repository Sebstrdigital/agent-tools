# Common rules for every explainer-deck builder

Fill the {PLACEHOLDERS} before handing this to a builder.

## Context
{SERIES_CONTEXT: one paragraph: what the series teaches, who reads it.}
The reader learns from PICTURES: diagrams, flows, tables, balance cards, few words. No walls of text.
The approved baseline deck is `{BASELINE_DECK}/project/`. It is the look. Copy it.

Work folder (your cwd): {WORK_DIR}
- Facts: `{FACT_FILE}` (the sections your deck names). Nothing else is a fact.
- Baseline deck: `{BASELINE_DECK}/project/` (deck.json, deck.css, slides/*.html). READ ALL OF IT FIRST, and look at its `preview-html/*.png`.
- Do NOT edit `build-deck.py`.

## Output per deck
Folder `deck-<slug>/project/` with:
1. `deck.json`: the same shape as the baseline. New `title`, `order`, `sections.s1.description` (one line), `createdOnFiles.at` = now UTC. Same `faces`, `format`, `lists`, `v`.
2. `deck.css`: a BYTE-EXACT copy of the baseline deck.css, then your extra rules appended at the end under `/* deck-<slug> additions */`. Never edit or delete a baseline rule; override by appending a more specific rule. Every class your slides use must be defined:
   `for c in $(grep -oh 'class="[^"]*"' slides/*.html | sed 's/class="//;s/"//' | tr ' ' '\n' | sort -u); do grep -q "\.$c\b" deck.css || echo "UNDEFINED $c"; done` (must print nothing)
3. `slides/<id>.html`: one `<section id="<id>" style="background:#0d0f0e">…</section>` per file, nothing else (no html/head/style/script). Ids start with the deck slug. The progress bar has one segment per slide in THIS deck.

## Slide rules
- 1920×1080 canvas, 128 px margins. Nothing may overflow. Body text ≥ 24 px, sublabels ≥ 18 px. Split rather than shrink.
- Background near-black #0d0f0e. NEVER white or light anywhere as a background.
- No script, no `<img>`, no data: URIs, no external images. Icons are inline `<svg aria-label="…">` (decorative: `data-alt="decorative"`).
- Reveals: `class="fragment"` in document order. Animate only opacity/transform/color/background-color/border-color/filter/box-shadow, within ~1 s, no endless loops.
- 4 to 6 slides. Slide kinds from the baseline: cast (nodes), flow (step-through, one caption visible at a time), mono table card (example record, red row for a failure), "PAUSE AND THINK" quiz (answer on click), recap ("<Topic> in N lines", markup `<ol><li class="fragment"><span>1</span>text</li>…</ol>`).
- A single row of nodes is centred vertically (append `#<slide-id> .node{top:…}`), so no empty band is left.
- At most ~30 visible words per slide state; captions one sentence, key words in the accent colour.

## Facts (hard rule)
- Use ONLY facts in `{FACT_FILE}`. Nothing from memory, other repos or the web.
- Amounts and names not in the fact file are EXAMPLES: label them "(example)". Recompute every example sum.
- Open questions and gaps in the fact file are NOT facts: leave them out, or show a grey dashed "not covered here" box.
- No people's names, hours or costs on slides. {AUDIENCE_RULE: "Internal code and app names are allowed (internal deck)." or "No internal code, app or tool names (deck goes outside)."}

## Validation (run it, paste the output into the report)
Per deck: `python3 -I build-deck.py "$PWD/deck-<slug>"` prints `wrote … N slides`, and the UNDEFINED check above prints nothing.
Do NOT take screenshots or start a browser; the orchestrator renders and checks the look.

## Report
Write `{REPORT}`: per deck the slide ids with one line each, fact-file sections used, facts you wanted but left out (and why), and the pasted validation output.
