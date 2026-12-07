#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
FILM="$ROOT/xiaoyu_wolf_test_15s"
S="$ROOT/plugin/skills/lemo-animi/scripts"
PY="$(sh "$S/setup.sh" python)"
mkdir -p "$FILM/work/cells"

for spec in \
  "hero_walk_sheet.png hero_walk" \
  "hero_notice_sheet.png hero_notice" \
  "wolf_sick_headrise_sheet.png wolf_sick_headrise"
do
  read -r image prefix <<< "$spec"
  path="$FILM/src/$image"
  if [[ ! -f "$path" ]]; then
    echo "Missing required sheet: $path" >&2
    exit 2
  fi
  echo "== Check $prefix =="
  "$PY" "$S/animi.py" check "$path" --n 8 --rows 2 --cols 4 --out "$FILM/work/check_${prefix}.jpg"
  echo "== Slice $prefix =="
  "$PY" "$S/animi.py" slice "$path" "$FILM/work/cells" "$prefix" --n 8 --rows 2 --cols 4
  echo "== Anchors $prefix =="
  "$PY" "$S/animi.py" anchors "$FILM/work/cells" --prefix "$prefix" --json "$FILM/work/anchors_${prefix}.json" --preview "$FILM/work/anchors_${prefix}.jpg"
done

if [[ ! -f "$FILM/src/bg_wide.png" ]]; then
  echo "Missing required background: $FILM/src/bg_wide.png" >&2
  exit 2
fi

echo "== Timesheet lint =="
cd "$FILM"
"$PY" tools/film.py lint
echo "== Storyboard preview =="
"$PY" tools/film.py board
echo "Preview files: $FILM/work/board_p1.jpg and $FILM/work/board.mp4"
