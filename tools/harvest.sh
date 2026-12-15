#!/usr/bin/env bash
# List what changed in Mendel's projects since a date, to fold into the lab (UPDATING.md).
#   tools/harvest.sh <folder holding the project clones> <YYYY-MM-DD>
set -u
root="${1:?folder holding the project clones}"; since="${2:?date, YYYY-MM-DD}"
for d in "$root"/*/; do
  [ -d "$d/.git" ] || continue
  name=$(basename "$d")
  [ "$name" = "design-lab" ] && continue
  echo "================ $name"
  git -C "$d" pull --quiet 2>/dev/null || true
  echo "-- dated sections in the notes, from $since on:"
  for f in CLAUDE.md NOTES.md HANDOFF.md notes/handoff.md notes/design-lab-second-pass.md; do
    [ -f "$d/$f" ] || continue
    grep -nE '^#+ .*20[0-9]{2}-[0-9]{2}-[0-9]{2}' "$d/$f" | while IFS= read -r line; do
      dt=$(echo "$line" | grep -oE '20[0-9]{2}-[0-9]{2}-[0-9]{2}' | head -1)
      [[ "$dt" > "$since" || "$dt" == "$since" ]] && echo "   $f:$line"
    done
  done
  echo "-- design files changed since $since:"
  git -C "$d" log --since="$since" --name-only --format='' -- 'lab/*' '*.css' 'notes/reports/*' 'notes/research_notes/*' '*RESEARCH*' 2>/dev/null | sort -u | sed 's/^/   /' | head -60
  echo "-- commits since $since:"
  git -C "$d" log --since="$since" --format='   %ad %s' --date=short | head -40
done
