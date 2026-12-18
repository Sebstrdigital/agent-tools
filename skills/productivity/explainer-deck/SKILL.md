---
name: explainer-deck
description: Turn a process (a money flow, a pipeline, a system) into a short series of visual HTML slide decks, mostly diagrams with little text, on a black background, as one private multi-file artifact with a series index and Series, Prev and Next links. Modes are slides (now), stills (PNG per slide) and video (later). Use it when the user asks for an explainer, a teaching deck or a deck series, or to explain how X flows in pictures.
---

# Explainer deck

The reader learns from pictures: diagrams, flows, tables, balance cards and quizzes, with about 30 words per slide at most. Every claim comes from one fact file.

## Modes

| Mode | Output |
|------|--------|
| slides | `deck.html` per deck plus a series site. This is the default. |
| stills | Also one PNG per slide (`scripts/sheet.sh`), for review or for a video later. |
| video | Not built yet. The stills are its input. Ask the owner before starting. |

## Layout

The work dir is outside the target repo, e.g. `outputs/<task>/`:

```
<work>/fact-map.md              the only fact source
<work>/series.json              series order (templates/series.example.json)
<work>/deck-<slug>/project/     deck.json, deck.css, slides/<id>.html
<work>/series-site/             build output, uploaded as one artifact
```

## Steps

Pause at each step for the owner.

1. **Fact map.** Collect the facts into `fact-map.md`, with numbered sections, an open-questions section and a "not found" section. Those two sections are not facts. Show it to the owner (an artifact page is easiest to read).
2. **Pilot deck.** Build one deck by hand: 4 to 6 slides, canvas 1920×1080, background #0d0f0e (never white), reveals with `.fragment`. Run `scripts/build-deck.py <work>/deck-<slug>`, then `scripts/check-deck.sh` and `scripts/sheet.sh`, and look at the PNGs yourself. Iterate until the owner approves it. This deck becomes **the baseline** look.
3. **Series plan.** Write the deck list and order into `series.json`. The owner approves the order.
4. **Build the series.** Builders work in parallel, one per group of decks (tmux-orchestra or subagents). Each one gets `templates/builder-common.md` with the placeholders filled in, plus its deck list. Builders never take screenshots; you do.
5. **Look check.** For each deck, `scripts/check-deck.sh <deck dir>` must print `overflow=0 light_bg=0` for every slide. Then look at the contact sheet from `scripts/sheet.sh`. Send the fixes back to the same builder.
6. **Fact review.** A separate reviewer gets `templates/review.brief.md` and must not have seen the builders' reasoning. Fix the high findings. Low findings are the owner's call. Allow at most one re-review.
7. **Ship.** Run `scripts/build-series.py <work>`, then upload all of `<work>/series-site/*` as one private multi-file artifact (publish_files, `index.html` plus `<slug>.html`). Republish to the same slug after a rebuild. Tell the owner to check that the in-artifact links work.

## Rules

- Facts come only from the fact map. Amounts not in it are labelled "(example)", and every sum is recomputed.
- Internal code names are allowed in internal decks. Strip them before anything goes outside the company, together with people, hours and costs.
- `deck.css` is a byte-exact copy of the baseline's, plus additions under `/* deck-<slug> additions */`.
- Changing the look means changing the baseline first and then rebuilding every deck, never editing one deck on its own.
