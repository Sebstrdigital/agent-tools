#!/bin/bash
# SessionStart: tell Claude whether this project's jCodeMunch index is missing or stale.
# Reads the `## jCodeMunch` / `indexed_commit:` stamp in the git root's CLAUDE.md.
root=$(git rev-parse --show-toplevel 2>/dev/null) || exit 0
md="$root/CLAUDE.md"
[ -f "$md" ] || exit 0

if ! grep -q '^## jCodeMunch' "$md"; then
  echo "jCodeMunch: $root has no index stamp in CLAUDE.md. Offer the user to index it (index_folder)."
  exit 0
fi

commit=$(grep -m1 '^indexed_commit:' "$md" | awk '{print $2}')
# Header without a stamp = custom block (e.g. submodules stamped separately): say nothing.
[ -n "$commit" ] || exit 0

if ! count=$(git -C "$root" rev-list --count "$commit..HEAD" 2>/dev/null); then
  echo "jCodeMunch: indexed_commit $commit not found in $root. Offer the user a re-index."
elif [ "$count" -gt 20 ]; then
  echo "jCodeMunch: index is $count commits behind HEAD in $root. Offer the user a re-index."
fi
exit 0
