#!/usr/bin/env python3
# Assemble a Slides-format project folder into one self-contained HTML deck.
import json, sys
from pathlib import Path

root = Path(sys.argv[1])
proj = root / "project"
deck = json.loads((proj / "deck.json").read_text())
css = (proj / "deck.css").read_text()
slides = "\n".join((proj / "slides" / f"{i}.html").read_text().strip() for i in deck["order"])
# Series nav: if ../series.json lists this deck, link index.html and the prev/next deck (<slug>.html, same artifact).
nav = ""
sp = root.parent / "series.json"
slug = root.name.removeprefix("deck-")
if sp.exists():
    order = [d[0] for d in json.loads(sp.read_text())["decks"]]
    if slug in order:
        k = order.index(slug)
        nav = '<a class="nl" href="index.html" aria-label="Series index">&#8962;<span class="w">&nbsp;Series</span></a>'
        if k > 0: nav += f'<a class="nl" href="{order[k-1]}.html" aria-label="Previous deck">&lsaquo;<span class="w">&nbsp;Prev deck</span></a>'
        if k < len(order) - 1: nav += f'<a class="nl" href="{order[k+1]}.html" aria-label="Next deck"><span class="w">Next deck&nbsp;</span>&rsaquo;</a>'
fonts = "\n".join(f'<link rel="stylesheet" href="{f["href"]}">' for f in deck["faces"].values())

page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{deck["title"]}</title>
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
{fonts}
<style>
html,body{{margin:0;height:100%;background:#0d0f0e;color:#fafafa;overflow:hidden;font-family:Inter,Arial,sans-serif}}
#stage{{position:fixed;inset:0 0 64px 0;overflow:hidden;cursor:pointer}}
#deck{{width:1920px;height:1080px;position:absolute;left:50%;top:50%;transform-origin:center}}
#deck>section{{position:absolute;inset:0;display:none}}
#deck>section.on{{display:block}}
#bar{{position:fixed;left:0;right:0;bottom:0;height:64px;display:flex;align-items:center;justify-content:center;gap:12px;border-top:1px solid #232625}}
#bar button{{min-width:44px;min-height:44px;padding:0 14px;background:#171918;color:#fafafa;border:1px solid #323433;border-radius:10px;font:600 16px Inter,Arial,sans-serif;cursor:pointer}}
#bar button:hover{{border-color:#3ee6a0}}
#bar button:focus-visible{{outline:3px solid #3ee6a0;outline-offset:2px}}
#bar .nl{{min-height:44px;display:inline-flex;align-items:center;padding:0 14px;color:#afb3b1;text-decoration:none;border:1px solid #232625;border-radius:10px;font:500 15px Inter,Arial,sans-serif}}
#bar .nl:hover,#bar .nl:focus-visible{{color:#fafafa;border-color:#3ee6a0;outline:none}}
@media (max-width:700px){{#bar{{gap:6px}} #bar .w,#full{{display:none}} #count{{min-width:56px}}}}
#bar .nl{{white-space:nowrap}}
#count{{min-width:84px;text-align:center;font:500 15px Inter,Arial,sans-serif;color:#afb3b1}}
{css}
</style>
</head>
<body>
<div id="stage"><div id="deck">
{slides}
</div></div>
<nav id="bar" aria-label="Slide controls">
{nav}
<button id="prev" aria-label="Previous step">&larr;</button>
<span id="count" aria-live="polite"></span>
<button id="next" aria-label="Next step">&rarr;</button>
<button id="full" aria-label="Full screen">Full screen</button>
</nav>
<script>
{{
const deck = document.getElementById('deck');
const slides = [...deck.children];
const frags = s => [...s.querySelectorAll('.fragment')];
let cur = 0;

function fit() {{
  const st = document.getElementById('stage').getBoundingClientRect();
  deck.style.transform = 'translate(-50%,-50%) scale(' + Math.min(st.width / 1920, st.height / 1080) + ')';
}}
// Show slide i with the first n fragments visible (n = -1: all).
function show(i, n) {{
  cur = i;
  slides.forEach((s, k) => s.classList.toggle('on', k === i));
  const f = frags(slides[i]);
  if (n < 0) n = f.length;
  f.forEach((e, k) => {{ e.classList.toggle('visible', k < n); e.classList.toggle('current-fragment', k === n - 1); }});
  document.getElementById('count').textContent = (i + 1) + ' / ' + slides.length;
  history.replaceState(null, '', '#' + slides[i].id);
}}
function shown() {{ return frags(slides[cur]).filter(e => e.classList.contains('visible')).length; }}
function next() {{
  const n = shown(), f = frags(slides[cur]);
  if (n < f.length) show(cur, n + 1);
  else if (cur < slides.length - 1) show(cur + 1, 0);
}}
function prev() {{
  const n = shown();
  if (n > 0) show(cur, n - 1);
  else if (cur > 0) show(cur - 1, -1);
}}
document.getElementById('stage').addEventListener('click', next);
document.getElementById('next').addEventListener('click', next);
document.getElementById('prev').addEventListener('click', prev);
document.getElementById('full').addEventListener('click', () => {{
  const p = document.fullscreenElement ? document.exitFullscreen() : document.documentElement.requestFullscreen();
  if (p) p.catch(() => {{}});
}});
addEventListener('keydown', e => {{
  if (['ArrowRight', ' ', 'PageDown', 'Enter'].includes(e.key) && e.target.tagName !== 'BUTTON') {{ e.preventDefault(); next(); }}
  else if (['ArrowLeft', 'PageUp'].includes(e.key)) {{ e.preventDefault(); prev(); }}
  else if (e.key === 'Home') show(0, 0);
  else if (e.key === 'End') show(slides.length - 1, -1);
}});
addEventListener('resize', fit);
const start = slides.findIndex(s => '#' + s.id === location.hash);
show(Math.max(0, start), 0);
fit();
}}
</script>
</body>
</html>
"""
(root / "deck.html").write_text(page)
print("wrote", root / "deck.html", len(page), "bytes,", len(deck["order"]), "slides")
