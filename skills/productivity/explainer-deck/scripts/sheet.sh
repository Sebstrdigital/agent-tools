#!/bin/bash
# usage: sheet.sh <deck dir> [out dir]  (run check-deck.sh first)
# Contact sheet of all slides, 2 per row -> <out dir>/sheet-<deck>.png (default out dir: the deck dir).
D=$1; O=${2:-$D}; n=$(basename "$D"); ids=$(python3 -I -c "import json,sys;print(' '.join(json.load(open(sys.argv[1]))['order']))" "$D/project/deck.json")
(cd "$D/preview-html" && magick montage $(for i in $ids; do echo $i.png; done) -tile 2x -geometry 960x572+6+6 -background '#222' "$O/sheet-$n.png") && echo "$O/sheet-$n.png"
