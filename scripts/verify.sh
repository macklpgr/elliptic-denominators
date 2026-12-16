#!/bin/sh
# Build outside the release tree. Never replace the reference PDF.
set -eu
cd "$(dirname "$0")/.."
export SOURCE_DATE_EPOCH=1797379200 FORCE_SOURCE_DATE=1 TZ=UTC
python3 -B checks/check.py
python3 -B - <<'PY'
from hashlib import sha256
from pathlib import Path
for entry in Path('SHA256SUMS').read_text().splitlines():
    digest, name = entry.split('  ',1)
    if sha256(Path(name).read_bytes()).hexdigest()!=digest:
        raise SystemExit("Checksum mismatch for "+name)
print("Manifest verified")
PY
build=$(mktemp -d)
trap 'rm -rf "$build"' EXIT
cd paper
for run in 1 2 3; do
    pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error -output-directory="$build" main.tex >"$build/out" || { tail -30 "$build/out"; exit 1; }
done
if grep -E 'Warning|Overfull|Undefined control sequence' "$build/out"; then exit 1; fi
if cmp -s "$build/main.pdf" main.pdf; then
    echo 'Exact PDF match'
elif command -v pdftotext >/dev/null 2>&1; then
    pdftotext -layout "$build/main.pdf" "$build/rebuilt.txt"
    pdftotext -layout main.pdf "$build/original.txt"
    cmp "$build/original.txt" "$build/rebuilt.txt"
    echo 'PDF bytes differ. Extracted text and page breaks match.'
else
    echo 'PDF bytes differ. Install pdftotext to compare page text.' >&2
    exit 1
fi
