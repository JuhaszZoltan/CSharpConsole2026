# C# konzolos programozás

Jegyzet és feladatgyűjtemény a C# nyelv alapjaitól a szakmai vizsga konzolos programozási feladatáig. Azoknak szól, akik programoztak már valamilyen nyelven, de C#-ot még nem láttak: az első fejezetek újra elővesznek minden alapot, utána jönnek a programozási tételek, az osztályok és az adatfájlok, a lekérdezések (LINQ), az öröklődés, a tesztelhető kód és az adatbázis, az algoritmusok és az adatszerkezetek, végül a vizsgafelkészítés.

**Verzió:** [0.17](https://github.com/JuhaszZoltan/CSharpConsole2026/releases/tag/v0.17) (lásd [CHANGELOG.md](CHANGELOG.md)) · **Licenc:** [CC BY-NC-SA 4.0](LICENSE)

Legfrissebb verzió: https://github.com/JuhaszZoltan/CSharpConsole2026/releases/latest

> **Ez a munkaág (`revision`) a következő kiadást készíti elő.** A fejezetek új rendben állnak (23 fejezet), több fejezet átdolgozás alatt van vagy még készül. A kiadott változat a `main` ágon és a kiadások között található.

## Jegyzet

[csharp-console-notes.md](csharp-console-notes.md)

| Rész | Fejezet | Téma | Állapot |
|---|---|---|---|
| I. Alapok | 01 | Első programok C#-ban: projekt, kiírás, bekérés, típusok, számolás | lektorálásra&nbsp;vár |
|  | 02 | Elágazások és ciklusok; hibakeresés lépésenként | lektorálásra&nbsp;vár |
|  | 03 | Tömb, lista, érték- és referenciatípus | lektorálásra&nbsp;vár |
|  | 04 | Szövegek | lektorálásra&nbsp;vár |
|  | 05 | Metódusok | lektorálásra&nbsp;vár |
| II. Algoritmusok ciklussal | 06 | Programozási tételek 1.: egy sorozat | lektorálásra&nbsp;vár |
|  | 07 | Programozási tételek 2.: több sorozat, rendezés; ugróutasítások | lektorálásra&nbsp;vár |
| III. Objektumok és adatfájlok | 08 | Saját típus: osztály és objektum | átdolgozás&nbsp;alatt |
|  | 09 | Fájlkezelés: adatok beolvasása és mentése | átdolgozás&nbsp;alatt |
|  | 10 | Kivételkezelés | átdolgozás&nbsp;alatt |
|  | 11 | Osztályok mélyebben: egységbe zárás, statikus tagok, felsorolás | átdolgozás&nbsp;alatt |
| IV. Lekérdezések | 12 | LINQ 1.: lambda, megszámlálás, összegzés, szélsőérték | átdolgozás&nbsp;alatt |
|  | 13 | LINQ 2.: eldöntés, kiválasztás, keresés | átdolgozás&nbsp;alatt |
|  | 14 | LINQ 3.: kiválogatás, leképezés, rendezés | átdolgozás&nbsp;alatt |
|  | 15 | LINQ 4.: csoportosítás és szótár | átdolgozás&nbsp;alatt |
|  | 16 | LINQ 5.: vizsgaszintű feladatsorok | átdolgozás&nbsp;alatt |
| V. Öröklődés | 17 | Öröklődés és polimorfizmus | átdolgozás&nbsp;alatt |
|  | 18 | Interfész | átdolgozás&nbsp;alatt |
| VI. Nagyobb programok | 19 | Tesztelhető kód, több projekt | átdolgozás&nbsp;alatt |
|  | 20 | Adatbázis-kezelés (SQLite) | készül |
| VII. Algoritmusok és adatszerkezetek | 21 | Futásidő, keresés, rendezés, rekurzió | készül |
|  | 22 | Adatszerkezetek | készül |
| VIII. Vizsga | 23 | Vizsgafelkészítés | átdolgozás&nbsp;alatt |

A szorgalmi feladatok (konzolgrafika és játékok) külön füzetben vannak: [csharp-console-extras.md](csharp-console-extras.md).

A célokat és az alapelveket (tiszta kód és elnevezés, miért .NET 10, miért modern C#, felkészítés a tesztelésre) a jegyzet elején „A jegyzetről: célok és elvek” rész foglalja össze.

A fejezetek fejlécében a **Törzsfeladatok** sor mutatja, mely feladatok kellenek feltétlenül a továbbhaladáshoz. A fejezetek végén összefoglalás, „Mit ír ki?” kérdések, egy módosítandó kapott program és gyakorló feladatok állnak (a 23. fejezet végén ellenőrzőlista és villámkérdések). A 16. fejezetben két, a 23.-ban három teljes, pontozott feladatsor van. A feladatokhoz nincs mintamegoldás: a leírás, a minta kimenet és az **Ellenőrizd** táblázat együtt megmutatja, mikor jó a program.

## Régi és új számozás

A 0.17-es kiadás után a fejezetek sorrendje megváltozott. Ami a 0.17-ben szerepelt, az így található meg:

| 0.17 | Most | A feladatok száma |
|---|---|---|
| 01–06. fejezet | 01–06. fejezet | változatlan |
| 07. Saját típus | 08. fejezet | 7.1–7.6 → 8.1–8.6 |
| 08. Fájlkezelés | 09. fejezet | 8.1–8.6 → 9.1–9.6; 8.7 → 9.8 |
| 09–12. LINQ 1–4. | 12–15. fejezet | a feladat sorszáma változatlan (9.3 → 12.3, 12.8 → 15.8) |
| 13. LINQ 5. | 16. fejezet | 13.1–13.4 → 16.1–16.4; 13.5 → 16.6; 13.6 → 16.7 |
| 14. Osztályok mélyebben | 11. fejezet | 14.1–14.4 → 11.1–11.4; 14.5 → 11.6; 14.6 → 16.5 |
| 15. Öröklődés, polimorfizmus, interfész | 17. és 18. fejezet | 15.1–15.3 → 17.1–17.3; 15.6 → 17.5; 15.4 → 18.1; 15.5 → 18.2 |
| 16. Kivételkezelés és tesztelhető kód | 10. és 19. fejezet | 16.1–16.3 → 10.1–10.3; 16.4–16.6 → 19.1–19.3; 16.7 → 19.5 |
| 17. Vizsgafelkészítés | 23. fejezet | 17.1–17.5 → 23.1–23.5 |
| Extra A | kiegészítő füzet | változatlan (A.1–A.6) |

A kapott programok fájlneve az új fejezetszámot követi (például `ch09-station.cs` → `ch12-station.cs`).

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
│   ├── gen_data_1.py         a 09. és a 12–15. fejezet adatfájljainak előállítása rögzített seeddel
│   ├── gen_data_2.py         a 10., a 16., a 19. és a 23. fejezet adatfájljainak előállítása rögzített seeddel
│   ├── conshot.py            minta kimenet rögzítése egy program tényleges futásából, a színekkel együtt
│   ├── check_refs.py         ellenőrzés: minden fejezet- és feladathivatkozás létezőre mutat-e
│   ├── check_order.py        ellenőrzés: egy nyelvi eszköz csak a tanítása után szerepel-e
│   ├── notes_model.py        a két ellenőrző közös alapja
│   └── pdf/
│       ├── build_collection.sh       Markdown → HTML (pandoc) → PDF (Chromium)
│       ├── collection_preprocess.py  PDF-előkészítés: fedőlap, oldaltörések, összetartozó blokkok, színes minták
│       ├── build_pdf.js              HTML → PDF Playwrighttal, lábléccel
│       ├── test_sheet.css            alapstílus
│       ├── task_collection.css       fedőlap, dobozok, tördelés
│       └── notes.css                 a jegyzet saját kiegészítései
├── CHANGELOG.md
├── LICENSE                   CC BY-NC-SA 4.0, teljes szöveg
└── README.md
```

A `<!-- pdf-… -->` megjegyzések csak a PDF-építést vezérlik, a Markdown nézetben nem látszanak. A `<!-- színek: … -->` megjegyzés az utána álló minta kimenet színeit adja meg a PDF-hez (a program tényleges futásából rögzítve). A minta kimenetekben a `«…»` jelek közötti részt a felhasználó gépeli be.

## A feladatok kipróbálása

Kell hozzá a [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) és a Visual Studio (a *.NET desktop development* munkaterheléssel) vagy más C#-szerkesztő. Külön telepítendő csomag (NuGet package) egyik feladathoz sem kell; a 19.3 feladat xUnit-tesztjei a Visual Studio *xUnit Test Project* sablonjával készülnek.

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

- **MAJOR:** az 1.0 akkor jelenik meg, amikor mind a huszonhárom fejezet elkészült és lektorált. Utána akkor nő, ha a jegyzet felépítése alapjaiban változik (például a fejezetek sorrendje vagy beosztása).
- **MINOR:** az elkészült fejezetek száma (a 0.17-ben az akkori 17 fejezet volt kész). Új feladat vagy a feladatok számozását megváltoztató átrendezés esetén, új fejezet nélkül, a PATCH nő.
- **PATCH:** javítás, pontosítás, tördelés, a meglévő feladatok módszerének igazítása, új feladat vagy átszámozás, új fejezet nélkül.

A változások részletei a [CHANGELOG.md](CHANGELOG.md) fájlban vannak.

## Közreműködők

Összeállította: [Juhász Zoltán](https://www.linkedin.com/in/juhaszzoltan/). A 11. fejezet feladatainak többsége, valamint az 1–6., a 8–9., a 14–16. és a 19. fejezet egyes feladatai, továbbá a kiegészítő füzet A.1–A.5 feladata (a fejezet elején, a **Forrás** sorban felsorolva) **Molnár Judit Zita** feladatai és gyűjtései alapján készültek.

Készült a [BMSZC Verebélÿ László Technikum](https://www.verebelyszki.hu/) | [NMSZC Szent-Györgyi Albert Technikum](https://szentgyorgyi-nmszc.hu/) számára.

## Licenc

[Creative Commons Nevezd meg! – Ne add el! – Így add tovább! 4.0 Nemzetközi](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.hu) (CC BY-NC-SA 4.0). Szabadon felhasználható és átdolgozható nem kereskedelmi célra, a szerzők megnevezésével, és az átdolgozás is csak ugyanezzel a licenccel adható tovább. A teljes szöveg a [LICENSE](LICENSE) fájlban van.
