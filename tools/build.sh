#!/bin/sh
# A jegyzet és a kiegészítő füzet PDF-jének elkészítése.
# használat: sh tools/build.sh
set -e
cd "$(dirname "$0")/.."
sh tools/pdf/build_collection.sh csharp-console-notes.md \
  "C# konzolos programozás" "Jegyzet és feladatgyűjtemény az első programtól a szakmai vizsgáig" "C# konzolos programozás"
echo "kész: csharp-console-notes.pdf"
sh tools/pdf/build_collection.sh csharp-console-extras.md \
  "C# konzolos programozás – Kiegészítő" "Konzolgrafika és játékok" "C# konzolos programozás – Kiegészítő"
echo "kész: csharp-console-extras.pdf"
