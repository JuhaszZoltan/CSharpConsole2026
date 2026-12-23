# C# konzolos programozás

Jegyzet és feladatgyűjtemény a C# nyelv alapjaitól a szakmai vizsga konzolos programozási feladatáig. Azoknak szól, akik programoztak már valamilyen nyelven, de C#-ot még nem láttak: az első fejezetek újra elővesznek minden alapot, a jegyzet közepe az adatfájlok feldolgozásáról és a LINQ-ról szól, a vége az objektumorientált programozásról és a vizsgáról.

**Verzió:** [0.17](https://github.com/JuhaszZoltan/CSharpConsole2026/releases/tag/v0.17) (lásd [CHANGELOG.md](CHANGELOG.md)) · **Licenc:** [CC BY-NC-SA 4.0](LICENSE)

Legfrissebb verzió: https://github.com/JuhaszZoltan/CSharpConsole2026/releases/latest

## Jegyzet

[csharp-console-notes.md](csharp-console-notes.md)

| Fejezet | Téma | Állapot |
|---|---|---|
| 01 | Első programok C#-ban: projekt, kiírás, bekérés, típusok, számolás | lektorálásra vár |
| 02 | Elágazások és ciklusok; hibakeresés lépésenként | lektorálásra vár |
| 03 | Tömb, lista, érték- és referenciatípus | lektorálásra vár |
| 04 | Szövegek | lektorálásra vár |
| 05 | Metódusok | lektorálásra vár |
| 06 | Programozási tételek ciklussal | lektorálásra vár |
| 07 | Saját típus: osztály és objektum | lektorálásra vár |
| 08 | Fájlkezelés: adatok beolvasása és mentése | lektorálásra vár |
| 09 | LINQ 1.: lambda, megszámlálás, összegzés, szélsőérték | lektorálásra vár |
| 10 | LINQ 2.: eldöntés, kiválasztás, keresés | lektorálásra vár |
| 11 | LINQ 3.: kiválogatás, leképezés, rendezés | lektorálásra vár |
| 12 | LINQ 4.: csoportosítás és szótár | lektorálásra vár |
| 13 | LINQ 5.: vizsgaszintű feladatsorok | lektorálásra vár |
| 14 | Osztályok mélyebben: egységbe zárás, statikus tagok | lektorálásra vár |
| 15 | Öröklődés, polimorfizmus, interfész | lektorálásra vár |
| 16 | Kivételkezelés és tesztelhető kód | lektorálásra vár |
| 17 | Vizsgafelkészítés | lektorálásra vár |
| Extra A | Konzolgrafika és játékok | lektorálásra vár |

A célokat és az alapelveket (tiszta kód és elnevezés, miért .NET 10, miért modern C#, felkészítés a tesztelésre) a jegyzet elején „A jegyzetről: célok és elvek” rész foglalja össze.

A fejezetek fejlécében a **Törzsfeladatok** sor mutatja, mely feladatok kellenek feltétlenül a továbbhaladáshoz. A fejezetek végén összefoglalás, „Mit ír ki?” kérdések, egy módosítandó kapott program és gyakorló feladatok állnak (a 17. fejezet végén ellenőrzőlista és villámkérdések). A 13. fejezetben két, a 17.-ben három teljes, pontozott feladatsor van. A feladatokhoz nincs mintamegoldás: a leírás, a minta kimenet és az **Ellenőrizd** táblázat együtt megmutatja, mikor jó a program.

## Mappaszerkezet

```text
CSharpConsole2026/
├── csharp-console-notes.md   a jegyzet (a forrás, ebből készül a PDF)
├── data/                     adatfájlok (UTF-8, kitalált adatok)
│   └── README.md             melyik fájl melyik feladathoz kell, és mit tesztelnek a sorai
├── given-programs/           a fejezetvégi „Kapott program” feladatok kiinduló programjai
│   └── README.md             melyik fájl melyik fejezethez és adatfájlhoz tartozik
├── img/                      az iskolák címere a borítóhoz
├── tools/
│   ├── build.sh              a PDF újraépítése egy lépésben
│   ├── gen_data_08_13.py     a 08–12. fejezet adatfájljainak előállítása rögzített seeddel
│   ├── gen_data_13_17.py     a 13., a 16. és a 17. fejezet adatfájljainak előállítása rögzített seeddel
│   └── pdf/
│       ├── build_collection.sh       Markdown → HTML (pandoc) → PDF (Chromium)
│       ├── collection_preprocess.py  PDF-előkészítés: fedőlap, oldaltörések, összetartozó blokkok
│       ├── build_pdf.js              HTML → PDF Playwrighttal, lábléccel
│       ├── test_sheet.css            alapstílus
│       ├── task_collection.css       fedőlap, dobozok, tördelés
│       └── notes.css                 a jegyzet saját kiegészítései
├── CHANGELOG.md
├── LICENSE                   CC BY-NC-SA 4.0, teljes szöveg
└── README.md
```

A `<!-- pdf-… -->` megjegyzések csak a PDF-építést vezérlik, a Markdown nézetben nem látszanak. A minta kimenetekben a `«…»` jelek közötti részt a felhasználó gépeli be.

## A feladatok kipróbálása

Kell hozzá a [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) és a Visual Studio (a *.NET desktop development* munkaterheléssel) vagy más C#-szerkesztő. Külön telepítendő csomag (NuGet package) egyik feladathoz sem kell; a 16.6 feladat xUnit-tesztjei a Visual Studio *xUnit Test Project* sablonjával készülnek.

Minden feladat új konzolos projekt (*Console App*, .NET 10). Ahol a feladat adatfájlt olvas, a fájlt a `data` mappából a saját projekted `data` mappájába kell másolnod; a 8.1 feladat lépésről lépésre megmutatja, hogyan.

## A PDF elkészítése

Kell hozzá: Python 3, [pandoc](https://pandoc.org/), Node.js és [Playwright](https://playwright.dev/) (Chromiummal), valamint az [Inter](https://rsms.me/inter/) betűtípus.

```sh
sh tools/build.sh
```

Az eredmény a `csharp-console-notes.pdf`, amelyet a `.gitignore` kihagy a repóból.

Az adatfájlok újra előállíthatók: `python tools/gen_data_08_13.py` és `python tools/gen_data_13_17.py` (a repó gyökeréből futtatva, csak a standard library kell hozzá).

## Verziószámozás

A verziószám a [Semantic Versioning](https://semver.org/lang/hu/) szerkezetét követi (MAJOR.MINOR.PATCH), egy jegyzetre alkalmazva:

- **MAJOR:** az 1.0 akkor jelenik meg, amikor mind a tizenhét fejezet elkészült és lektorált. Utána akkor nő, ha a jegyzet felépítése alapjaiban változik (például a fejezetek sorrendje vagy beosztása).
- **MINOR:** az elkészült fejezetek száma (a 0.17-ben mind a 17 fejezet kész). Új feladat vagy a feladatok számozását megváltoztató átrendezés esetén, új fejezet nélkül, a PATCH nő.
- **PATCH:** javítás, pontosítás, tördelés, a meglévő feladatok módszerének igazítása, új feladat vagy átszámozás, új fejezet nélkül.

A változások részletei a [CHANGELOG.md](CHANGELOG.md) fájlban vannak.

## Közreműködők

Összeállította: [Juhász Zoltán](https://www.linkedin.com/in/juhaszzoltan/). A 14. fejezet, valamint az 1–8., a 11–13. és a 16. fejezet egyes feladatai, továbbá az Extra A fejezet A.1–A.5 feladata (a fejezet elején, a **Forrás** sorban felsorolva) **Molnár Judit Zita** feladatai és gyűjtései alapján készültek.

Készült a [BMSZC Verebélÿ László Technikum](https://www.verebelyszki.hu/) | [NMSZC Szent-Györgyi Albert Technikum](https://szentgyorgyi-nmszc.hu/) számára.

## Licenc

[Creative Commons Nevezd meg! – Ne add el! – Így add tovább! 4.0 Nemzetközi](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.hu) (CC BY-NC-SA 4.0). Szabadon felhasználható és átdolgozható nem kereskedelmi célra, a szerzők megnevezésével, és az átdolgozás is csak ugyanezzel a licenccel adható tovább. A teljes szöveg a [LICENSE](LICENSE) fájlban van.
