#!/bin/bash
# PostToolUse on mcp__jcodemunch__index_folder: write the index stamp into the indexed repo's CLAUDE.md.
input=$(cat)
path=$(jq -r '.tool_input.path // empty' <<<"$input")
cwd=$(jq -r '.cwd // empty' <<<"$input")
[ -n "$path" ] || exit 0
path="${path/#\~/$HOME}"
case "$path" in /*) ;; *) path="$cwd/$path" ;; esac

root=$(git -C "$path" rev-parse --show-toplevel 2>/dev/null) || exit 0
md="$root/CLAUDE.md"
[ -f "$md" ] || exit 0

commit=$(git -C "$root" rev-parse --short HEAD) || exit 0
today=$(date +%F)

if grep -q '^indexed_commit:' "$md"; then
  sed -i '' -e "s/^indexed_commit:.*/indexed_commit: $commit/" -e "s/^indexed_at:.*/indexed_at: $today/" "$md"
elif ! grep -q '^## jCodeMunch' "$md"; then
  printf '\n## jCodeMunch\nindexed_commit: %s\nindexed_at: %s\n' "$commit" "$today" >> "$md"
fi
# Header without a stamp = custom block, left alone.
echo "{\"systemMessage\": \"jCodeMunch stamp: $commit in $md\"}"
