# C# konzolos programozás

Jegyzet és feladatgyűjtemény a C# nyelv alapjaitól a szakmai vizsga konzolos programozási feladatáig. Azoknak szól, akik programoztak már valamilyen nyelven, de C#-ot még nem láttak: az első fejezetek újra elővesznek minden alapot, utána jönnek a programozási tételek, az osztályok és az adatfájlok, a lekérdezések (LINQ), az objektumorientált programozás (egységbe zárás, öröklődés, polimorfizmus), a tesztelhető kód és az adatbázis, az algoritmusok és az adatszerkezetek, végül a vizsgafelkészítés.

**Verzió:** [0.17](https://github.com/JuhaszZoltan/CSharpConsole2026/releases/tag/v0.17) (lásd [CHANGELOG.md](CHANGELOG.md)) · **Licenc:** [CC BY-NC-SA 4.0](LICENSE)

Legfrissebb verzió: https://github.com/JuhaszZoltan/CSharpConsole2026/releases/latest

A kiadás oldaláról három fájl tölthető le (a név végén a verziószám áll):

- `CSharpConsoleNotes2026ByJZv….pdf`: a jegyzet;
- `CSharpConsoleExtras2026ByJZv….pdf`: a kiegészítő füzet (konzolgrafika és játékok);
- `CSharpConsoleFiles2026ByJZv….zip`: a feladatok fájljai, vagyis a `data` és a `given-programs` mappa.

> **Ez a munkaág (`revision`) a következő kiadást készíti elő.** A fejezetek új rendben állnak (29 fejezet), mind elkészült; a kiadás előtti utolsó ellenőrzés tart. A kiadott változat a `main` ágon és a kiadások között található.

## Jegyzet

[csharp-console-notes.md](csharp-console-notes.md)

| Rész | Fejezet | Téma | Állapot |
|---|---|---|---|
| I. Alapok | 01 | Első programok C#-ban: projekt, kiírás, bekérés, típusok, számolás | lektorálásra&nbsp;vár |
|  | 02 | Elágazások és ciklusok; hibakeresés lépésenként | lektorálásra&nbsp;vár |
|  | 03 | Tömb, lista, szótár, érték- és referenciatípus | lektorálásra&nbsp;vár |
|  | 04 | Szövegek | lektorálásra&nbsp;vár |
|  | 05 | Metódusok | lektorálásra&nbsp;vár |
| II. Algoritmusok ciklussal | 06 | Programozási tételek 1.: egy sorozat | lektorálásra&nbsp;vár |
|  | 07 | Programozási tételek 2.: több sorozat, rendezés; ugróutasítások | lektorálásra&nbsp;vár |
| III. Objektumok és adatfájlok | 08 | Saját típus: osztály és objektum | lektorálásra&nbsp;vár |
|  | 09 | Fájlkezelés: adatok beolvasása és mentése | lektorálásra&nbsp;vár |
|  | 10 | Kivételkezelés | lektorálásra&nbsp;vár |
|  | 11 | Érték- és referenciatípus: osztály és struktúra, egyenlőség, rekord, felsorolás | lektorálásra&nbsp;vár |
| IV. Lekérdezések (LINQ) | 12 | Sorozatból érték: lambda, megszámlálás, összegzés, szélsőérték | lektorálásra&nbsp;vár |
|  | 13 | Sorozatból egy elem: eldöntés, kiválasztás, keresés | lektorálásra&nbsp;vár |
|  | 14 | Sorozatból sorozat: kiválogatás, leképezés, rendezés | lektorálásra&nbsp;vár |
|  | 15 | Több sorozatból egy: halmazműveletek | lektorálásra&nbsp;vár |
|  | 16 | Sorozatból csoportok: csoportosítás és szótár | lektorálásra&nbsp;vár |
|  | 17 | Vizsgaszintű feladatsorok | lektorálásra&nbsp;vár |
| V. Objektumorientált programozás | 18 | Egységbe zárás: az objektum vigyáz az adataira | lektorálásra&nbsp;vár |
|  | 19 | Egységbe zárás: konstruktorok, számított értékek, együttműködő objektumok | lektorálásra&nbsp;vár |
|  | 20 | Statikus tagok és osztályok | lektorálásra&nbsp;vár |
|  | 21 | Öröklődés: ősosztály és leszármazott | lektorálásra&nbsp;vár |
|  | 22 | Öröklődés: felülírás, az ős metódusának kiegészítése | lektorálásra&nbsp;vár |
|  | 23 | Polimorfizmus: egy lista, sokféle objektum | lektorálásra&nbsp;vár |
|  | 24 | Interfész: polimorfizmus közös ős nélkül | lektorálásra&nbsp;vár |
| VI. Nagyobb programok | 25 | Tesztelhető kód, több projekt | lektorálásra&nbsp;vár |
|  | 26 | Adatbázis-kezelés (SQLite) | lektorálásra&nbsp;vár |
| VII. Algoritmusok és adatszerkezetek | 27 | Futásidő, keresés, rendezés, rekurzió | lektorálásra&nbsp;vár |
|  | 28 | Adatszerkezetek | lektorálásra&nbsp;vár |
| VIII. Vizsga | 29 | Vizsgafelkészítés | lektorálásra&nbsp;vár |

**Rövid út a vizsgáig.** A 29. fejezet vizsgaszintű feladatsorai a 01–06., a 08–09., a 12–14. és a 16–17. fejezet törzsfeladataira építenek. Ha kevés az idő, ezekkel kezdd; a többi fejezet ezt mélyíti el, és a szakma többi részére készít fel.

A szorgalmi feladatok (konzolgrafika és játékok) külön füzetben vannak: [csharp-console-extras.md](csharp-console-extras.md).

A célokat és az alapelveket (tiszta kód és elnevezés, miért .NET 10, miért modern C#, felkészítés a tesztelésre) a jegyzet elején „A jegyzetről: célok és elvek” rész foglalja össze.

A fejezetek fejlécében a **Törzsfeladatok** sor mutatja, mely feladatok kellenek feltétlenül a továbbhaladáshoz. A fejezetek végén összefoglalás, „Mit ír ki?” kérdések, egy módosítandó kapott program és gyakorló feladatok állnak (a 29. fejezet végén villámkérdések). A 17. fejezetben két, a 29.-ben három teljes, pontozott feladatsor van. A jegyzet végén fogalomtár áll: a fontosabb fogalmak betűrendben, magyarul és angolul, azzal a feladattal, ahol először előkerülnek. A feladatokhoz nincs mintamegoldás: a leírás, a minta kimenet és az **Ellenőrizd** táblázat együtt megmutatja, mikor jó a program.

## Mappaszerkezet

```text
CSharpConsole2026/
├── csharp-console-notes.md   a jegyzet (a forrás, ebből készül a PDF)
├── csharp-console-extras.md  a kiegészítő füzet: konzolgrafika és játékok (szorgalmi)
├── data/                     adatfájlok (UTF-8, kitalált adatok)
│   └── README.md             melyik fájl melyik feladathoz kell, és mit tesztelnek a sorai
├── given-programs/           a fejezetvégi „Kapott program” feladatok kiinduló programjai
│   └── README.md             melyik fájl melyik fejezethez és adatfájlhoz tartozik
├── img/                      az iskolák címere a borítóhoz és a jegyzet ábrái (fig-….svg)
├── tools/
│   ├── build.sh              a két PDF újraépítése egy lépésben
│   ├── release.sh            a kiadás három letölthető fájlja a release mappába (két PDF, egy zip)
│   ├── gen_data_1.py         a 09., a 12–14. és a 16. fejezet adatfájljainak előállítása rögzített seeddel
│   ├── gen_data_2.py         a 10., a 17., a 25. és a 29. fejezet adatfájljainak előállítása rögzített seeddel
│   ├── conshot.py            minta kimenet rögzítése egy program tényleges futásából, a színekkel együtt
│   ├── check_refs.py         ellenőrzés: minden fejezet- és feladathivatkozás létezőre mutat-e
│   ├── check_order.py        ellenőrzés: egy nyelvi eszköz csak a tanítása után szerepel-e
│   ├── notes_model.py        a két ellenőrző közös alapja
│   └── pdf/
│       ├── build_collection.sh       Markdown → HTML (pandoc) → PDF (Chromium)
│       ├── collection_preprocess.py  PDF-előkészítés: fedőlap, oldaltörések, összetartozó blokkok, színes minták
│       ├── build_pdf.js              HTML → PDF Playwrighttal, lábléccel
│       ├── page_breaks.js            oldaltörések: a hosszú kód és kimenet csak logikai határon törik
│       ├── test_sheet.css            alapstílus
│       ├── task_collection.css       fedőlap, dobozok, tördelés
│       └── notes.css                 a jegyzet saját kiegészítései
├── CHANGELOG.md
├── LICENSE                   CC BY-NC-SA 4.0, teljes szöveg
└── README.md
```

A `<!-- pdf-… -->` megjegyzések csak a PDF-építést vezérlik, a Markdown nézetben nem látszanak. A `<!-- színek: … -->` megjegyzés az utána álló minta kimenet színeit adja meg a PDF-hez (a program tényleges futásából rögzítve). A minta kimenetekben a `«…»` jelek közötti részt a felhasználó gépeli be.

## A feladatok kipróbálása

Kell hozzá a [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) és a Visual Studio (a *.NET desktop development* munkaterheléssel) vagy más C#-szerkesztő. Külön telepítendő csomag (NuGet package) egyik feladathoz sem kell; a 25.3 feladat xUnit-tesztjei a Visual Studio *xUnit Test Project* sablonjával készülnek.

Minden feladat új konzolos projekt (*Console App*, .NET 10). Ahol a feladat adatfájlt olvas, a fájlt a `data` mappából a saját projekted `data` mappájába kell másolnod; a 9.1 feladat lépésről lépésre megmutatja, hogyan.

## A PDF elkészítése

Kell hozzá: Python 3, [pandoc](https://pandoc.org/), Node.js és [Playwright](https://playwright.dev/) (Chromiummal), valamint az [Inter](https://rsms.me/inter/) betűtípus.

```sh
sh tools/build.sh
```

Az eredmény a `csharp-console-notes.pdf` és a `csharp-console-extras.pdf`; a `.gitignore` mindkettőt kihagyja a repóból.

Az adatfájlok újra előállíthatók: `python tools/gen_data_1.py` és `python tools/gen_data_2.py` (a repó gyökeréből futtatva, csak a standard library kell hozzá).

A jegyzet ellenőrzése: `python tools/check_refs.py csharp-console-notes.md` (hivatkozások) és `python tools/check_order.py csharp-console-notes.md` (eszköz csak a tanítása után). A `tools/conshot.py` a [pyte](https://pypi.org/project/pyte/) csomagot használja, és Linuxon vagy macOS-en fut.

## Verziószámozás

A verziószám a [Semantic Versioning](https://semver.org/lang/hu/) szerkezetét követi (MAJOR.MINOR.PATCH), egy jegyzetre alkalmazva:

- **MAJOR:** az 1.0 akkor jelenik meg, amikor mind a huszonkilenc fejezet elkészült és lektorált. Utána akkor nő, ha a jegyzet felépítése alapjaiban változik (például a fejezetek sorrendje vagy beosztása).
- **MINOR:** az 1.0 előtt az elkészült fejezetek számát mutatta (a 0.17-ben az akkori 17 fejezet volt kész). Az 1.0 óta akkor nő, ha a jegyzet új fejezettel vagy függelékkel bővül. Új feladat vagy a feladatok számozását megváltoztató átrendezés esetén, új fejezet nélkül, a PATCH nő.
- **PATCH:** javítás, pontosítás, tördelés, a meglévő feladatok módszerének igazítása, új feladat vagy átszámozás, új fejezet nélkül.

A változások részletei a [CHANGELOG.md](CHANGELOG.md) fájlban vannak.

## Közreműködők

Összeállította: [Juhász Zoltán](https://www.linkedin.com/in/juhaszzoltan/). Ahol egy feladat más szerző feladatából indult ki, azt a fejezet jelzi.

Készült a [BMSZC Verebélÿ László Technikum](https://www.verebelyszki.hu/) | [NMSZC Szent-Györgyi Albert Technikum](https://szentgyorgyi-nmszc.hu/) számára.

## Licenc

[Creative Commons Nevezd meg! – Ne add el! – Így add tovább! 4.0 Nemzetközi](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.hu) (CC BY-NC-SA 4.0). Szabadon felhasználható és átdolgozható nem kereskedelmi célra, a szerzők megnevezésével, és az átdolgozás is csak ugyanezzel a licenccel adható tovább. A teljes szöveg a [LICENSE](LICENSE) fájlban van.
