#!/bin/bash
# usage: check-deck.sh <deck dir>
# Renders each slide fully revealed to <deck dir>/preview-html/<id>.png and prints one line per slide:
# "OK <id> overflow=N light_bg=N" (both must be 0) or "ERR <message> ...".
set -e
D=$1; S=$(mktemp -d); T=$S/check.html
mkdir -p "$D/preview-html"
HOOK='<script>{let s=()=>document.querySelector("#deck>section.on");for(let i=0;i<60&&s()&&s().querySelector(".fragment:not(.visible)");i++)dispatchEvent(new KeyboardEvent("keydown",{key:"ArrowRight"}));let c=s(),r=c.getBoundingClientRect(),o=0,w=0;for(const e of c.querySelectorAll("*")){const b=e.getBoundingClientRect();if(b.width&&(b.right>r.right+1||b.bottom>r.bottom+1||b.left<r.left-1||b.top<r.top-1)){o++;window.__o=window.__o||(e.tagName+"."+e.className)}const m=getComputedStyle(e).backgroundColor.match(/[\d.]+/g);if(m&&(m[3]===undefined||+m[3]>0.5)&&(+m[0]+ +m[1]+ +m[2])>600)w++}document.title=(window.__err||"OK")+" "+c.id+" overflow="+o+" light_bg="+w+(window.__o?" first="+window.__o:"")}</script>'
python3 -I -c "import sys;h=open(sys.argv[1]).read();print(h.replace('<body>','<body><script>window.onerror=m=>{window.__err=\"ERR \"+m}</script>',1).replace('</body>',sys.argv[2]+'</body>',1),end='')" "$D/deck.html" "$HOOK" > $T
for id in $(python3 -I -c "import json,sys;print(' '.join(json.load(open(sys.argv[1]))['order']))" "$D/project/deck.json"); do
  C="chromium --headless --disable-gpu --user-data-dir=$S/prof --window-size=1920,1144 --virtual-time-budget=3000"
  $C --screenshot="$D/preview-html/$id.png" "file://$T#$id" 2>/dev/null >/dev/null
  $C --dump-dom "file://$T#$id" 2>/dev/null | grep -o '<title>[^<]*' | sed 's/<title>//'
done
rm -rf "$S"
