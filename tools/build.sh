#!/bin/sh
# A jegyzet PDF-jének elkészítése.
# használat: sh tools/build.sh
set -e
cd "$(dirname "$0")/.."
sh tools/pdf/build_collection.sh csharp-console-notes.md \
  "C# konzolos programozás" "Jegyzet és feladatgyűjtemény az első programtól a szakmai vizsgáig" "C# konzolos programozás"
echo "kész: csharp-console-notes.pdf"
