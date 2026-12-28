#!/usr/bin/env bash
# Pasang skill HeyTalent Muse ke ~/workspace/custom-skills/
set -euo pipefail
cd "$(dirname "$0")"
DEST="${MUSE_SKILLS_DIR:-$HOME/workspace/custom-skills}"
mkdir -p "$DEST"
if [ "$#" -gt 0 ]; then LIST=("$@"); else LIST=(); for d in skills/*/; do LIST+=("$(basename "$d")"); done; fi
BACKUP="$DEST/.backup-$(date +%Y%m%d-%H%M%S)"
for s in "${LIST[@]}"; do
  [ -d "skills/$s" ] || { echo "lewati, tidak ada: $s"; continue; }
  if [ -e "$DEST/$s" ]; then mkdir -p "$BACKUP"; cp -R "$DEST/$s" "$BACKUP/"; rm -rf "$DEST/$s"; fi
  cp -R "skills/$s" "$DEST/$s"
  echo "terpasang: $s"
done
echo "Selesai. Skill lama (bila ada) dicadangkan di $BACKUP"
