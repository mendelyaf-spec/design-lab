#!/usr/bin/env bash
# Put the lab kit into a project: <project>/lab/kit/ and a hub at <project>/lab/index.html (if there is none yet).
#   tools/new-lab.sh <project folder>
set -eu
here="$(cd "$(dirname "$0")/.." && pwd)"; proj="${1:?project folder}"
mkdir -p "$proj/lab/kit"
cp -r "$here/kit/." "$proj/lab/kit/"
if [ ! -f "$proj/lab/index.html" ]; then
  sed -e 's|href="palettes.css"|href="kit/palettes.css"|; s|href="lab.css"|href="kit/lab.css"|; s|src="lab.js"|src="kit/lab.js"|' \
      -e 's|href: "example.html"|href: "kit/example.html"|; s|hub: "hub.html"|hub: "./"|' "$here/kit/hub.html" > "$proj/lab/index.html"
  echo "made $proj/lab/index.html"
fi
[ -f "$proj/lab/NOTES.md" ] || printf '# Lab notes\n\nWhat this project is:\nIts centre (what holds still):\nWho it is for:\nIts layers:\nWho works on it together:\n\n## Rounds\n' > "$proj/lab/NOTES.md"
echo "kit copied to $proj/lab/kit (version $(cat "$here/LAST-UPDATE"))"
