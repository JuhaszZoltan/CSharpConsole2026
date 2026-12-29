#!/bin/sh
# A kiadás letölthető fájljai a release mappába: a két PDF és a feladatok fájljai egy zipben.
# használat: sh tools/release.sh 1.0.0
# A zip a legutóbbi commit data, given-programs és samples mappájából készül (git archive).
set -e
cd "$(dirname "$0")/.."
V="$1"
if [ -z "$V" ]; then echo "használat: sh tools/release.sh <verzió, például 1.0.0>"; exit 1; fi
if ! grep -q "^## \[$V\]" CHANGELOG.md; then echo "A CHANGELOG.md-ben nincs ilyen verzió: $V"; exit 1; fi
sh tools/build.sh
mkdir -p release
cp csharp-console-notes.pdf "release/CSharpConsoleNotes2026ByJZv$V.pdf"
cp csharp-console-extras.pdf "release/CSharpConsoleExtras2026ByJZv$V.pdf"
git archive --format=zip -o "release/CSharpConsoleFiles2026ByJZv$V.zip" HEAD data given-programs samples
ls -l release
