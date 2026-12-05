#!/usr/bin/env bash
# Cycle 265 registered run: setsid timeout 300 ./run265.sh OUTDIR LISTDIR   (own process group; single-threaded python, ~1 min)
set -euo pipefail
OUT="$1"; LD="$2"; R="$(cd "$(dirname "$0")/../.." && pwd)"
mkdir -p "$OUT"
( cd "$LD" && sha256sum keys217.bin keys218.bin keys221a.bin keys222b.bin keys233.bin keys234.bin keys236.bin keys237.bin keys239.bin ) > "$OUT/lists_sha256.txt"
date '+start %F %T %Z' > "$OUT/time265.txt"
/usr/bin/time -v python3 "$R/tools/cycle265/val265.py" "$R" "$OUT" "$LD" > "$OUT/run265.log" 2> "$OUT/timev265.txt"
date '+end %F %T %Z' >> "$OUT/time265.txt"
