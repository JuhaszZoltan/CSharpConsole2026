#!/bin/sh
# A jegyzet és a kiegészítő füzet PDF-jének elkészítése.
# használat: sh tools/build.sh
set -e
cd "$(dirname "$0")/.."
# A PDF a CHANGELOG legfelső verziójának címkéjére hivatkozik: a letöltött jegyzethez mindig a hozzá tartozó fájl jár.
V=$(sed -n 's/^## \[\([0-9][0-9.]*\)\].*/\1/p' CHANGELOG.md | head -n 1)
LINKS="https://github.com/JuhaszZoltan/CSharpConsole2026/blob/v$V/"
sh tools/pdf/build_collection.sh csharp-console-notes.md \
  "C# konzolos programozás" "Jegyzet és feladatgyűjtemény az első programtól a szakmai vizsgáig" "C# konzolos programozás" "$LINKS"
echo "kész: csharp-console-notes.pdf"
sh tools/pdf/build_collection.sh csharp-console-extras.md \
  "C# konzolos programozás – Kiegészítő" "Konzolgrafika és játékok" "C# konzolos programozás – Kiegészítő" "$LINKS"
echo "kész: csharp-console-extras.pdf"
