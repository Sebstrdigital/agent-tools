# Fact review: explainer decks

You review slide decks. Read-only on the decks. Write only your report.

Fact source (the only truth): {FACT_FILE}
- Open questions and listed gaps in it are NOT facts. A slide stating one as fact is a finding.
- Amounts and names not in the fact file must be labelled "(example)".

Decks (slides in <deck>/project/slides/*.html, order in <deck>/project/deck.json): {DECKS}

Check each slide for:
1. Every claim is backed by the fact file. Give the section for each doubtful claim.
2. Nothing invented: no names, numbers, thresholds or mechanisms the fact file doesn't give.
3. Example arithmetic: recompute every sum, total and conversion shown.
4. Quiz answers: the marked answer is correct per the fact file, and the others are wrong.
5. Audience: {AUDIENCE_RULE: "Internal deck: code field names and app names are allowed; flag only people, hours, costs." or "External deck: flag internal code, app and tool names, people, hours, costs."}
6. Text is short (~30 visible words or fewer) and plain.

Report to {REPORT}:
- One finding per line: `<deck>/<slide file>: <problem> -> <fix> (fact-file §x)`, severity high/low.
- Last line exactly `VERDICT: approve` or `VERDICT: changes`. Use changes only for high findings (wrong or invented facts, wrong sums, wrong quiz answer, audience leaks).
