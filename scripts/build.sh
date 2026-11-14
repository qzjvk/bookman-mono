#!/usr/bin/env bash
# Rebuild Bookman Mono Light from URW Bookman Light.
# Requires: fontforge (with python), git, python3, fonttools.
set -euo pipefail

SRC=${SRC:-/usr/share/fonts/opentype/urw-base35/URWBookman-Light.otf}
REF=${REF:-/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf}
OUT=${OUT:-./build}

mkdir -p "$OUT"
[ -d monospacifier ] || git clone https://github.com/cpitclaudel/monospacifier.git
python3 scripts/patch_monospacifier.py monospacifier/monospacifier.py

fontforge -lang=py -script monospacifier/monospacifier.py \
  --references "$REF" --inputs "$SRC" --save-to "$OUT" --copy-metrics \
  --rename "URW Bookman" "Bookman Mono"

python3 scripts/patch_font.py "$OUT"/URWBookman-Light_monospacified_for_DejaVuSansMono.ttf
echo "Done. Output in $OUT"
