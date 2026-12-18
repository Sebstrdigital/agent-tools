#!/usr/bin/env python3
# usage: build-series.py [work dir]. Builds every deck in series.json plus an index page into series-site/, ready for one multi-file artifact.
import html, json, shutil, subprocess, sys
from pathlib import Path

here = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()  # work dir: series.json + deck-<slug>/
build = Path(__file__).resolve().parent / "build-deck.py"
s = json.loads((here / "series.json").read_text())
out = here / "series-site"
out.mkdir(exist_ok=True)
for slug, _, _ in s["decks"]:
    subprocess.run([sys.executable, "-I", str(build), str(here / f"deck-{slug}")], check=True)
    shutil.copy(here / f"deck-{slug}" / "deck.html", out / f"{slug}.html")
items = "\n".join(
    f'<li><a href="{slug}.html"><span class="n">{i:02d}</span><span class="t">{html.escape(t)}</span><span class="s">{html.escape(sub)}</span></a></li>'
    for i, (slug, t, sub) in enumerate(s["decks"], 1))
(out / "index.html").write_text(f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(s["title"])} · Series index</title>
<style>
html,body{{margin:0;background:#0d0f0e;color:#e8ebe9;font:16px/1.4 system-ui,sans-serif}}
main{{max-width:760px;margin:0 auto;padding:48px 20px}}
h1{{font-size:28px;margin:0 0 6px}} p{{color:#9aa39e;margin:0 0 28px}}
ol{{list-style:none;margin:0;padding:0;display:grid;gap:8px}}
a{{display:grid;grid-template-columns:44px 1fr;column-gap:12px;padding:14px 16px;border:1px solid #232825;border-radius:10px;color:inherit;text-decoration:none;background:#141715}}
a:hover,a:focus-visible{{border-color:#3ee6a0;outline:none}}
.n{{grid-row:span 2;font-weight:700;color:#3ee6a0;font-size:20px;align-self:center}}
.t{{font-weight:600}} .s{{color:#9aa39e;font-size:14px}}
</style></head><body><main>
<h1>{html.escape(s["title"])}</h1>
<p>{html.escape(s["intro"])}</p>
<ol>
{items}
</ol>
</main></body></html>''')
print("series site:", out, len(s["decks"]), "decks")
