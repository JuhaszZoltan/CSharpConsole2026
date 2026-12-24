# C# konzolos programozás

<!-- pdf-cover-begin -->
<!-- pdf-only
<div class="cover-school cover-two">
<div class="cover-inst">
<img src="img/crest-verebely.png" alt="A Verebélÿ László Technikum címere">
<p>Budapesti Műszaki Szakképzési Centrum<br><strong><a href="https://www.verebelyszki.hu/">Verebélÿ László Technikum</a></strong></p>
</div>
<div class="cover-inst cover-inst-right">
<img src="img/crest-szentgyorgyi.png" alt="A Szent-Györgyi Albert Technikum címere">
<p>Nógrád Megyei Szakképzési Centrum<br><strong><a href="https://szentgyorgyi-nmszc.hu/">Szent-Györgyi Albert Technikum</a></strong></p>
</div>
</div>
<p class="cover-title">C# konzolos programozás</p>
<p class="cover-sub">Jegyzet és feladatgyűjtemény az első programtól a szakmai vizsgáig · .NET 10</p>
-->

<div class="credits">

Összeállította: [Juhász Zoltán](https://www.linkedin.com/in/juhaszzoltan/)

Licenc: [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.hu)

</div>

<!-- pdf-only
<p class="cover-year">2026</p>
-->
<!-- pdf-cover-end -->

## A jegyzetről: célok és elvek

**Mi a cél?** Aki végigdolgozza, meg tudja oldani a szakmai vizsga konzolos programozási feladatát: adatfájlt olvas be saját osztály (class) objektumaiba, kérdésekre válaszol az adatok alapján, és az eredményt a képernyőre vagy fájlba írja. Közben megtanul C# nyelven programozni: a jegyzet az első programtól indul, és az objektumorientált programozásig (object-oriented programming, OOP) jut el.

**Kinek szól?** Annak, aki programozott már valamilyen nyelven (a legtöbben Pythonban, az ágazati alapvizsgára készülve), de C#-ot még nem látott. Az első fejezetek ezért mindent újra elővesznek: változó, elágazás, ciklus, lista, metódus, osztály. Ami ismerős, azon gyorsabban átjutsz; ami C#-ban más, arra a jegyzet külön felhívja a figyelmet.

**Hogyan épül fel?**

- Minden feladat **egy-két új elemet** hoz, minden más már ismert.
- A fejezetek egymásra épülnek: alapok (01–05.) → programozási tételek (06–07.) → objektumok és adatfájlok (08–11.) → lekérdezések, LINQ (12–17.) → objektumorientált programozás: egységbe zárás, öröklődés, polimorfizmus (18–24.) → nagyobb programok: tesztelés, több projekt, adatbázis (25–26.) → algoritmusok és adatszerkezetek (27–28.) → vizsgafelkészítés (29.).
- A feladatok hétköznapi helyzetekről szólnak, és **kevés bennük a matematika**. A hangsúly azon van, hogy a program jól működjön, és a kódja olvasható legyen.
- A programok a konzolra írnak és onnan olvasnak. Grafikus felületről (GUI) a Windows Forms feladatgyűjtemény szól; az erre a jegyzetre épül.
- Mintamegoldás nincs. A leírás, a minta kimenet és az **Ellenőrizd** táblázat együtt egyértelművé teszi, mikor jó a program.

**Elnevezés, tiszta kód.** A kódot elsősorban embereknek írjuk (Clean Code, „tiszta kód”, Robert C. Martin nyomán): beszédes, angol nevek (`price`, `studentCount`), sorszámozott vagy egybetűs név (`a1`, `szam2`, `x`) nincs. A nevek a [C# elnevezési konvenciókat](https://learn.microsoft.com/dotnet/csharp/fundamentals/coding-style/identifier-names) (naming conventions) követik: PascalCase az osztálynak, a metódusnak és a tulajdonságnak (property), camelCase a mezőnek (field) és a lokális változónak; a kód formája a [C# kódolási konvenciókat](https://learn.microsoft.com/dotnet/csharp/fundamentals/coding-style/coding-conventions) (coding conventions). A program által kiírt szöveg magyar. Két szokásos kivétel van a beszédes név alól: a ciklusváltozó (`i`), és a lambdakifejezés paramétere, amely a típus kezdőbetűje (`t` mint train); ezekről a maguk helyén lesz szó.

**Miért .NET 10?** A .NET 10 hosszú távú támogatású (LTS, long-term support) kiadás: 2025 novemberében jelent meg, és 2028 novemberéig kap biztonsági javításokat ([támogatási szabályzat](https://dotnet.microsoft.com/platform/support/policy/dotnet-core)). Minden évfolyam az indulásakor legfrissebb LTS-verzióval kezd, és azon marad a képzés végéig. Így a tananyag, a géptermi gépek és a vizsga ugyanarra a verzióra épül.

**Miért modern C# (C# 14)?** A Visual Studio mai sablonjai, a Microsoft Learn példái és a munkahelyi kódok ezt a stílust használják. A régi forma is lefut, de új kódban a modernt írjuk. Ebben a jegyzetben például: a program a `Program.cs` első sorában kezdődik, `Main` metódus és `class Program` keret nélkül (top-level statements); string interpoláció (`$"Név: {name}"`) összefűzés helyett; `TryParse` a hibás bemenetre leálló `Convert` helyett; `List<T>` a tömb és a külön darabszám-számláló helyett; gyűjteménykifejezés (`List<int> numbers = [];`); LINQ a kézzel írt ciklusok helyett ott, ahol a kérdés egy sorban megfogalmazható.

**Felkészítés a tesztelésre (xUnit).**

- Minden feladat végén az **Ellenőrizd** táblázat tesztesetek (test case) listája: mit csinálsz → mi az elvárt eredmény (expected result). Van köztük tipikus eset, határérték (boundary value) és hibás bemenet is. Ez kézi tesztelés, de a gondolkodás ugyanaz, mint egy egységtesztnél (unit test).
- A 08. fejezettől az adat és a hozzá tartozó számolás saját osztályba kerül: az osztály metódusa számol, a `Program.cs` csak bekér és kiír. Ami nem ír a konzolra és nem olvas róla, azt automatikusan tesztelni lehet.
- A szoftvertesztelés tananyagrészben ezekből a programokból indulunk ki: a diákok kézzel tesztelik egymás programjait, és a számoló osztályokhoz **xUnit**-tesztet írnak. Az xUnit benne van a Visual Studio sablonjai között (*xUnit Test Project*), a .NET-es projektekben az egyik legelterjedtebb tesztkeretrendszer (test framework), és a vizsgán is használható.

**Milyen ipari gyakorlatra készít fel?** A C# elnevezési és kódolási konvencióira és a tiszta kódra; támogatott (LTS) keretrendszer és mai nyelvi stílus használatára; tesztesetekben gondolkodásra, ami az egységtesztelés alapja; adatok feldolgozására lekérdezésekkel (a LINQ gondolkodásmódja az SQL-é is); és az adatcserére UTF-8 kódolású, fejléces CSV-fájlokkal.

<!-- pdf-page-break -->

## Fejezetek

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
|  | 21 | Öröklődés: ősosztály és leszármazott | átdolgozás&nbsp;alatt |
|  | 22 | Öröklődés: felülírás, az ős metódusának kiegészítése | átdolgozás&nbsp;alatt |
|  | 23 | Polimorfizmus: egy lista, sokféle objektum | átdolgozás&nbsp;alatt |
|  | 24 | Interfész: polimorfizmus közös ős nélkül | átdolgozás&nbsp;alatt |
| VI. Nagyobb programok | 25 | Tesztelhető kód, több projekt | átdolgozás&nbsp;alatt |
|  | 26 | Adatbázis-kezelés (SQLite) | készül |
| VII. Algoritmusok és adatszerkezetek | 27 | Futásidő, keresés, rendezés, rekurzió | készül |
|  | 28 | Adatszerkezetek | készül |
| VIII. Vizsga | 29 | Vizsgafelkészítés | átdolgozás&nbsp;alatt |

**Rövid út a vizsgáig.** A 29. fejezet vizsgaszintű feladatsorai a 01–06., a 08–09., a 12–14. és a 16–17. fejezet törzsfeladataira építenek. Ha kevés az idő, ezekkel kezdd; a többi fejezet ezt mélyíti el, és a szakma többi részére készít fel.

A szorgalmi feladatok (konzolgrafika és játékok) külön füzetben vannak: *C# konzolos programozás – Kiegészítő*.

## Hogyan használd?

Minden feladat **egy-két új dolgot** hoz. Ezeket az **„Új elem”** dobozban találod rövid magyarázattal és egy kis kódmintával, közvetlenül a kódolás (a Működés) előtt. Ha előrébb jársz, mint az óra, olvasd el ezt a részt, és már haladhatsz is.

A fejezetek elején a táblázat megmondja, miről szól a fejezet (**Témakör**), mit kell hozzá tudnod a korábbi fejezetekből (**Előfeltétel**), és melyek a **törzsfeladatok**: ezeket mindenkinek meg kell oldania. A többi feladat elmélyítés, vagy azoknak való, akik gyorsabban haladnak.

Egy feladat felépítése:

1. **Cél**: mit tud majd a program.
2. **Minta kimenet**: ami a konzolon megjelenik. **Nem kell betűre így kinéznie**, de a számoknak és a neveknek egyezniük kell.
3. **Új elem**: amit ebben a feladatban tanulsz, és a kódoláshoz kell.
4. **Működés**: lépésről lépésre, mit csináljon a program.
5. **Ellenőrizd**: próbáld ki ezeket az eseteket. Ha mind jól működik, kész vagy.
6. **Továbbfejlesztési lehetőségek**: ötletek a program bővítésére, ha maradt időd.

A sárgás hátterű **„Háttér”** dobozok olvasnivalók: honnan jön egy szó, egy jelölés vagy egy ötlet, ki találta ki, és miért így szokás. A feladatok megoldásához nem kellenek; arra valók, hogy lásd, mi van a kód mögött.

A fejezetek végén **összefoglalás** áll egy rövid mintaprogrammal, utána **„Mit ír ki?”** kérdések (a kódot fejben kell lefuttatnod), egy **kapott program**, amelyet előbb megértened, aztán módosítanod kell, végül **gyakorló feladatok**.

### Jelölések

| Jelölés | Jelentés |
|---|---|
| `«valami»` a minta kimenetben | ezt **te** gépeled be a program futása közben; a `«` és a `»` jelet nem kell beírni |
| `...` a minta kimenetben | itt több sor is megjelenik, csak a jegyzet nem közli mindet |
| színes szöveg a minta kimenetben | a program ilyen színnel ír (az 1.2 feladattól). A színek a PDF-ben látszanak; a feladat szövege is megnevezi őket |
| `…` a kódban | ide a saját kódod kerül |

### Adatfájlok és kapott programok

- Az adatfájlok a jegyzet `data` mappájában vannak. Ahol egy feladat fájlt olvas, a fájlt a **saját projekted** `data` mappájába kell másolnod; a 9.1 feladat lépésről lépésre megmutatja, hogyan.
- A fejezetvégi kapott programok a `given-programs` mappában vannak (`ch01-pizza.cs`, `ch02-pin.cs`, …). Új projektet készítesz, és a fájl tartalmát a `Program.cs` fájlba másolod.
- **Egy osztály, egy fájl.** A fő program a `Program.cs` fájlban van, minden osztály a saját fájljában (*Solution Explorer → jobb klikk a projekten → Add → Class…*; a fájl neve egyezzen az osztály nevével).

<!-- pdf-page-break -->

# 01 – Első programok C#-ban: projekt, kiírás, bekérés, típusok, számolás

| | |
|---|---|
| **Témakör** | Visual Studio (új projekt, a fő nézet), konzolos projekt, a projekt mappája, feltöltés GitHubra, fordítás és futtatás, fordítási hiba; kiírás (`Console.WriteLine`, `Console.Write`) és bekérés (`Console.ReadLine`); színes kiírás; a szerkesztő négy eszköze; változó és típus (`string`, `int`, `double`, `decimal`, `bool`), a számtípusok áttekintése, bővítő átalakítás; konstans; string interpoláció és formázott kiírás; egész osztás, maradék, típuskényszerítés, kerekítés; szám bekérése (`Parse`, `TryParse`); háttér: a „Hello, World!”, a C# családfája, a bitek, a .NET, a szoftverfejlesztés modelljei |
| **Előfeltétel** | nincs; jó, ha programoztál már valamilyen nyelven |
| **Törzsfeladatok** | 1.1, 1.2, 1.3, 1.4, 1.5, 1.6 |
| **Becsült idő** | kb. 9 tanóra |
| **Forrás** | az 1.3 és az 1.4 feladat, valamint az 1. és az 5–8. gyakorló feladat Molnár Judit Zita feladatai alapján készült |

Ebben a fejezetben megírod az első C# programjaidat. Sok minden ismerős lesz: kiírás, bekérés, változó, számolás. A C# néhány dologban mégis szigorúbb, mint amit eddig megszoktál: minden változónak típusa van, és a típus nem változik; a programot futás előtt a fordító ellenőrzi; és két egész szám hányadosa egész szám. A feladatok ezekre a különbségekre épülnek, ezért akkor is oldd meg őket, ha elsőre könnyűnek tűnnek.

**Olvasnivaló a fejezethez** (csharptutorial.hu, *Helló C#! Helló Világ!*): [Ismerkedés a Visual Studióval, első C# programunk](https://csharptutorial.hu/docs/hellovilag-hellocsharp/2-a-nyelv-alapjai/ismerkedes-a-visual-studio-val-elso-c-programunk/), [Első programunk futtatása](https://csharptutorial.hu/docs/hellovilag-hellocsharp/2-a-nyelv-alapjai/elso-programunk-futtatasa/), [Alap típusok a C# nyelvben](https://csharptutorial.hu/docs/hellovilag-hellocsharp/2-a-nyelv-alapjai/alap-tipusok-a-c-nyelvben/), [Operátorok](https://csharptutorial.hu/docs/hellovilag-hellocsharp/2-a-nyelv-alapjai/operatorok/), [A konzol programozása](https://csharptutorial.hu/docs/hellovilag-hellocsharp/3-alkalmazaskeszites-alapjai/a-konzol-programozasa/), [Adatok konvertálása](https://csharptutorial.hu/docs/hellovilag-hellocsharp/3-alkalmazaskeszites-alapjai/adatok-konvertalasa/), [String interpolation](https://csharptutorial.hu/docs/hellovilag-hellocsharp/3-alkalmazaskeszites-alapjai/string-interpolation/), [Egész szám aritmetika](https://csharptutorial.hu/docs/hellovilag-hellocsharp/3-alkalmazaskeszites-alapjai/egesz-szam-aritmetika/), [Matematika](https://csharptutorial.hu/docs/hellovilag-hellocsharp/3-alkalmazaskeszites-alapjai/matematika/).

**A minta kimenetekről.** A keretes blokk azt mutatja, ami a konzolon megjelenik. «Így» jelöljük, amit **te** gépelsz be. A kiírásnak nem kell betűre egyeznie, de a számoknak és a neveknek igen. Ahol a program színnel ír (az 1.2 feladattól), a PDF-ben a minta is színes, és a feladat szövege is megmondja, mi milyen színű.

---

## 1.1 Helló, C#!

**Cél:** elkészíted az első C# programodat Visual Studióban. A program három sort ír ki. Közben megnézed, hogyan lesz a kódból futó program, és mit kezdj a fordítási hibával.

**Minta kimenet:**

```text
Helló, C#!
Ez az első programom.
2026
```

> **Új elem: új konzolos projekt**
>
> 1. Indítsd el a Visual Studiót, és az indítóablakban válaszd a *Create a new project* pontot (az első képen az 1-es jelölő).
> 2. A sablonok közül a **Console App** kell, amelyik alatt `C#` címke áll (második kép), utána *Next*. A *Console App (.NET Framework)* nevű sablon a régi keretrendszeré, azt ne válaszd.
> 3. *Configure your new project*: a **Project name** mezőbe **te adsz nevet**, és a név legyen beszédes. A felkínált `ConsoleApp1` semmit nem mond arról, mi van a projektben; ennek a feladatnak a projektje például `HelloCSharp`. Ha az órán dátumos-sorszámos formában állapodtatok meg, azt használd (például `CLI26120901`). Szóköz és ékezetes betű ne legyen a névben. A *Location* az a mappa, ahol a projektjeidet tartod. Utána *Next*.
> 4. *Additional information* (harmadik kép): a **Framework** legyen **.NET 10.0** (1). A listában újabb verzió is lehet (például .NET 11.0), de a jegyzet a .NET 10-et használja. A *Do not use top-level statements* jelölőnégyzet (2) maradjon üresen.
> 5. *Create*.
>
> A Visual Studio a projekt köré egy **megoldást** (solution) is készít. Egy megoldásban több projekt is lehet; most egy van.
>
> Bővebben: [Ismerkedés a Visual Studióval, első C# programunk](https://csharptutorial.hu/docs/hellovilag-hellocsharp/2-a-nyelv-alapjai/ismerkedes-a-visual-studio-val-elso-c-programunk/), [Oktatóanyag: konzolalkalmazás készítése](https://learn.microsoft.com/visualstudio/get-started/csharp/tutorial-console)

![A Visual Studio indítóablaka. Új projekthez a Create a new project pont kell (1). A bal oldalon később a legutóbb megnyitott projektjeid állnak: innen folytatod a munkát.](img/shot-01-start-window.jpg)

![Sablonválasztás: a Console App nevű, C# címkés sablon kell (1). A bal oldali oszlopban a legutóbb használt sablonok állnak, nálad ez más lehet.](img/shot-02-new-project-template.jpg)

![Az Additional information lap: a Framework .NET 10.0 (1), a Do not use top-level statements négyzet üres (2).](img/shot-03-new-project-additional.jpg)

> **Jó tudni: a Visual Studio fő nézete**
>
> <!-- pdf-breakable -->
>
> ![A Visual Studio a megnyitott HelloCSharp projekttel. A számok magyarázata a táblázatban áll.](img/shot-04-main-view.jpg)
>
> | | Mi ez? | Mire való? |
> |---|---|---|
> | **1** | eszköztár, rajta a zöld ▶ gomb a projekt nevével | a ▶ gomb lefordítja és elindítja a programot |
> | **2** | **szerkesztő** (editor) | itt írod a kódot; a fülön a megnyitott fájl neve áll (`Program.cs`) |
> | **3** | **Solution Explorer** | a megoldás és a projekt fájljai; a fájlt dupla kattintás nyitja meg a szerkesztőben |
> | **4** | alsó ablakok, köztük az **Error List** | itt jelennek meg a fordító hibaüzenetei |
> | **5** | a szerkesztő állapotsora | *No issues found*, ha a fordító nem talál hibát; különben a hibák száma |
>
> - Az ablakok elrendezése gépenként más lehet, és át is rendezhető. Ha egy ablakot nem találsz, a *View* menüből megnyitod (*View → Solution Explorer*, *View → Error List*).
> - Ha az elrendezés nagyon összekeveredett: *Window → Reset Window Layout*.

> **Új elem: a program szerkezete**
>
> Az új projekt `Program.cs` fájlja ennyi:
>
> ```csharp
> // See https://aka.ms/new-console-template for more information
> Console.WriteLine("Hello, World!");
> ```
>
> Lehet, hogy nálad az első sor hiányzik, és csak a `Console.WriteLine` sor áll ott: ez a gépre telepített .NET-verziótól függ, a program ugyanaz.
>
> - A program az első sortól fut, felülről lefelé. Nincs körülötte más keret (top-level statements, „legfelső szintű utasítások”).
> - A `//` után **megjegyzés** (comment) áll: a fordító nem veszi figyelembe, embereknek szól.
> - A `Console.WriteLine(…)` kiírja, amit a zárójelbe írsz, és új sort kezd. A szöveg idézőjelek közé kerül, a szám idézőjel nélkül áll: `Console.WriteLine(2026);`.
> - Minden utasítás végén **pontosvessző** áll.
> - A kis- és a nagybetű különbözik: a `Console` és a `console` két különböző név.
>
> Bővebben: [Top-level statements](https://learn.microsoft.com/dotnet/csharp/fundamentals/program-structure/top-level-statements), [Console.WriteLine](https://learn.microsoft.com/dotnet/api/system.console.writeline)

> **Új elem: fordítás és futtatás**
>
> - **Futtatás:** F5, vagy a zöld ▶ gomb az eszköztáron. A Visual Studio előbb **lefordítja** (compile) a programot: a **fordító** (compiler) ellenőrzi az egész kódot, és a számítógép számára futtatható alakra hozza. Csak hibátlan program indulhat el. A lefordított program a projekt `bin\Debug\net10.0` mappájába kerül.
> - A program külön ablakban, a **konzolablakban** fut. A kimenete után a Visual Studio még két sort ír oda: az egyik szerint a program véget ért (`exited with code 0`; a 0 azt jelenti, hogy hiba nélkül), a másik szerint az ablak bármelyik billentyűre bezárul (`Press any key to close this window . . .`). Ez a két sor nem a te programod kimenete.
> - A Ctrl+F5 hibakeresés (debugging) nélkül indít; a hibakeresésről a 02. fejezetben lesz szó.
> - **Fordítási hiba** (compile error): a hibás részt piros hullámos vonal húzza alá, és az **Error List** ablakban (*View → Error List*) megjelenik a hiba kódja (például `CS1002`), leírása és sora. A sorra duplán kattintva a Visual Studio odaugrik. Mindig az **első** hibával kezdd: egyetlen elírás több hibaüzenetet is okozhat.
>
> Bővebben: [Első programunk futtatása](https://csharptutorial.hu/docs/hellovilag-hellocsharp/2-a-nyelv-alapjai/elso-programunk-futtatasa/)

![A program kimenete a konzolablakban. Az első három sort a program írta, az utána következőket a Visual Studio teszi hozzá.](img/shot-06-console.jpg)

![Két fordítási hiba. Fent a szerkesztő: piros hullámvonal jelzi a hiba helyét (a 2. sor végéről hiányzik a pontosvessző, a 3. sorban Writeline áll). Lent az Error List: a hiba kódja, leírása, fájlja és sora.](img/shot-05-error-list.jpg)

> **Jó tudni: mi van a projekt mappájában?**
>
> <!-- pdf-breakable -->
>
> A Solution Explorerben kattints jobb gombbal a projekt nevére, és válaszd az *Open Folder in File Explorer* pontot: megnyílik a projekt mappája.
>
> | Fájl vagy mappa | Mi ez? |
> |---|---|
> | `Program.cs` | a **forráskód** (source code): amit te írsz |
> | `.csproj` fájl | a **projektfájl**: a projekt beállításai. Ebből tudja a fordító, hogy konzolos program készül, és hogy a .NET 10-re épül |
> | `.slnx` fájl | a **megoldásfájl**: felsorolja, mely projektek tartoznak a megoldáshoz. Ezt nyitod meg, amikor legközelebb folytatod a munkát. Régebbi megoldásoknál a kiterjesztése `.sln` |
> | `bin` mappa | a lefordított program; a futtatható fájl a `bin\Debug\net10.0` mappában van, a neve a projekt neve |
> | `obj` mappa | a fordító munkafájljai |
>
> A projektfájl is szöveg (*Project → Edit Project File*):
>
> ```xml
> <Project Sdk="Microsoft.NET.Sdk">
>   <PropertyGroup>
>     <OutputType>Exe</OutputType>
>     <TargetFramework>net10.0</TargetFramework>
>     <ImplicitUsings>enable</ImplicitUsings>
>     <Nullable>enable</Nullable>
>   </PropertyGroup>
> </Project>
> ```
>
> - Az `OutputType` mondja meg, hogy futtatható program készül, a `TargetFramework`, hogy melyik .NET-verzióra.
> - A megoldásfájl a projekt mappájában vagy eggyel feljebb van, attól függően, hogy a projekt létrehozásakor be volt-e jelölve a *Place solution and project in the same directory* négyzet.
> - A `bin` és az `obj` mappát a Visual Studio minden fordításkor újra előállítja. Törölhetők, és ha a projektet átadod valakinek, ezeket nem kell elküldened. A többi fájl kell.
>
> Bővebben: [Megoldások és projektek a Visual Studióban](https://learn.microsoft.com/visualstudio/ide/solutions-and-projects-in-visual-studio)

> **Jó tudni: a projekt feltöltése GitHubra**
>
> <!-- pdf-breakable -->
>
> A kész munkát érdemes GitHubra feltölteni: ott megmarad, bármelyik gépről eléred, és így be is adhatod. A részleteket külön jegyzet írja le (*Git és GitHub lépésről lépésre*); itt csak az első feltöltés lépései állnak.
>
> ![A Create a Git repository ablak. A repó neve a projekt neve (1), a láthatóság Private (2), a feltöltést a Create and Push gomb indítja (3).](img/shot-08-git-create-repo.jpg)
>
> 1. *Git → Create Git Repository…*
> 2. Az **Account** sorban a saját GitHub-fiókod álljon. Ha még nem jelentkeztél be, itt megteheted (*Sign in…*).
> 3. A **Repository name** (a képen 1) a projekt neve lesz. Ezért is számít a beszédes projektnév: a `ConsoleApp1` nevű repóról egy hét múlva te sem tudod, mi van benne.
> 4. A **Visibility** (2) legyen *Private*, hacsak az órán másban nem állapodtatok meg.
> 5. *Create and Push* (3). A gomb akkor kattintható, amikor a Visual Studio ellenőrizte a nevet. Ha ilyen nevű repód már van, a név alatt piros figyelmeztetés jelenik meg: akkor adj más nevet.
>
> Később, amikor változtattál a programon: a *Git Changes* ablakban (*View → Git Changes*) írd be röviden, mit változtattál, és a *Commit All* gomb melletti nyílra kattintva válaszd a *Commit All and Push* pontot.
>
> Bővebben: [Git és GitHub lépésről lépésre](https://github.com/JuhaszZoltan/GitHubGuide2026)

**Működés:**

1. Hozd létre a projektet a fenti lépésekkel.
2. A sablon sorai helyett írd meg a saját programodat: az első sor egy megjegyzés legyen (`// Az első programom`), utána három `Console.WriteLine` jöjjön a minta kimenet szerint. A harmadik sor egy szám, idézőjel nélkül.
3. Futtasd a programot.
4. Próbáld ki egyenként az Ellenőrizd táblázat hibáit: rontsd el a kódot, olvasd el az Error List üzenetét, aztán javítsd vissza.
5. Nyisd meg a projekt mappáját, és keresd meg benne a forráskódot, a projektfájlt és a lefordított programot.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Futtatás | három sor, az utolsó `2026` |
| Az első `Console.WriteLine` sor végéről elhagyod a `;` jelet | `CS1002: ; expected`; a program nem indul el |
| `Console.Writeline` (kis `l` betűvel) | `CS0117: 'Console' does not contain a definition for 'Writeline'` |
| `console.WriteLine` (kis `c` betűvel) | `CS0103: The name 'console' does not exist in the current context` |
| Elhagyod a szöveg záró idézőjelét | egyszerre három hiba: `CS1010: Newline in constant`, `CS1026: ) expected` és `CS1002: ; expected`; mindhármat ugyanaz az elírás okozza |
| `Console.WriteLine(2026);` helyett `Console.WriteLine("2026");` | a kimenet ugyanaz; az egyik szám, a másik szöveg (a különbség az 1.3 feladatban számít) |
| Megnyitod a projekt mappáját | ott a `Program.cs` és a `.csproj` fájl, a `bin\Debug\net10.0` mappában pedig a projekted nevét viselő `.exe` fájl |

**Továbbfejlesztési lehetőségek:**

- Írd ki a nevedet egy keretben: a keret felső és alsó sora `+----------+`, a nevedet `|` jelek fogják közre.
- Mi a kimenete a `Console.WriteLine(7 + 3);` és a `Console.WriteLine("7 + 3");` utasításnak? Előbb tippelj, aztán próbáld ki.
- Írd át a három `WriteLine` utasítást `Console.Write` utasításra. Mi változik?
- Ha van GitHub-fiókod: töltsd fel a projektet a „Jó tudni: a projekt feltöltése GitHubra” doboz lépéseivel, és nézd meg a repót a böngészőben.

> **Háttér: honnan jön a „Hello, World!”?**
>
> Szinte minden programozási nyelv tanulása ugyanazzal a programmal kezdődik: kiír egy köszönést. A szokás Brian Kernighan nevéhez fűződik. Az első ismert változat az ő 1972-es oktatóanyagában szerepel, amely a B nyelvről szólt. Igazán ismertté az 1978-ban megjelent *The C Programming Language* című könyv tette, amelyet Dennis Ritchie-vel, a C nyelv megalkotójával írt: a könyv első példája ennyit ír ki: `hello, world`.
>
> A program azóta próba is. Ha lefut, akkor a szerkesztő, a fordító és a futtatás rendben van a gépeden. A Visual Studio sablonja ezért kezdődik ezzel a sorral.

---

## 1.2 Névjegy

**Cél:** a program bekéri a neved, az osztályod és a kedvenc tantárgyad, kiír belőlük egy keretes, színes névjegyet, végül köszön, és megmondja, hány karakterből áll a neved.

**Minta kimenet:**

<!-- színek: 5:1-34 cián; 6:3-19 sárga; 8:1-34 cián -->
```text
Neved: «Kiss Dorka»
Osztályod: «11.B»
Kedvenc tantárgyad: «informatika»

+--------------------------------+
  Kiss Dorka (11.B)
  Kedvenc tantárgya: informatika
+--------------------------------+
Szia, Kiss Dorka! A neved 10 karakter hosszú.
```

A keret cián, a név sora sárga; a többi sor alapszínű.

> **Új elem: bekérés, változó, string interpoláció**
>
> ```csharp
> #nullable disable
> Console.Write("Neved: ");
> string name = Console.ReadLine();
> Console.WriteLine($"Szia, {name}!");
> ```
>
> - A `Console.Write` kiír, de **nem** kezd új sort: a kurzor a kérdés után marad, a felhasználó ott gépel.
> - A `Console.ReadLine()` megvárja, amíg a felhasználó beír egy sort és lenyomja az Entert, és a beírt szöveget adja vissza.
> - A `string name` egy **változó** (variable) létrehozása: a `string` a típusa (szöveg), a `name` a neve. C#-ban minden változónak típusa van, ezt létrehozáskor meg kell adni, és utána nem változik: a `name` a program végéig szöveg marad.
> - A `$"…"` a **string interpoláció** (string interpolation): a kapcsos zárójelek közé írt változó (vagy kifejezés) értéke a szövegbe kerül.
> - A `#nullable disable` sor a fájl **első** sora. Nélküle a fordító figyelmeztet (warning, zöld hullámos vonal), mert a `ReadLine()` elvileg „semmit” (`null`) is visszaadhat. A figyelmeztetés nem hiba, a program lefut, de a jegyzet programjai ezzel a sorral kezdődnek, hogy a fontos üzenetek ne vesszenek el a sok figyelmeztetés között. (Az ellenőrzést a projektfájl `<Nullable>enable</Nullable>` sora kapcsolja be; a `#nullable disable` ebben az egy fájlban kapcsolja ki.)
>
> Bővebben: [Console.ReadLine](https://learn.microsoft.com/dotnet/api/system.console.readline), [String interpoláció](https://learn.microsoft.com/dotnet/csharp/language-reference/tokens/interpolated), [A konzol programozása](https://csharptutorial.hu/docs/hellovilag-hellocsharp/3-alkalmazaskeszites-alapjai/a-konzol-programozasa/)

> **Új elem: a szöveg hossza**
>
> A `name.Length` a szöveg karaktereinek száma. A szóköz is karakter: a `"Kiss Dorka"` hossza 10.

> **Új elem: színek a konzolon**
>
> ```csharp
> Console.ForegroundColor = ConsoleColor.Cyan;
> Console.WriteLine("+----------+");
> Console.ForegroundColor = ConsoleColor.Yellow;
> Console.WriteLine("  Dorka");
> Console.ResetColor();
> Console.WriteLine("Ez már újra az alapszín.");
> ```
>
> - A `Console.ForegroundColor` a betűszín. Amit beállítasz, az **minden későbbi kiírásra** érvényes, amíg másik színt nem adsz meg, vagy a `Console.ResetColor()` vissza nem állítja az alapszínt.
> - A szín neve a `ConsoleColor.` után áll. Tizenhat szín közül választhatsz, például `Cyan`, `Yellow`, `Green`, `Red`; a pont begépelése után a Visual Studio felsorolja mindet.
> - A szín csak a megjelenésen változtat. Úgy fogalmazz, hogy a kimenet szín nélkül is érthető legyen: a hibaüzenet attól hibaüzenet, amit mond, nem attól, hogy piros.
>
> A jegyzetben egy szín mindig ugyanazt jelenti:
>
> | Szín | Mire használjuk? |
> |---|---|
> | cián (`Cyan`) | keret, fejléc, címke, kérdés |
> | sárga (`Yellow`) | a legfontosabb adat, a végeredmény |
> | zöld (`Green`) | sikerült, helyes |
> | piros (`Red`) | hiba, helytelen |
>
> Bővebben: [Console.ForegroundColor](https://learn.microsoft.com/dotnet/api/system.console.foregroundcolor), [ConsoleColor](https://learn.microsoft.com/dotnet/api/system.consolecolor)

> **Jó tudni: négy eszköz a Visual Studióban**
>
> | Eszköz | Hogyan? | Mire jó? |
> |---|---|---|
> | Kódkiegészítés (IntelliSense) | gépelés közben lista jelenik meg, a kijelölt elemet a Tab beírja; a lista mellett rövid leírás áll a kijelölt elemről. Ha a lista eltűnt: Ctrl+Szóköz, vagy *Edit → IntelliSense → List Members* | nem kell fejből tudnod a neveket, és nem gépeled el őket |
> | Átnevezés (*Rename*) | állj a névre, *Edit → Refactor → Rename…*, írd be az új nevet, Enter. Billentyűvel: F2, vagy kétszer egymás után Ctrl+R | a változó **minden** előfordulása átíródik; kézzel átírva könnyen kimarad egy |
> | Formázás (*Format Document*) | *Edit → Advanced → Format Document*. Billentyűvel: Ctrl+K, majd Ctrl+D; vagy Ctrl+E, majd D | rendbe teszi a behúzásokat és a szóközöket az egész fájlban |
> | Ugrás a definícióra (*Go To Definition*) | állj a névre, F12 | megmutatja, hol hoztad létre a változót |
>
> - A billentyűparancs attól függ, milyen beállítással indították el először a Visual Studiót a gépen. A tiédet a menüben látod, az utasítás neve mellett. Ha az egyik nem működik, próbáld a másikat, vagy használd a menüt.
> - Sokat gépeled majd: a `cw`, utána kétszer Tab beírja a `Console.WriteLine();` utasítást.
>
> Bővebben: [IntelliSense](https://learn.microsoft.com/visualstudio/ide/using-intellisense), [Átnevezés](https://learn.microsoft.com/visualstudio/ide/reference/rename), [Billentyűparancsok](https://learn.microsoft.com/visualstudio/ide/default-keyboard-shortcuts-in-visual-studio)

![Kódkiegészítés: a Console szó és a pont után megjelenő lista a Console tagjaival. A kijelölt elemről jobbra rövid leírás áll.](img/shot-07-intellisense.jpg)

**Működés:**

1. Az első sor: `#nullable disable`.
2. Kérd be a három adatot három változóba: `name`, `className`, `subject`. Mindegyik `string`.
3. Írj ki egy üres sort: `Console.WriteLine();`.
4. Írd ki a keretet és a két adatsort interpolációval. A keret két sora cián, a név sora sárga legyen; a tantárgy sora előtt állítsd vissza az alapszínt.
5. Az utolsó sorban köszönj, és írd ki a név hosszát. Előtte állítsd vissza az alapszínt.
6. Próbáld ki a négy eszközt: nevezd át a `subject` változót `favoriteSubject` névre az átnevezéssel, rontsd el néhány sor behúzását, és formáztasd újra a fájlt.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Kiss Dorka, 11.B, informatika | a minta kimenet; a név 10 karakter, mert a szóköz is számít |
| A névnél csak Entert nyomsz | a névjegyben a név helye üres, és `A neved 0 karakter hosszú.` |
| A kérdésnél `Console.Write` helyett `Console.WriteLine` áll | a válasz a kérdés alatti sorba kerül |
| Elhagyod a `$` jelet: `"Szia, {name}!"` | szó szerint `Szia, {name}!` jelenik meg |
| Kitörlöd a `#nullable disable` sort | figyelmeztetés: `CS8600: Converting null literal or possible null value to non-nullable type.`; a program ettől még lefut. Írd vissza a sort |
| Kitörlöd a név sora utáni `Console.ResetColor();` sort | a tantárgy sora is sárga: a szín addig marad, amíg át nem állítod |
| Átnevezed a `subject` változót | a név a létrehozásnál és a kiírásban is átíródik, a program ugyanúgy működik |

**Továbbfejlesztési lehetőségek:**

- Kérd be a születési éved is, és írd ki a névjegyen.
- A keret olyan széles legyen, mint a leghosszabb sor. Egy adott jelből adott hosszú szöveget így kapsz: `new string('-', 20)`.
- Írd ki a nevet csupa nagybetűvel is: `name.ToUpper()`.
- Válassz saját színeket a névjegyhez. A háttér színét a `Console.BackgroundColor` állítja be.

> **Háttér: a C# családfája**
>
> <!-- pdf-breakable -->
>
> A C# a C nyelvcsalád tagja: innen jön a kapcsos zárójel, a pontosvessző és a legtöbb műveleti jel. Ha később C, C++, Java vagy JavaScript kódot látsz, a formája ismerős lesz.
>
> | Év | Mi történt? |
> |---|---|
> | 1972 | **C** (Dennis Ritchie, Bell Labs): kapcsos zárójel, pontosvessző, `int`, `if`, `while` |
> | 1985 | **C++** (Bjarne Stroustrup): a C osztályokkal és objektumokkal bővül |
> | 1995 | **Java** (Sun Microsystems): a lefordított programot egy futtatókörnyezet hajtja végre, ezért ugyanaz a program többféle gépen is fut |
> | 2002 | **C# 1.0** és a .NET Framework (Microsoft). A nyelv vezető tervezője Anders Hejlsberg, aki korábban a Turbo Pascalt és a Delphit készítette |
> | 2007 | C# 3.0: megjelenik a LINQ (a jegyzet lekérdezésekről szóló fejezeteinek témája) |
> | 2016 | .NET Core: a .NET nyílt forráskódú lesz, és a Windows mellett Linuxon és macOS-en is fut |
> | 2020 | .NET 5 és C# 9: azóta minden novemberben új kiadás jön, a program pedig kezdődhet a `Program.cs` első sorában |
> | 2025 | **.NET 10** és C# 14: ezt használja a jegyzet |
>
> A név a zenéből jön: a kereszt fél hanggal feljebb emeli a hangot, a C# tehát „egy lépéssel a C fölött” áll. Így ejtjük: *szí sárp*.
>
> Bővebben: [A C# története](https://learn.microsoft.com/dotnet/csharp/whats-new/csharp-version-history)

---

## 1.3 Pénzváltó

**Cél:** nyáron Ausztriába mész táborba. A program bekéri, hány eurót váltasz, és mennyi az árfolyam, majd kiírja, mennyi ez forintban, mennyi a 0,3%-os kezelési költség, és összesen mennyit kell fizetned.

**Minta kimenet:**

<!-- színek: 5:1-37 sárga -->
```text
Hány eurót váltasz? «120»
Árfolyam (Ft/euró): «392,5»
120 euró = 47100,0 forint
Kezelési költség: 141,3000 forint
Összesen fizetendő: 47241,3000 forint
```

Az utolsó sor sárga: ez a legfontosabb adat. A sok tizedesjegy furcsa, de ez is a feladat része: a következő feladatban rendbe teszed.

> **Új elem: számtípusok**
>
> | Típus | Mit tárol? | Mérete | Példa |
> |---|---|---|---|
> | `byte` | egész szám 0 és 255 között | 1 bájt | `byte level = 200;` |
> | `short` | egész szám, kb. ±32 ezer | 2 bájt | `short altitude = -120;` |
> | **`int`** | egész szám, kb. ±2,1 milliárd | 4 bájt | `int euros = 120;` |
> | `long` | egész szám, kb. ±9,2 · 10<sup>18</sup> | 8 bájt | `long views = 5000000000;` |
> | `float` | tört szám, 6–9 értékes jegy | 4 bájt | `float ratio = 0.5f;` |
> | **`double`** | tört szám, 15–17 értékes jegy | 8 bájt | `double height = 1.72;` |
> | **`decimal`** | tízes számrendszerben tárolt tört szám, 28–29 értékes jegy | 16 bájt | `decimal rate = 392.5m;` |
>
> - A mindennapokban a három kiemelt típus kell: egész számra `int`, mérésre és számolásra `double`, pénzre `decimal`. A `long` akkor jön elő, ha az `int` kevés; a `byte`, a `short` és a `float` akkor, ha nagyon sok számot kell kevés helyen tárolni.
> - A **kódban** a tizedesjel mindig pont (`1.72`), akármilyen nyelvű a gép. A `decimal` szám végére `m`, a `float` szám végére `f` betű kerül.
> - Miért kell pénzre külön típus? A `double` kettes számrendszerben tárolja a számot, és a 0,1 így nem írható le pontosan: a `0.1 + 0.2` eredménye `0,30000000000000004`. A `decimal` tízes számrendszerben számol: a `0.1m + 0.2m` pontosan `0,3`.
> - **Bővítő átalakítás** (widening conversion): ami belefér egy nagyobb típusba, azt a fordító magától átalakítja. Az `int` értékből így lesz `long`, `double` vagy `decimal`: a `double price = 5;` hibátlan. Ezért ad az `int` és a `decimal` együtt `decimal`, az `int` és a `double` együtt `double` eredményt.
> - Visszafelé adat veszhetne el (szűkítő átalakítás, narrowing conversion), ezért a fordító magától nem teszi meg: az `int count = 2.7;` fordítási hiba (`CS0266`). Hogyan kérheted mégis, azt az 1.5 feladat mutatja meg.
> - A `decimal` és a `double` egyik irányban sem alakul át magától, ezért egy kifejezésben nem keverhető: a fordító hibát jelez (`CS0019`).
> - A szöveg típusa a `string`: `string name = "Dorka";`.
> - A `const` kulcsszóval **konstanst** (constant) hozol létre: olyan értéket, amely a program futása alatt nem változik. A neve PascalCase: `const decimal FeeRate = 0.003m;`. Ha a kezelési költség változik, egyetlen helyen kell átírnod.
>
> Bővebben: [Egész típusok](https://learn.microsoft.com/dotnet/csharp/language-reference/builtin-types/integral-numeric-types), [Lebegőpontos típusok](https://learn.microsoft.com/dotnet/csharp/language-reference/builtin-types/floating-point-numeric-types), [Átalakítás számtípusok között](https://learn.microsoft.com/dotnet/csharp/language-reference/builtin-types/numeric-conversions), [Alap típusok a C# nyelvben](https://csharptutorial.hu/docs/hellovilag-hellocsharp/2-a-nyelv-alapjai/alap-tipusok-a-c-nyelvben/)

> **Új elem: szám bekérése (`Parse`)**
>
> ```csharp
> int euros = int.Parse(Console.ReadLine());
> decimal rate = decimal.Parse(Console.ReadLine());
> ```
>
> A `ReadLine()` mindig **szöveget** ad: a `"120"` nem szám, hanem három karakter. Számolni csak azután tudsz vele, hogy a `Parse` számmá alakította.
>
> A felhasználó a gép beállítása szerinti tizedesjellel gépel: magyar beállítású Windowson **vesszővel** (`392,5`). Ponttal (`392.5`) a program leáll. Hogy mit kezdj a hibás bemenettel, azt az 1.6 feladatban tanulod meg.
>
> Bővebben: [Adatok konvertálása](https://csharptutorial.hu/docs/hellovilag-hellocsharp/3-alkalmazaskeszites-alapjai/adatok-konvertalasa/)

**Működés:**

1. Hozz létre konstanst a kezelési költségre: 0,3% = `0.003m`.
2. Kérd be az euró összegét egy `int`, az árfolyamot egy `decimal` változóba.
3. Számold ki a forintösszeget, a kezelési költséget és a végösszeget. Mindhárom `decimal`.
4. Írd ki a három eredményt a minta szerint. A végösszeg sora sárga legyen.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| 120 euró, 392,5 Ft/euró | `47100,0`, `141,3000` és `47241,3000` forint; az utolsó sor sárga |
| 0 euró | minden összeg 0 (`0,0` és `0,0000`) |
| Az árfolyamot ponttal írod be: `392.5` | a program leáll: `FormatException: The input string '392.5' was not in a correct format.` |
| Az euróhoz tört számot írsz: `120,5` | a program leáll (`FormatException`): az `int` egész számot vár |
| Az árfolyam változója `decimal` helyett `double` | fordítási hiba: `CS0266: Cannot implicitly convert type 'double' to 'decimal'` |
| Az euró változójának típusa `long` (a jobb oldalon marad az `int.Parse`) | a program ugyanúgy működik: az `int` értékből magától `long` lesz (bővítő átalakítás) |
| Az euró változójának típusa `byte` (a jobb oldalon marad az `int.Parse`) | fordítási hiba: `CS0266: Cannot implicitly convert type 'int' to 'byte'`; ez szűkítő átalakítás volna |

**Továbbfejlesztési lehetőségek:**

- Számolj fordított irányba is: hány euró jár egy forintösszegért?
- Kérd be a kezelési költség mértékét is százalékban.
- Hány eurót kapsz 50 000 forintért, ha a kezelési költséget is ebből kell kifizetned?
- Írd ki az `int.MaxValue` és a `long.MaxValue` értékét. Egyezik a táblázattal?

> **Háttér: miért éppen 2 147 483 647?**
>
> A számítógép mindent **bitekben** tárol. Egy bit kétféle lehet: 0 vagy 1. Nyolc bit egy **bájt** (byte). Az `int` 32 bitet, vagyis 4 bájtot foglal, ezért 2³², azaz 4 294 967 296-féle értéket tud megkülönböztetni. Ennek a fele jut a negatív számokra, a másik fele a nullára és a pozitívokra: így lesz a legnagyobb `int` 2 147 483 647 (2³¹ − 1).
>
> Ez a határ a valóságban is előkerül. 2014-ben a YouTube nézettségszámlálója 32 bites volt, és a *Gangnam Style* című videó nézettsége átlépte a 2 147 483 647-et. A számlálót ezért 64 bitesre cserélték. A 64 bites egész a C#-ban a `long`: nagyjából 9 trillióig lehet vele számolni.

---

## 1.4 Zöldséges nyugta

**Cél:** a piaci standon paradicsomot, paprikát és tojást árulnak. Az egységárak a programban állnak. A program bekéri a vásárolt mennyiségeket, és táblázatos nyugtát ír ki tételenként és összesen.

**Minta kimenet:**

<!-- színek: 5:1-48 cián; 9:1-48 sárga -->
```text
Paradicsom (kg): «1,25»
Paprika (kg): «0,8»
Tojás (db): «10»

Tétel          Mennyiség    Egységár          Ár
Paradicsom       1,25 kg      899 Ft    1 124 Ft
Paprika          0,80 kg    1 190 Ft      952 Ft
Tojás              10 db     89,5 Ft      895 Ft
Összesen                                2 971 Ft
```

A fejléc cián, az összesítő sor sárga.

> **Új elem: formázott kiírás**
>
> A kapcsos zárójelben a kifejezés után megadhatod, hogyan jelenjen meg:
>
> | Forma | Jelentése | Példa → kimenet |
> |---|---|---|
> | `{x:F2}` | 2 tizedesjegy, kerekítve | `{0.8:F2}` → `0,80` |
> | `{x:N0}` | ezres tagolás, tizedesjegy nélkül | `{1123.75m:N0}` → `1 124` |
> | `{x:N2}` | ezres tagolás, 2 tizedesjegy | `{1234.5:N2}` → `1 234,50` |
> | `{x,6}` | 6 karakter szélesen, jobbra igazítva | `[{42,6}]` → `[    42]` |
> | `{x,-6}` | 6 karakter szélesen, balra igazítva | `[{42,-6}]` → `[42    ]` |
> | `{x,8:F2}` | a kettő együtt | `[{3.14159,8:F2}]` → `[    3,14]` |
>
> - Szöveg is igazítható: `{"Tétel",-12}`.
> - A formázás csak a kiírást változtatja meg. A változó értéke marad, ami volt: a paradicsom ára 1 124 forintnak látszik, de a változóban 1123,75 van.
> - Ha a szám nem fér el a megadott szélességben, nem vész el belőle semmi, csak a sor tolódik el.
>
> Bővebben: [Szövegek kezelése, formázása](https://csharptutorial.hu/docs/hellovilag-hellocsharp/3-alkalmazaskeszites-alapjai/szovegek-kezelese-formazasa/), [Szabványos számformátumok](https://learn.microsoft.com/dotnet/standard/base-types/standard-numeric-format-strings)

**Működés:**

1. A három egységár legyen `decimal` konstans: paradicsom 899 Ft/kg, paprika 1190 Ft/kg, tojás 89,5 Ft/db.
2. Kérd be a két tömeget `decimal`, a tojások számát `int` változóba.
3. Számold ki a három részösszeget és a végösszeget.
4. Írd ki a táblázatot. Az első oszlop 12 karakter, balra igazítva; a többi oszlop 12 karakter, jobbra igazítva (a számnak 9 karakter, utána a mértékegység: `{tomatoKg,9:F2} kg`). A tömeg két tizedesjegyre, az ár ezres tagolással jelenjen meg.
5. A fejléc cián, az `Összesen` sor sárga legyen; a tételsorok maradjanak alapszínűek.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| 1,25 kg, 0,8 kg, 10 db | a minta kimenet, összesen 2 971 Ft |
| 2 kg, 1 kg, 30 db | 1 798, 1 190 és 2 685 Ft, összesen 5 673 Ft |
| 0, 0, 0 | minden ár 0 Ft; a tömegek `0,00 kg` alakúak |
| A paradicsom árának kiírásából elhagyod a `:N0` részt | `1123,75` jelenik meg, ezres tagolás nélkül |
| 100000 kg paradicsom | `89 900 000 Ft`: a szám nem fér el 9 karakteren, a sor eltolódik |
| Tojásnál `10,5` | a program leáll (`FormatException`): a darabszám egész |

**Továbbfejlesztési lehetőségek:**

- Árulj egy negyedik terméket is.
- Ha az összeg eléri az 5000 forintot, írj ki egy 5%-os kedvezmény sort és a fizetendő összeget.
- Kérd be, mennyit fizet a vevő, és írd ki a visszajárót.

> **Háttér: mi a .NET, és mi történik a programoddal?**
>
> A C# a nyelv, amelyen írsz. A .NET az, ami a programodat futtatja, és amiből építkezel. Három része van:
>
> - a **futtatókörnyezet** (runtime) elindítja a programot, és futás közben felügyeli;
> - az **osztálykönyvtár** (class library) kész építőelemeket ad: ilyen a `Console`, a `Math` és a szövegek minden művelete;
> - a **fejlesztőkészlet** (SDK) tartalmazza a fordítót.
>
> A fordító a `Program.cs` fájlból nem közvetlenül a processzor utasításait állítja elő, hanem egy **köztes kódot** (intermediate language, IL). Ez van a `bin` mappa `.dll` fájljában; a mellette lévő `.exe` csak elindítja. Indításkor a futtatókörnyezet a köztes kódot annak a gépnek az utasításaira fordítja, amelyiken éppen fut (JIT, just-in-time fordítás). Ezért futhat ugyanaz a lefordított program Windowson, Linuxon és macOS-en is.
>
> Az út tehát: **forráskód** (`Program.cs`) → fordító → **köztes kód** (`.dll`) → futtatókörnyezet → **a gép utasításai**.
>
> A .NET-re nem csak konzolos program készülhet: ugyanezzel a nyelvvel írható asztali (Windows Forms, WPF), webes (ASP.NET) és mobilalkalmazás (.NET MAUI) is, és a Unity játékmotor programnyelve is a C#.
>
> Bővebben: [Bevezetés a .NET-be](https://learn.microsoft.com/dotnet/core/introduction), [A .NET támogatási szabályzata](https://dotnet.microsoft.com/platform/support/policy/dotnet-core)

---

## 1.5 Évfolyamkirándulás

**Cél:** az évfolyam kirándulni megy. Egy buszon 45 hely van, a szállás négyágyas szobáiban 4 ágy. A program bekéri a diákok számát, és kiírja: hány busz telik meg és hány diák marad; hány busz kell összesen; hány szoba kell, és hány ágy marad üresen; és átlagosan hány diák ül egy buszon.

**Minta kimenet:**

```text
Hány diák megy? «103»
Teli busz: 2, a maradék: 13 diák
Busz összesen: 3
Szoba: 26, üres ágy: 1
Egy buszra átlagosan: 34,33 diák (egész osztással: 34)
```

> **Új elem: egész osztás és maradék**
>
> - Ha két **egész** számot osztasz, az eredmény is egész: a tört rész levágódik. `17 / 5` → `3`, `7 / 2` → `3`, `-7 / 2` → `-3`.
> - A `%` a **maradék**: `17 % 5` → `2`.
> - Ha legalább az egyik szám `double`, az osztás tört eredményt ad: `7 / 2.0` → `3,5`.
> - Egész változóból így lesz `double` az osztás előtt: `(double)students / SeatsPerBus`. Ez a **típuskényszerítés** (cast). A zárójel helye számít: a `(double)(students / SeatsPerBus)` már az egész osztás eredményét alakítja át, vagyis 103 diáknál `2`.
> - A műveletek balról jobbra haladnak: `10 / 4 * 2.0` → `4`, mert előbb a `10 / 4` egész osztás fut le, és `2` lesz.
>
> Bővebben: [Aritmetikai operátorok](https://learn.microsoft.com/dotnet/csharp/language-reference/operators/arithmetic-operators), [Egész szám aritmetika](https://csharptutorial.hu/docs/hellovilag-hellocsharp/3-alkalmazaskeszites-alapjai/egesz-szam-aritmetika/)

> **Új elem: kerekítés**
>
> | Kód | Eredmény | Mit csinál? |
> |---|---|---|
> | `Math.Ceiling(2.01)` | `3` | felfelé kerekít |
> | `Math.Floor(2.99)` | `2` | lefelé kerekít |
> | `Math.Round(3.5)` | `4` | a legközelebbi egészre kerekít |
> | `Math.Round(2.5)` | `2` | ,5-nél a **páros** szomszéd felé kerekít (bankári kerekítés, banker's rounding) |
> | `Math.Round(2.5, MidpointRounding.AwayFromZero)` | `3` | ,5-nél felfelé kerekít, ahogy az iskolában tanultad |
> | `(int)3.99` | `3` | levágja a tört részt; `(int)-3.99` → `-3` |
>
> A `Math.Ceiling` eredménye `double`. Ha `int` változóba teszed, alakítsd át: `int buses = (int)Math.Ceiling((double)students / SeatsPerBus);`.
>
> Bővebben: [Math.Ceiling](https://learn.microsoft.com/dotnet/api/system.math.ceiling), [Math.Round](https://learn.microsoft.com/dotnet/api/system.math.round), [Matematika](https://csharptutorial.hu/docs/hellovilag-hellocsharp/3-alkalmazaskeszites-alapjai/matematika/)

**Működés:**

1. Két konstans: a busz helyeinek száma (45) és a szoba ágyainak száma (4).
2. Kérd be a diákok számát egy `int` változóba.
3. A teli buszok száma egész osztás, a maradék diákoké `%`.
4. A szükséges buszok és szobák számát felfelé kerekítéssel kapod. Az üres ágyak száma: szobák × ágyak − diákok.
5. Az átlagos létszám `double` legyen, két tizedesjeggyel kiírva. Mellé írd ki az egész osztás eredményét is, hogy lásd a különbséget.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| 103 diák | a minta kimenet |
| 90 diák | pontosan 2 busz, a maradék 0; 23 szoba, 2 üres ágy; átlag 45,00. Ha itt 3 busz jön ki, rosszul kerekítesz |
| 44 diák | 0 teli busz, a maradék 44; 1 busz; 11 szoba, 0 üres ágy |
| A `Math.Ceiling` zárójelében elhagyod a `(double)` részt | 103 diáknál 2 busz: 13 diák otthon marad |
| 0 diák | a program az átlagnál leáll: `DivideByZeroException` (egészet nullával osztani nem lehet). Ezt a 02. fejezetben elágazással kivédheted |

**Továbbfejlesztési lehetőségek:**

- Minden megkezdett 15 diák mellé kell egy kísérő tanár, és ők is buszon ülnek. Hány busz kell így?
- A kirándulás teljes költsége 1 850 000 Ft. Mennyit fizet egy diák? (Pénz: `decimal`.)
- Írd ki, hány szobában lesz négy diák, és hányban kevesebb.

---

## 1.6 Hibás bemenet

**Cél:** a program megkérdezi, hány éves vagy, és kiírja, hány éves leszel jövőre. Ha a felhasználó nem egész számot ír be, a program nem áll le, hanem megmondja, mi a baj.

**Minta kimenet:**

```text
Hány éves vagy? «16»
Jövőre 17 éves leszel.
```

<!-- színek: 2:1-49 piros -->
```text
Hány éves vagy? «tizenhat»
Ezt nem tudom egész számként értelmezni: tizenhat
```

A hibaüzenet piros.

> **Új elem: kivétel (exception)**
>
> Írd meg először `int.Parse` segítségével, és írj be szöveget. A program leáll; Ctrl+F5-tel indítva ezt látod:
>
> ```text
> Hány éves vagy? «tizenhat»
> Unhandled exception. System.FormatException: The input string 'tizenhat' was not in a correct format.
>    at System.Number.ThrowFormatException[TChar](ReadOnlySpan`1 value)
>    ...
> ```
>
> Ez egy **kivétel** (exception): futás közbeni hiba, amelyet a program nem kezelt le, ezért leállt. F5-tel indítva a Visual Studio megáll a hibás sornál, és egy kis ablakban mutatja ugyanezt (*Exception Unhandled*). A gyakoriak:
>
> - `FormatException`: a szöveg nem szám (`"alma"`, üres szöveg, `"3,5"` az `int.Parse` számára);
> - `OverflowException`: a szám túl nagy a típushoz (`"99999999999"` az `int` számára);
> - `DivideByZeroException`: egész szám osztása nullával.
>
> A fordító ezeket nem tudja előre jelezni, mert csak futás közben derül ki, mit gépel a felhasználó.

> **Új elem: `TryParse` és egy egyszerű elágazás**
>
> ```csharp
> string text = Console.ReadLine();
> if (int.TryParse(text, out int age))
> {
>     // sikerült: az age változóban a szám van
> }
> else
> {
>     // nem sikerült: az age értéke 0
> }
> ```
>
> - Az `int.TryParse` **megpróbálja** számmá alakítani a szöveget. Nem áll le: `true` értéket ad, ha sikerült, `false` értéket, ha nem. Az igaz-hamis érték típusa a `bool`.
> - Az `out int age` azt jelenti: a metódus ebbe az új változóba teszi az eredményt.
> - Az `if` után zárójelben áll a feltétel. Ha igaz, az első kapcsos zárójeles blokk fut le, egyébként az `else` utáni. Az elágazásról részletesen a 02. fejezet szól.
> - A `double.TryParse` és a `decimal.TryParse` ugyanígy működik.
>
> Bővebben: [Int32.TryParse](https://learn.microsoft.com/dotnet/api/system.int32.tryparse), [Kivételek](https://learn.microsoft.com/dotnet/csharp/fundamentals/exceptions/)

**Működés:**

1. Írd meg a programot `int.Parse` segítségével, és próbáld ki a táblázat hibás bemeneteivel. Figyeld meg, melyik kivétel melyik bemenetnél jön.
2. Írd át `int.TryParse` segítségével: a bekért szöveget előbb tedd egy `string` változóba, utána alakítsd át.
3. A hibaüzenet legyen piros, és szerepeljen benne, amit a felhasználó beírt. Utána állítsd vissza az alapszínt.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| 16 | `Jövőre 17 éves leszel.` |
| `tizenhat` | piros hibaüzenet, és a program rendben véget ér |
| Csak Entert nyomsz | hibaüzenet (az üres szöveg sem szám) |
| ` 16 ` (szóközzel előtte és utána) | `Jövőre 17 éves leszel.`: a szám körüli szóköz nem baj |
| 16,5 | hibaüzenet: a program egész számot vár |
| 99999999999 | hibaüzenet; `int.Parse` esetén `OverflowException` |

**Továbbfejlesztési lehetőségek:**

- Kérd be a magasságodat méterben (`double.TryParse`), és írd ki centiméterben.
- Kérd be a születési éved, és írd ki, hány éves leszel idén. Az aktuális év: `DateTime.Now.Year`.
- Ha a szám negatív, az sem jó életkor. Mit kellene ehhez a programba írni? (A 02. fejezetben megoldod.)

---

## 1.7 Biciklitúra

**Cél:** baráti társasággal biciklitúrára mentek. A program bekéri a táv hosszát, a tervezett átlagsebességet és a létszámot, majd kiírja a menetidőt órában és percben, a szükséges vizet (fejenként óránként 0,5 liter) és azt, hány 0,75 literes kulacs kell hozzá. Ez a fejezet záró feladata: a fejezet szinte minden új eleme kell hozzá.

**Minta kimenet:**

```text
Táv (km): «42,5»
Átlagsebesség (km/h): «17»
Hányan mentek? «4»
Menetidő: 2 óra 30 perc
Víz összesen: 5,0 liter
Kulacs (0,75 l): 7 db
```

<!-- színek: 4:1-66 piros -->
```text
Táv (km): «42.5»
Átlagsebesség (km/h): «17»
Hányan mentek? «4»
Hibás adat: a táv és a sebesség szám, a létszám egész szám legyen.
```

A hibaüzenet piros.

> **Új elem: több feltétel együtt (`&&`)**
>
> ```csharp
> if (double.TryParse(distanceText, out double distance)
>     && double.TryParse(speedText, out double speed))
> {
>     …
> }
> ```
>
> Az `&&` (és) akkor igaz, ha mindkét oldala igaz. Ha a bal oldala már hamis, a jobb oldalát ki sem értékeli. Így egyetlen feltétellel ellenőrizheted, hogy minden bemenet jó-e.

**Működés:**

1. Két konstans: a fejenkénti óránkénti vízmennyiség (0,5) és a kulacs mérete (0,75).
2. Kérd be a három adatot három `string` változóba.
3. Egyetlen `if` feltételben alakítsd át mindhármat `TryParse` segítségével (a táv és a sebesség `double`, a létszám `int`). Ha bármelyik hibás, az `else` ágban írj piros hibaüzenetet.
4. A menetidő órában: táv / sebesség. Váltsd át percre, kerekítsd egészre, és bontsd órára és percre egész osztással és maradékkal.
5. A víz: létszám × 0,5 × menetidő órában, egy tizedesjegyre kiírva. A kulacsok száma felfelé kerekítve.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| 42,5 km, 17 km/h, 4 fő | 2 óra 30 perc, 5,0 liter, 7 kulacs |
| 30 km, 20 km/h, 4 fő | 1 óra 30 perc, 3,0 liter, pontosan 4 kulacs (határeset: nem 5) |
| 25 km, 15 km/h, 2 fő | 1 óra 40 perc, 1,7 liter, 3 kulacs |
| A távot ponttal írod: `42.5` | piros hibaüzenet: magyar beállítású gépen a pont nem tizedesjel |
| A létszám `négy` | piros hibaüzenet |
| Sebesség 0 | értelmetlen eredmény (például `Víz összesen: ∞ liter`): a `double` nullával osztva végtelen. Ezt a 02. fejezetben elágazással kiszűröd |

**Továbbfejlesztési lehetőségek:**

- Minden teljes órányi kerekezés után 15 perc pihenő jár. Írd ki a teljes időt a pihenőkkel együtt.
- Kérd be a kulacs méretét is.
- Számold ki, hány kalóriát égetnek el összesen, ha egy ember óránként átlagosan 450 kalóriát használ el.

> **Háttér: hogyan készül a szoftver?**
>
> Egy igazi program nem egy ülésben születik. A munka lépései nagyjából mindig ugyanazok: a követelmények összegyűjtése (mit tudjon?), tervezés (hogyan épüljön fel?), megvalósítás (kódolás), tesztelés (jól működik-e?), üzembe helyezés, karbantartás. A fejlesztési modellek abban különböznek, hogyan követik egymást ezek a lépések.
>
> | Modell | A lényege | Mikor jó? |
> |---|---|---|
> | Vízesés (waterfall) | a lépések egyszer, egymás után következnek; a következő akkor indul, amikor az előző kész | ha a követelmények előre pontosan ismertek, és nem változnak |
> | Spirál (spiral) | a program több körben készül; minden kör a kockázatok felmérésével indul, és egy kipróbálható változattal (prototípussal) zárul | nagy, kockázatos fejlesztéseknél |
> | Agilis (agile) | rövid, néhány hetes körök; minden kör végén működő program áll, a megrendelő kipróbálja, és a visszajelzése alakítja a következő kört | ha a követelmények menet közben tisztulnak; a mai projektek többsége ilyen |
> | Folyamatos integráció és szállítás (CI/CD) | minden módosítást automatikus fordítás és tesztelés követ; ami átment, rövid időn belül a felhasználókhoz kerülhet | ha a program gyakran frissül; az agilis munka kiegészítője |
>
> A jegyzet feladatai kicsiben ugyanezt az utat járják: a **Cél** a követelmény, a **Működés** a terv, a kódolás a megvalósítás, az **Ellenőrizd** táblázat a teszt, a **Továbbfejlesztési lehetőségek** a következő kör.

---

## Összefoglalás

- Új projekt: *Console App*, **.NET 10.0**. A program a `Program.cs` első sorától fut. Az első sor: `#nullable disable`.
- A projekt mappájában a `Program.cs` a forráskód, a `.csproj` a projekt beállításai, a `.slnx` a megoldás. A `bin` és az `obj` mappa a fordításkor készül, bármikor újra előállítható.
- Futtatás előtt a fordító ellenőrzi a programot; fordítási hibánál nem indul el. Az Error List első hibájával kezdd.
- Kiírás: `Console.WriteLine` (új sort kezd), `Console.Write` (nem kezd új sort). Bekérés: `Console.ReadLine()`, amely mindig szöveget ad.
- Szín: `Console.ForegroundColor = ConsoleColor.Yellow;`, vissza az alapszínre: `Console.ResetColor();`. A beállított szín megmarad, amíg át nem állítod. Cián a keret és a fejléc, sárga a legfontosabb adat, zöld a siker, piros a hiba.
- Minden változónak típusa van, és az nem változik: `string`, `int`, `double`, `decimal` (pénz), `bool`. A kódban a tizedesjel pont, a `decimal` szám végén `m` áll. A konstans (`const`) nem változik, a neve PascalCase.
- Egész számra `int` (ha kevés: `long`), tört számra `double`, pénzre `decimal`. Kisebb típusból nagyobba a fordító magától átalakít (bővítő átalakítás), visszafelé nem.
- Interpoláció: `$"…{x}…"`; formázás: `{x:F2}`, `{x:N0}`, igazítás: `{x,10}`, `{x,-10}`.
- Két egész hányadosa egész (`7 / 2` → `3`), a maradék `%`. Tört osztás: `(double)a / b`. Felfelé kerekítés: `(int)Math.Ceiling(…)`. A `Math.Round` ,5-nél a páros felé kerekít.
- Szöveg számmá: `int.Parse` (hibás bemenetnél leáll), `int.TryParse(text, out int n)` (nem áll le, `true` vagy `false`). A felhasználó magyar beállítású gépen tizedesvesszőt gépel.
- A szerkesztő eszközei: kódkiegészítés (Tab), átnevezés (kétszer Ctrl+R), formázás (Ctrl+K, Ctrl+D), ugrás a definícióra (F12).

A fejezet mintái egy programban:

```csharp
#nullable disable
const decimal TicketPrice = 2490m;   // konstans: egy helyen, beszédes névvel
const int SeatsPerRow = 12;

Console.Write("Neved: ");
string name = Console.ReadLine();                     // a bekért adat mindig szöveg
Console.Write("Hány jegyet kérsz? ");
string countText = Console.ReadLine();

if (int.TryParse(countText, out int count))           // átalakítás leállás nélkül
{
    decimal total = count * TicketPrice;              // pénz: decimal
    int fullRows = count / SeatsPerRow;               // egész osztás
    int extraSeats = count % SeatsPerRow;             // maradék
    int rows = (int)Math.Ceiling((double)count / SeatsPerRow);   // felfelé kerekítés
    Console.ForegroundColor = ConsoleColor.Yellow;    // sárga: a legfontosabb adat
    Console.WriteLine($"{name}: {count} jegy, {total:N0} Ft");
    Console.ResetColor();                             // vissza az alapszínre
    Console.WriteLine($"Teli sor: {fullRows}, és még {extraSeats} szék");
    Console.WriteLine($"Összesen {rows} sorba kerültök.");
}
else
{
    Console.ForegroundColor = ConsoleColor.Red;       // piros: hiba
    Console.WriteLine($"Ez nem egész szám: {countText}");
    Console.ResetColor();
}
```

A program kimenete:

<!-- színek: 3:1-30 sárga -->
```text
Neved: «Kiss Dorka»
Hány jegyet kérsz? «27»
Kiss Dorka: 27 jegy, 67 230 Ft
Teli sor: 2, és még 3 szék
Összesen 3 sorba kerültök.
```

## Mit ír ki?

Előbb gondold végig papíron, utána futtasd le (magyar beállítású gépen).

**1.**

```csharp
int a = 17;
int b = 5;
Console.WriteLine($"A: {a / b}");
Console.WriteLine($"B: {a % b}");
Console.WriteLine($"C: {a / 2.0}");
Console.WriteLine($"D: {(double)a / b}");
Console.WriteLine($"E: {(double)(a / b)}");
Console.WriteLine($"F: {a / b * b + a % b}");
double c = a;
Console.WriteLine($"G: {c / b}");
```

**2.**

```csharp
string x = "12";
int y = 3;
Console.WriteLine($"A: {x + y}");
Console.WriteLine($"B: {int.Parse(x) + y}");
Console.WriteLine("C: " + y + y);
Console.WriteLine("D: " + (y + y));
Console.WriteLine($"E: {x.Length + y}");
Console.WriteLine($"F: [{y,4}][{x,-4}]");
```

**3.**

```csharp
double price = 2.5;
Console.WriteLine($"A: {(int)price}");
Console.WriteLine($"B: {Math.Ceiling(price)}");
Console.WriteLine($"C: {price * 2:F2}");
Console.WriteLine($"D: {int.TryParse("2,5", out int n)} {n}");
Console.WriteLine($"E: {double.TryParse("2,5", out double d)} {d}");
Console.WriteLine($"F: {0.1 + 0.2 == 0.3}");
Console.WriteLine($"G: {0.1m + 0.2m == 0.3m}");
```

**4.** Itt nem az a kérdés, mit ír ki a program, hanem az, hogy melyik betű milyen színű.

```csharp
Console.ForegroundColor = ConsoleColor.Red;
Console.Write("A ");
Console.ForegroundColor = ConsoleColor.Green;
Console.Write("B ");
Console.WriteLine("C");
Console.ResetColor();
Console.WriteLine("D");
```

## Kapott program: pizzarendelés

A `ch01-pizza.cs` fájl a jegyzet `given-programs` mappájában van. Készíts új projektet, a program szövegét másold a `Program.cs` fájlba, és futtasd le, mielőtt bármit átírsz.

```csharp
// Kapott program az 1. fejezethez: pizzarendelés az osztálybulira.
#nullable disable
const int SlicesPerPizza = 8;
const decimal PizzaPrice = 4290m;
const decimal DeliveryFee = 990m;

Console.Write("Hányan lesztek? ");
int people = int.Parse(Console.ReadLine());
Console.Write("Hány szeletet eszik egy ember? ");
int slicesEach = int.Parse(Console.ReadLine());

int slices = people * slicesEach;
int pizzas = slices / SlicesPerPizza;
decimal total = pizzas * PizzaPrice + DeliveryFee;

Console.WriteLine($"Szelet összesen: {slices}");
Console.WriteLine($"Pizza: {pizzas} db");
Console.WriteLine($"Fizetendő: {total} Ft");
Console.WriteLine($"Fejenként: {total / people} Ft");
```

**Előbb értsd meg:**

1. Hol kell átírni a programot, ha drágul a pizza? Miért csak egy helyen?
2. Futtasd 26 fővel és fejenként 3 szelettel. Hány pizzát rendel a program, és hány kellene valójában? Melyik sor a hibás, és miért?
3. Miért ilyen hosszú a fejenkénti összeg? Milyen típusú a `total / people` eredménye?
4. Mi történik, ha 0 főt írsz be? És ha a létszám helyére betűt?

**Módosítsd:**

1. Javítsd ki a pizzák számát: mindenkinek jusson elég szelet.
2. Írd ki, hány szelet marad meg.
3. Az összegek ezres tagolással, tizedesjegy nélkül jelenjenek meg. A fejenkénti összeget kerekítsd **felfelé** egész forintra (a `Math.Ceiling` a `decimal` értéket is kerekíti).
4. Hibás bemenetre a program ne álljon le, hanem írjon piros hibaüzenetet (`TryParse`).
5. A fizetendő összeg sora legyen sárga.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Az eredeti program, 26 fő, 3 szelet | 78 szelet, 9 pizza, `39600 Ft`, fejenként `1523,0769230769230769230769231 Ft` |
| A módosított program, 26 fő, 3 szelet | 10 pizza, 2 szelet marad, `43 890 Ft`, fejenként `1 689 Ft` |
| 5 fő, 3 szelet | 2 pizza, 1 szelet marad, `9 570 Ft`, fejenként `1 914 Ft` |
| 24 fő, 2 szelet | pontosan 6 pizza, 0 szelet marad (határeset), `26 730 Ft`, fejenként `1 114 Ft` |
| A létszám `öt` | piros hibaüzenet |

## Gyakorló feladatok

1. **Postacím.** Kérd be az irányítószámot, a település nevét, a közterület nevét és jellegét (utca, tér, út), valamint a házszámot, és írd ki a címet egy sorban: `1234 Mintaváros, Fő utca 1.`
2. **Szobafestés.** Kérd be a szoba két oldalának hosszát és a falak magasságát méterben. Egy liter festék 8 m² falra elég, két rétegben festesz, a festék 2,5 literes dobozban kapható. Hány doboz kell? (Az ajtót és az ablakot ne vond le.) Például 4 × 3,5 m-es, 2,7 m magas szobához 5 doboz.
3. **Mértékegységek.** Kérj be egy sebességet km/h-ban, és írd ki m/s-ban két tizedesjegyre (osztás 3,6-tal; 50 km/h → 13,89 m/s). Kérj be egy hőmérsékletet Celsius-fokban, és írd ki Fahrenheitben (`C × 9 / 5 + 32`) és kelvinben (`C + 273,15`) egy tizedesjegyre. Mi a különbség, ha a Fahrenheit-értéket formázás nélkül írod ki?
4. **Kölcsönbringa.** A városi kölcsönbringa díja minden megkezdett fél óra után 450 Ft. Kérd be, hány percig bicikliztél, és írd ki a díjat sárgával. (65 perc → 3 fél óra → 1 350 Ft; 60 perc → 900 Ft.)
5. **Hordó és kancsó.** Kérd be egy hordó és egy kancsó térfogatát egész literben. Hány teli kancsó mérhető ki a hordóból, és mennyi víz marad benne? Mennyi a két térfogat hányadosa két tizedesjegyre? (180 és 7 liter: 25 kancsó, 5 liter marad, a hányados 25,71.)
6. **Bankjegyautomata.** Az automatából legfeljebb 300 000 forint vehető fel 10 000, 5 000 és 1 000 forintos címletekben. Kérj be egy ezerrel osztható összeget, és írd ki, melyik címletből hány darab kell, ha a lehető legkevesebb bankjegyet akarjuk kiadni. (287 000 Ft: 28 db 10 000-es, 1 db 5 000-es, 2 db 1 000-es.)
7. **Üzemidő.** Kérd be egy gép üzemidejét másodpercben, és írd ki nap, óra, perc, másodperc formában. (200 000 másodperc: 2 nap 7 óra 33 perc 20 másodperc.) Próbáld ki 3 000 000 000 másodperccel is: mi történik, és melyik típussal javítható? (34 722 nap 5 óra 20 perc 0 másodperc.)
8. **Utazási költségtérítés.** Kérd be a megtett utat km-ben, az autó fogyasztását literben 100 km-en és az üzemanyag literenkénti árát; mindhárom lehet tört szám. Az üzemanyagköltség: út × fogyasztás × ár / 100. A térítés 100 km-ig az üzemanyagköltség, ennél hosszabb útnál ehhez hozzájön a megtett út 25-szöröse forintban (`if (distance > 100)`). Írd ki címmel, rendezett formában: a cím cián, a térítés összege sárga legyen. (230 km, 6,8 l, 612,9 Ft/l: 15 336 Ft.)
9. **Zsebpénz.** Kérd be a heti zsebpénzt és egy kinézett fülhallgató árát. Hány hét alatt gyűlik össze az ára, és mennyi pénz marad utána? (Heti 3500 Ft, 24 990 Ft-os fülhallgató: 8 hét, 3 010 Ft marad.)
10. **Recept.** Egy palacsintarecept 4 főre szól: 300 g liszt, 0,5 l tej, 2 tojás. Kérd be a létszámot, és írd ki, mennyi kell az egyes hozzávalókból. A tojások számát kerekítsd felfelé. (6 főre: 450 g liszt, 0,75 l tej, 3 tojás.)

> **Vizsgaszemmel.** Ez a fejezet minden későbbi feladat alapja: a vizsgán ezek a lépések már gondolkodás nélkül kell, hogy menjenek.
>
> - **Kiírás minta szerint:** a vizsgafeladatok jellemzően megadják, milyen formában kell kiírni az eredményt (szöveg, mértékegység, tizedesjegyek száma). Tartsd be pontosan; erre való az interpoláció és a formázás (`F2`, `N0`).
> - **Bekérés:** a konzolos részben jellemzően van olyan részfeladat, amely egy adatot kér be a felhasználótól (például egy nevet vagy egy számot), és arra válaszol. A bekért adat szöveg: ha szám kell, alakítsd át.
> - **Egész osztás:** a hibás átlag leggyakoribb oka. Ha tört eredményt vársz, legalább az egyik oldal legyen `double`.
> - **Fordítási hiba:** a vizsgán senki nem mondja meg, mi a baj. Olvasd el az Error List első sorát, és azzal kezdd.
> - **Szín:** a vizsgafeladatok mintája jellemzően egyszínű. A szín ott ráadás: előbb a kimenet szövege és a számok legyenek pontosak.

<!-- pdf-page-break -->

# 02 – Elágazások és ciklusok; hibakeresés lépésenként

| | |
|---|---|
| **Témakör** | elágazás (`if`, `else if`, `else`); összehasonlító és logikai operátorok (`&&`, `\|\|`, `!`); `switch` kifejezés és utasítás, relációs minta; feltételes operátor (`?:`); számlálós ciklus (`for`), elöl- és hátultesztelő ciklus (`while`, `do`–`while`); a változó hatóköre; bemenet ellenőrzése ciklusban; véletlenszám (`Random.Shared`); egymásba ágyazott ciklusok; a hiba három fajtája, hibakeresés töréspontokkal |
| **Előfeltétel** | 01. fejezet: változók és típusok, `TryParse`, formázott és színes kiírás |
| **Törzsfeladatok** | 2.1, 2.2, 2.3, 2.4, 2.5, 2.7 |
| **Becsült idő** | kb. 10 tanóra |
| **Forrás** | a 2.1, 2.2, 2.4, 2.5, 2.6 és 2.8 feladat, a kapott program és a gyakorló feladatok Molnár Judit Zita feladatai alapján készültek |

Az 1. fejezet programjai felülről lefelé, minden sort pontosan egyszer hajtottak végre. Ebben a fejezetben a program dönt (elágazás), és ismétel (ciklus). Ezzel már olyan programot is írhatsz, amely addig kérdez, amíg jó választ nem kap, vagy egy egész táblázatot kiír néhány sorból. A fejezet végén megtanulod azt is, hogyan nézz bele a futó programba, amikor nem azt csinálja, amit vársz.

**Olvasnivaló a fejezethez** (csharptutorial.hu, *Helló C#! Helló Világ!*): [Operátorok](https://csharptutorial.hu/docs/hellovilag-hellocsharp/2-a-nyelv-alapjai/operatorok/), [Boole Algebra](https://csharptutorial.hu/docs/hellovilag-hellocsharp/2-a-nyelv-alapjai/boole-algebra/), [A C# nyelv alapelemei](https://csharptutorial.hu/docs/hellovilag-hellocsharp/2-a-nyelv-alapjai/a-c-nyelv-alapelemei/), [Matematika](https://csharptutorial.hu/docs/hellovilag-hellocsharp/3-alkalmazaskeszites-alapjai/matematika/).

---

## 2.1 Témazáró értékelése

**Cél:** a program bekéri egy témazáró dolgozat pontszámát (0–100), és kiírja az érdemjegyet számmal és szövegesen. A ponthatárok: 0–42 elégtelen, 43–57 elégséges, 58–72 közepes, 73–87 jó, 88–100 jeles.

**Minta kimenet:**

```text
Pontszám (0–100): «73»
Jegy: 4 (jó)
```

<!-- színek: 2:1-34 piros -->
```text
Pontszám (0–100): «101»
A pontszám 0 és 100 között legyen.
```

A hibaüzenet piros.

> **Új elem: elágazás és összehasonlítás**
>
> ```csharp
> if (!int.TryParse(text, out int points))
> {
>     Console.WriteLine($"Ez nem egész szám: {text}");
> }
> else if (points < 0 || points > 100)
> {
>     Console.WriteLine("A pontszám 0 és 100 között legyen.");
> }
> else
> {
>     …
> }
> ```
>
> - Az elágazás ágai közül **legfeljebb egy** fut le: az első, amelynek a feltétele igaz. Ha egyik sem igaz, az `else` ág.
> - Összehasonlítás: `==` (egyenlő), `!=` (nem egyenlő), `<`, `<=`, `>`, `>=`. Az eredményük `bool`. Az egyenlőség két egyenlőségjel: az egy `=` értékadás.
> - Logikai műveletek: `&&` (és), `||` (vagy), `!` (nem). A `!int.TryParse(…)` akkor igaz, ha az átalakítás **nem** sikerült.
> - A kapcsos zárójel egyetlen utasításnál is kötelező a jegyzet programjaiban: így nem csúszik el, melyik sor tartozik az ághoz.
>
> Bővebben: [if utasítás](https://learn.microsoft.com/dotnet/csharp/language-reference/statements/selection-statements), [Operátorok](https://csharptutorial.hu/docs/hellovilag-hellocsharp/2-a-nyelv-alapjai/operatorok/)

> **Új elem: `switch` kifejezés**
>
> Ha egy értékből egy másik érték lesz, a `switch` kifejezés (switch expression) rövidebb, mint az `if`–`else if` lánc:
>
> ```csharp
> int grade = points switch
> {
>     >= 88 => 5,
>     >= 73 => 4,
>     >= 58 => 3,
>     >= 43 => 2,
>     _ => 1,
> };
>
> string gradeText = grade switch
> {
>     5 => "jeles",
>     4 => "jó",
>     …
>     _ => "elégtelen",
> };
> ```
>
> - A sorokat a program felülről lefelé nézi, és az **első** illeszkedő sor értékét adja. Ezért a ponthatárok csökkenő sorrendben állnak: a `>= 88` sor után a `>= 73` sor már csak a 73–87 pontot kapja meg.
> - A `>= 88` egy **relációs minta** (relational pattern), az `5` egy konstans minta. A `_` minden másra illeszkedik; enélkül a fordító figyelmeztet, hogy nem minden esetre van érték (`CS8509`).
> - A végén pontosvessző áll, mert az egész egyetlen értékadás.
>
> Bővebben: [switch kifejezés](https://learn.microsoft.com/dotnet/csharp/language-reference/operators/switch-expression), [Minták](https://learn.microsoft.com/dotnet/csharp/language-reference/operators/patterns)

**Működés:**

1. Kérd be a pontszámot szövegként.
2. Ha nem egész szám, vagy nem 0 és 100 közötti, írj piros hibaüzenetet (`if`, `else if`).
3. Egyébként határozd meg a jegyet `switch` kifejezéssel, relációs mintákkal.
4. A jegyből egy második `switch` kifejezés készítse el a szöveget, és írd ki mindkettőt.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| 73 | `Jegy: 4 (jó)` |
| 87, illetve 88 | 4 (jó), illetve 5 (jeles): a határ két oldala |
| 42, illetve 43 | 1 (elégtelen), illetve 2 (elégséges) |
| 57, 58 és 72 | 2, 3 és 3 |
| 0 és 100 | 1 (elégtelen) és 5 (jeles) |
| 101 és −1 | `A pontszám 0 és 100 között legyen.` (pirossal) |
| `hetven` | `Ez nem egész szám: hetven` (pirossal) |
| A relációs mintákat növekvő sorrendbe írod (`>= 43` először) | fordítási hiba: `CS8510: The pattern is unreachable`. A `>= 58` sorhoz sosem jutna el a program, mert minden ilyen pontszámot már a `>= 43` sor elvisz |

**Továbbfejlesztési lehetőségek:**

- Írd meg a jegy kiszámítását `if`–`else if` lánccal is, és hasonlítsd össze a kettőt.
- Írd ki azt is, hány pont hiányzott a következő jegyhez (jelesnél ne írj ki semmit).
- A ponthatárok legyenek konstansok.

> **Háttér: igaz vagy hamis: George Boole**
>
> Az `if` feltétele kétféle lehet: igaz (`true`) vagy hamis (`false`). Az ilyen értékekkel való számolást George Boole angol matematikus írta le a 19. század közepén; a fő műve 1854-ben jelent meg. Nála az „és”, a „vagy” és a „nem” ugyanolyan művelet, mint a számoknál az összeadás és a szorzás. Az ő nevét őrzi a `bool` típus.
>
> Boole még nem gondolhatott számítógépre. A kapcsolatot Claude Shannon amerikai mérnök találta meg 1937-ben: megmutatta, hogy a kapcsolókból épített áramkörök éppen Boole szabályai szerint működnek. A mai processzorok is ilyen igaz–hamis kapcsolók milliárdjaiból állnak.

---

## 2.2 Szökőév

**Cél:** a program bekér egy évszámot, és megmondja, szökőév-e, és hány napos abban az évben a február. A szabály: szökőév minden néggyel osztható év, kivéve a százzal is oszthatókat; a 400-zal osztható évek viszont szökőévek. A végén összeveti az eredményt a .NET beépített metódusával.

**Minta kimenet:**

```text
Évszám: «2024»
2024 szökőév, a február 29 napos.
A DateTime.IsLeapYear szerint: True
```

```text
Évszám: «1900»
1900 nem szökőév, a február 28 napos.
A DateTime.IsLeapYear szerint: False
```

> **Új elem: összetett feltétel**
>
> ```csharp
> bool isLeap = (year % 4 == 0 && year % 100 != 0) || year % 400 == 0;
> ```
>
> - A „néggyel osztható” C#-ban: `year % 4 == 0` (a maradék nulla).
> - A `&&` erősebben köt, mint a `||`, ahogy a szorzás az összeadásnál. A zárójel itt nem kötelező, de olvashatóbbá teszi a feltételt, ezért kiírjuk.
> - A feltétel eredménye `bool`: eltehető egy beszédes nevű változóba, és később többször is használható.
> - A `&&` és a `||` **rövidzáras** (short-circuit): ha az eredmény a bal oldalból már eldől, a jobb oldalt ki sem értékeli. Ezért írható le az 1.7 feladatban egymás után több `TryParse`.
> - A `DateTime.IsLeapYear(year)` a .NET kész metódusa: megmondja egy évszámról, hogy szökőév-e. Itt arra való, hogy a saját eredményedet összevesd vele.

> **Új elem: feltételes operátor (`?:`)**
>
> ```csharp
> int februaryDays = isLeap ? 29 : 28;
> ```
>
> Ha a `?` előtti feltétel igaz, a kifejezés értéke a `:` előtti, egyébként a `:` utáni érték. Két lehetőség közötti választásra rövidebb, mint egy `if`–`else`. Interpolációban zárójelbe kell tenni: `{(isLeap ? "szökőév" : "nem szökőév")}`.
>
> Bővebben: [Feltételes operátor](https://learn.microsoft.com/dotnet/csharp/language-reference/operators/conditional-operator), [DateTime.IsLeapYear](https://learn.microsoft.com/dotnet/api/system.datetime.isleapyear)

**Működés:**

1. Kérd be az évszámot. Csak 1 és 9999 közötti egész számot fogadj el; ha más jön, írj hibaüzenetet.
2. Számold ki a szabály szerint egy `bool` változóba, hogy szökőév-e.
3. A február napjainak száma feltételes operátorral.
4. Írd ki az eredményt, és alatta a `DateTime.IsLeapYear(year)` értékét.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| 2024 | szökőév, 29 nap, `True` |
| 2026 | nem szökőév, 28 nap, `False` |
| 1900 | nem szökőév (osztható 100-zal, de 400-zal nem) |
| 2000 | szökőév (osztható 400-zal) |
| 2100 | nem szökőév |
| 0, illetve 10000 | hibaüzenet; a `DateTime.IsLeapYear` is csak 1 és 9999 között működik |
| A feltételből elhagyod a `\|\| year % 400 == 0` részt | 2000-re a saját eredményed `nem szökőév`, a .NET szerint `True` |

**Továbbfejlesztési lehetőségek:**

- Kérd be a hónap sorszámát is, és írd ki, hány napos az a hónap abban az évben (`switch` kifejezés: `1 or 3 or 5 … => 31`).
- Kérj be két évszámot, és írd ki, hány szökőév van közöttük (ehhez ciklus kell: 2.3).
- Kérd be a születési dátumodat, és írd ki, hogy február 29-én születtél-e.

> **Háttér: a szökőév szabálya és egy híres hiba**
>
> A szökőév mai szabálya 1582 óta érvényes: ekkor vezette be XIII. Gergely pápa a ma is használt naptárat. A Föld valamivel kevesebb, mint 365 és negyed nap alatt kerüli meg a Napot. Ha minden negyedik év szökőév volna, a naptár lassan elcsúszna az évszakokhoz képest. Ezért marad ki a százzal osztható évek közül az, amelyik 400-zal nem osztható: 1900 nem volt szökőév, 2000 az volt.
>
> A szabály második felét könnyű elfelejteni. Az 1980-as évek népszerű táblázatkezelője, a Lotus 1-2-3 az 1900-as évet szökőévnek vette. A Microsoft Excel átvette ezt a viselkedést, hogy a Lotus táblázatai benne is ugyanúgy működjenek. Az Excelben ezért ma is létezik 1900. február 29.

---

## 2.3 Edzésnapló

**Cél:** a program bekéri, hány edzésed volt a héten, majd edzésenként a lefutott kilométert. Kiírja az összes távot, az átlagot és azt, hány legalább 5 km-es edzésed volt.

**Minta kimenet:**

```text
Hány edzésed volt a héten? «4»
1. edzés (km): «5,2»
2. edzés (km): «3,5»
3. edzés (km): «8»
4. edzés (km): «5»
Összesen: 21,7 km
Átlag: 5,4 km
Legalább 5 km-es edzés: 3
```

> **Új elem: számlálós ciklus (`for`)**
>
> ```csharp
> for (int i = 1; i <= count; i++)
> {
>     Console.Write($"{i}. edzés (km): ");
>     …
> }
> ```
>
> A zárójelben három rész áll, pontosvesszővel elválasztva:
>
> 1. **kezdés**: `int i = 1` egyszer fut le, a ciklus előtt;
> 2. **feltétel**: `i <= count` minden kör **előtt** kiértékelődik; ha hamis, a ciklus véget ér (ha már elsőre hamis, a ciklusmag egyszer sem fut le);
> 3. **léptetés**: `i++` minden kör **után** lefut. Az `i++` jelentése `i = i + 1`; a `i--` eggyel csökkent, az `i -= 3` hárommal.
>
> Visszaszámlálás: `for (int i = 3; i >= 1; i--)` → 3, 2, 1.
>
> **Hatókör** (scope): egy változó csak abban a blokkban használható, amelyben létrehoztad, a blokk záró kapcsos zárójeléig. A ciklusváltozó (`i`) hatóköre a ciklus: ha a ciklus után kiírnád, fordítási hiba (`CS0103: The name 'i' does not exist in the current context`). Ugyanez igaz arra a változóra is, amelyet a ciklusmagban vagy egy `if` ágában hozol létre.
>
> Bővebben: [for utasítás](https://learn.microsoft.com/dotnet/csharp/language-reference/statements/iteration-statements#the-for-statement)

> **Új elem: összegzés és számlálás**
>
> ```csharp
> double total = 0;          // a ciklus előtt nulláról indul
> int longRuns = 0;
> …
>     total += km;           // total = total + km
>     if (km >= LongRun)
>     {
>         longRuns++;
>     }
> ```
>
> A gyűjtőváltozót (`total`) és a számlálót (`longRuns`) a ciklus **előtt** hozod létre. Ha a ciklusmagba tennéd, minden körben újra nulláról indulna, és a ciklus után nem is létezne: a hatóköre a ciklusmag volna.

**Működés:**

1. Konstans: a hosszú edzés határa, 5 km.
2. Kérd be az edzések számát.
3. Két változó a ciklus előtt: az összes táv (`double`) és a hosszú edzések száma (`int`).
4. Ciklus 1-től az edzések számáig: kérd be a távot, add hozzá az összeghez, és ha legalább 5 km, növeld a számlálót.
5. A ciklus után írd ki az összeget, az átlagot és a számlálót, egy tizedesjegyre. Ha 0 edzés volt, az átlagot ne írd ki.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| 4 edzés: 5,2; 3,5; 8; 5 | a minta kimenet; az 5 km-es is beleszámít (`>=`) |
| 3 edzés: 5; 4,9; 5,0 | 14,9 km, átlag 5,0 km, 2 hosszú edzés |
| 0 edzés | `Összesen: 0,0 km`, az átlag nem jelenik meg, `Legalább 5 km-es edzés: 0` |
| A ciklus feltétele `i < count` | eggyel kevesebb távot kér |
| A `double total = 0;` sort a ciklusba teszed | fordítási hiba a ciklus utáni kiírásnál (`CS0103`): a `total` hatóköre a ciklusmag, azon kívül nem létezik |

**Továbbfejlesztési lehetőségek:**

- Írd ki a leghosszabb edzést is (szélsőérték: a 06. fejezet témája, de már most megoldható).
- Az edzések számánál és a távnál is kezeld a hibás bemenetet (2.4).
- Írj visszaszámlálót: egy bekért számtól 1-ig írja ki a számokat, a végén `Rajt!`.

> **Háttér: miért éppen `i` a ciklusváltozó neve?**
>
> A ciklusváltozót szinte mindenki `i`-nek hívja, pedig a jegyzet máshol beszédes neveket kér. A szokás két helyről ered. A matematikában az összegek és a sorozatok sorszámát régóta *i*, *j*, *k* jelöli. Az első elterjedt programozási nyelvben, az 1957-es FORTRAN-ban pedig az I, J, K, L, M vagy N betűvel kezdődő nevű változó magától egész szám lett; aki számlálót akart, ezek közül választott.
>
> A szabály azóta eltűnt, a szokás megmaradt. Rövid ciklusban az `i` mindenkinek érthető. Ha a ciklusváltozó többet jelent egy sorszámnál (például `row` és `column`, ha egy táblázat sorain és oszlopain mész végig), adj neki beszédes nevet.

---

## 2.4 Eszközkölcsönzés

**Cél:** egy sportbolt napi 3500 forintért kölcsönöz hótalpat. A program bekéri, hány napra (1–14) és hány darabot (1–5) kérsz, és kiírja a díjat. Hibás bemenetnél nem áll le, és nem is lép tovább: addig kérdez újra, amíg jó választ nem kap.

**Minta kimenet:**

<!-- színek: 2:3-35 piros; 4:3-35 piros; 6:3-35 piros; 9:3-34 piros; 11:3-34 piros -->
```text
Hány napra kéred (1–14)? «0»
  1 és 14 közötti egész számot írj!
Hány napra kéred (1–14)? «15»
  1 és 14 közötti egész számot írj!
Hány napra kéred (1–14)? «hét»
  1 és 14 közötti egész számot írj!
Hány napra kéred (1–14)? «7»
Hány darabot (1–5)? «6»
  1 és 5 közötti egész számot írj!
Hány darabot (1–5)? «0»
  1 és 5 közötti egész számot írj!
Hány darabot (1–5)? «2»
2 db, 7 napra: 49 000 Ft
```

A hibaüzenetek pirosak.

> **Új elem: hátultesztelő ciklus (`do`–`while`)**
>
> ```csharp
> int days;
> bool valid;
> do
> {
>     Console.Write("Hány napra kéred (1–14)? ");
>     valid = int.TryParse(Console.ReadLine(), out days) && days >= 1 && days <= 14;
>     if (!valid)
>     {
>         Console.WriteLine("  1 és 14 közötti egész számot írj!");
>     }
> } while (!valid);
> ```
>
> - A ciklusmag **legalább egyszer** lefut, a feltétel a kör **végén** dől el. Bekérésnél pont ez kell: előbb kérdezni kell, aztán lehet eldönteni, jó-e a válasz.
> - A `days` és a `valid` a ciklus **előtt** jön létre, mert a ciklus után is használod őket; a ciklusmagban létrehozott változót már a ciklus feltétele sem látná, mert az a blokkon kívül áll (hatókör, 2.3). Ezért az `out days` előtt nincs `int`.
> - A `while (!valid);` végén pontosvessző áll.

> **Új elem: elöltesztelő ciklus (`while`)**
>
> ```csharp
> string text = Console.ReadLine();
> int pieces;
> while (!int.TryParse(text, out pieces) || pieces < 1 || pieces > 5)
> {
>     Console.WriteLine("  1 és 5 közötti egész számot írj!");
>     Console.Write("Hány darabot (1–5)? ");
>     text = Console.ReadLine();
> }
> ```
>
> A feltétel a kör **előtt** dől el; ha már elsőre hamis, a ciklusmag egyszer sem fut le. Bekérésnél ezért a kérdést a ciklus előtt is fel kell tenni. A két forma ugyanazt tudja; bekéréshez a `do`–`while` a rövidebb, és a jegyzet ezt használja.
>
> Ha a feltétel sosem lesz hamis, a ciklus végtelen (infinite loop): a program „lefagy”. Visual Studióban a *Stop Debugging* (Shift+F5) állítja le.
>
> Bővebben: [while és do utasítás](https://learn.microsoft.com/dotnet/csharp/language-reference/statements/iteration-statements)

**Működés:**

1. Konstans: a napidíj (`decimal`).
2. Kérd be a napok számát `do`–`while` ciklussal; hibás válasznál írj piros hibaüzenetet.
3. Kérd be a darabszámot `while` ciklussal; a hibaüzenet itt is piros.
4. Számold ki és írd ki a díjat ezres tagolással.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A minta kimenet bemenetei | `2 db, 7 napra: 49 000 Ft` |
| 1 nap, 1 db | `3 500 Ft`: a határ is elfogadható |
| 14 nap, 5 db | `245 000 Ft` |
| Napnak `7,5` | hibaüzenet, újra kérdez |
| Napnak csak Enter | hibaüzenet, újra kérdez |
| A `do`–`while` feltételéből elhagyod a `!` jelet | jó válasz után kérdez újra, rossz után továbblép |

**Továbbfejlesztési lehetőségek:**

- Hét napnál hosszabb kölcsönzésnél a 8. naptól féláron számolj.
- Kérdezd meg a végén, szeretne-e még valamit kölcsönözni (`i` vagy `n`), és ha igen, kezdje elölről; a végén írd ki a teljes összeget.
- A hibaüzenet mondja meg, mi volt a baj: nem szám, vagy nem esik a határok közé.

---

## 2.5 Számkitaláló

**Cél:** a program gondol egy számot 1 és 50 között. Te tippelsz, és minden rossz tipp után megmondja, hogy a gondolt szám nagyobb vagy kisebb. Ha eltaláltad, kiírja, hány tippből sikerült.

**Minta kimenet** (a gondolt szám itt 37):

<!-- színek: 6:3-19 piros; 12:1-31 zöld -->
```text
Tipp (1–50): «25»
  A gondolt szám nagyobb.
Tipp (1–50): «40»
  A gondolt szám kisebb.
Tipp (1–50): «harminc»
  Egész számot írj!
Tipp (1–50): «31»
  A gondolt szám nagyobb.
Tipp (1–50): «36»
  A gondolt szám nagyobb.
Tipp (1–50): «37»
Eltaláltad: 37. Tippek száma: 5
```

A hibaüzenet piros, a találat sora zöld.

> **Új elem: véletlenszám**
>
> ```csharp
> int secret = Random.Shared.Next(1, 51);   // 1, 2, …, 50
> ```
>
> - A `Random.Shared.Next(min, max)` egy véletlen egész számot ad, amely legalább `min`, de **kisebb**, mint `max`. A felső határ tehát nem jár bele: 1 és 50 közötti számhoz `Next(1, 51)` kell. Ha a határok konstansok, írd így: `Next(Min, Max + 1)`.
> - A `Random.Shared.Next(6)` 0 és 5 közötti számot ad; dobókockához `Next(1, 7)` kell.
> - **Teszteléshez** a véletlen nem jó, mert minden futás más. Amíg a programot próbálod, írd ideiglenesen `int secret = 37;`, és csak a végén cseréld vissza.
>
> Bővebben: [Random.Next](https://learn.microsoft.com/dotnet/api/system.random.next), [Random.Shared](https://learn.microsoft.com/dotnet/api/system.random.shared)

**Működés:**

1. Két konstans: a legkisebb és a legnagyobb szám (1 és 50).
2. A gondolt szám véletlenszerű; teszteléshez egyelőre 37.
3. Ciklus, amíg a tipp nem egyezik a gondolt számmal. A ciklus előtt a tipp legyen 0, hogy a feltétel elsőre igaz legyen.
4. Hibás bemenetnél írj piros hibaüzenetet; ez nem számít tippnek.
5. Jó formájú tippnél növeld a számlálót, és írd ki, nagyobb vagy kisebb a gondolt szám.
6. A ciklus után írd ki zölddel a gondolt számot és a tippek számát.

**Ellenőrizd** (a gondolt szám: 37):

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A minta kimenet tippjei | `Tippek száma: 5`: a `harminc` nem számít bele |
| Elsőre 37 | `Tippek száma: 1` |
| 0, illetve 51 | `nagyobb`, illetve `kisebb`; a program nem szól, hogy kívül esik a tartományon (lásd: továbbfejlesztés) |
| Visszacseréled a véletlenre, és többször futtatod | minden futásban más szám; ügyes stratégiával legfeljebb 6 tipp elég |
| `Next(Min, Max)` a `Max + 1` helyett | az 50 sosem lesz a gondolt szám (ezt csak sok futtatásból vennéd észre: ezért fontos a határok ismerete) |

**Továbbfejlesztési lehetőségek:**

- Ha a tipp nem 1 és 50 közötti, a program szóljon, és ne számítsa tippnek.
- Legfeljebb 7 tipp legyen; ha elfogy, a program írja ki a gondolt számot.
- Fordítsd meg a szerepeket: te gondolsz egy számot, a program tippel, és te mondod meg, hogy nagyobb (`n`) vagy kisebb (`k`). Mindig a lehetséges tartomány közepére tippeljen.

---

## 2.6 Szorzótábla

**Cél:** a program kiírja a 10 × 10-es szorzótáblát rendezett oszlopokban, a négyzetszámokat (1, 4, 9, …, 100) sárgával kiemelve.

**Minta kimenet:**

<!-- színek: 1:4-4 sárga; 2:8-8 sárga; 3:12-12 sárga; 4:15-16 sárga; 5:19-20 sárga; 6:23-24 sárga; 7:27-28 sárga; 8:31-32 sárga; 9:35-36 sárga; 10:38-40 sárga -->
```text
   1   2   3   4   5   6   7   8   9  10
   2   4   6   8  10  12  14  16  18  20
   3   6   9  12  15  18  21  24  27  30
   4   8  12  16  20  24  28  32  36  40
   5  10  15  20  25  30  35  40  45  50
   6  12  18  24  30  36  42  48  54  60
   7  14  21  28  35  42  49  56  63  70
   8  16  24  32  40  48  56  64  72  80
   9  18  27  36  45  54  63  72  81  90
  10  20  30  40  50  60  70  80  90 100
```

A sárga számok az átlóban állnak: ott a sor és az oszlop sorszáma egyezik.

> **Új elem: egymásba ágyazott ciklusok**
>
> ```csharp
> for (int row = 1; row <= Size; row++)
> {
>     for (int column = 1; column <= Size; column++)
>     {
>         Console.Write($"{row * column,4}");
>     }
>     Console.WriteLine();
> }
> ```
>
> A külső ciklus egy köre egy sor. Ezen belül a belső ciklus végigmegy a sor összes oszlopán, és `Console.Write` segítségével egymás mellé írja a számokat. A sor végén a `Console.WriteLine()` új sort kezd. A belső ciklus minden külső körben elölről indul: 10 sor × 10 oszlop = 100 kiírás.
>
> A ciklusváltozók neve itt beszédes (`row`, `column`), mert két ciklusnál az `i` és a `j` könnyen összekeveredik.

**Működés:**

1. Konstans: a tábla mérete (10).
2. Két egymásba ágyazott `for` ciklus a fenti minta szerint.
3. Minden szám 4 karakter széles, jobbra igazítva.
4. Az átló számai sárgák: a kiírás előtt állítsd be a színt, ha `row == column`, a kiírás után állítsd vissza az alapszínt.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Futtatás | 10 sor, minden sorban 10 szám; az utolsó szám `100`, a jobb oldali oszlop egy vonalban; az átló tíz száma sárga |
| A `{row * column,4}` helyett `{row * column}` | a számok összefolynak (`12345678910`) |
| A `Console.WriteLine();` a belső ciklusba kerül | minden szám külön sorba kerül (100 sor) |
| A `Size` értéke 5 | 5 × 5-ös tábla, az utolsó szám 25 |
| Kimarad a `Console.ResetColor();` | az első számtól kezdve az egész tábla sárga |

**Továbbfejlesztési lehetőségek:**

- Legyen fejléc: az első sor és az első oszlop a szorzandókat mutassa, egy `|` és egy `-` vonallal elválasztva.
- Kérd be a tábla méretét (1–20).
- Csak a főátló alatti részt írd ki (háromszög alakban): a belső ciklus `column <= row` feltétellel menjen.

---

## 2.7 Lépésenként: hibakeresés

**Cél:** az alábbi programnak öt jegy átlagát kellene kiszámolnia, de rosszul működik. A hibát nem találgatással keresed meg, hanem a Visual Studio **hibakeresőjével** (debugger): megállítod a programot futás közben, lépésenként haladsz, és közben figyeled a változók értékét.

```csharp
#nullable disable
// Hibás program: öt jegy átlagát kellene kiszámolnia.
const int GradeCount = 5;

int sum = 0;
for (int i = 1; i < GradeCount; i++)
{
    Console.Write($"{i}. jegy: ");
    int grade = int.Parse(Console.ReadLine());
    sum += grade;
}
double average = sum / GradeCount;
Console.WriteLine($"Az átlag: {average:F2}");
```

**Minta kimenet** (a hibás program, az 5, 4, 3, 5 jegyekkel):

```text
1. jegy: «5»
2. jegy: «4»
3. jegy: «3»
4. jegy: «5»
Az átlag: 3,00
```

A javított program öt jegyet kér, és az 5, 4, 3, 5, 4 jegyekre `Az átlag: 4,20` választ adja.

> **Új elem: töréspont és léptetés**
>
> | Mit akarsz? | Hogyan? |
> |---|---|
> | **Töréspont** (breakpoint) egy sorra | kattints a sorszám előtti sávra, vagy állj a sorra, és nyomd meg az F9-et. Piros pötty jelenik meg. |
> | Indítás hibakereséssel | F5. A program a töréspontnál **megáll**; a sárga nyíl azt a sort mutatja, amely **következik**, még nem futott le. |
> | Egy sor végrehajtása | F10 (*Step Over*) |
> | Belépés a sorban hívott saját metódusba | F11 (*Step Into*); az 5. fejezettől lesz rá szükség |
> | Futás a következő töréspontig | F5 (*Continue*) |
> | Leállítás | Shift+F5 (*Stop Debugging*) |
>
> Megálláskor a változók értékét így látod:
>
> - Vidd az egeret a kódban egy változó fölé: kis ablakban megjelenik az értéke.
> - **Locals** ablak: megálláskor alul, külön fülön találod (ha nincs ott: *Debug → Windows → Locals*). A program változóit mutatja az értékükkel; a megváltozott érték pirossal jelenik meg. Az a változó is ott áll, amelyikhez a program még nem ért el: addig 0 az értéke. Az `args` nevű sorral nincs dolgod.
> - **Watch** ablak: a Locals melletti fül (*Debug → Windows → Watch → Watch 1*). Ide te írsz be változót vagy kifejezést, például `sum / GradeCount`, és a program minden lépés után kiszámolja.
>
> Bővebben: [Hibakeresés kezdőknek](https://learn.microsoft.com/visualstudio/debugger/debugging-absolute-beginners), [Töréspontok](https://learn.microsoft.com/visualstudio/debugger/using-breakpoints)

![A program megállt, az első jegy 5 volt. A piros pötty a töréspont sorát jelöli (1). A sárga nyíl azt a sort mutatja, amelyik következik (2). Lent a Locals ablak: a sum az előbb változott 5-re, ezért piros (3).](img/shot-09-debug-locals.jpg)

![A hibakereső gombjai az eszköztáron. Balról: Continue (F5), szünet, Stop Debugging (piros négyzet, Shift+F5), újraindítás; a jobb oldali csoportban a lefelé mutató nyíl a Step Into (F11), az ívelt nyíl a Step Over (F10), a felfelé mutató a Step Out.](img/shot-10-debug-toolbar.jpg)

> **Jó tudni: a hiba három fajtája**
>
> | Fajta | Mikor derül ki? | Példa | Mi segít? |
> |---|---|---|---|
> | **Fordítási hiba** (compile error) | fordításkor: a program el sem indul | hiányzó pontosvessző, elgépelt név (1.1) | az Error List első sora |
> | **Futási hiba** (runtime error) | futás közben: a program kivétellel leáll | `int.Parse("öt")`, egész szám osztása nullával (1.6) | a bemenet ellenőrzése (`TryParse`, feltétel) |
> | **Logikai hiba** (logic error) | magától sehol: a program lefut, csak rossz eredményt ad | ennek a feladatnak a két hibája | tesztesetek előre ismert eredménnyel; hibakereső |
>
> A logikai hibát a legnehezebb észrevenni, mert semmi nem jelzi. Ezért áll minden feladat végén Ellenőrizd táblázat: olyan bemenettel próbálod ki a programot, amelynek előre tudod az eredményét.

**Működés:**

1. Készíts új projektet, másold be a programot, és futtasd le a fenti jegyekkel. Nézd meg: hány jegyet kér, és mennyi az átlag? A program lefordul, és nem áll le: a hibája logikai hiba.
2. Tegyél töréspontot a `sum += grade;` sorra, és indítsd F5-tel. Az első jegy beírása után a program megáll. Nézd meg a Locals ablakban a `grade`, a `sum` és az `i` értékét.
3. Nyomj F10-et, és figyeld, hogyan változik a `sum`. F5-tel menj tovább körről körre, és figyeld az `i` értékét. Hányadik körnél ér véget a ciklus? Miért?
4. Vedd le a töréspontot (F9), és tegyél egyet az `average` számolása utáni sorra. A Watch ablakba írd be: `sum / GradeCount` és `(double)sum / GradeCount`. Miben különbözik a kettő?
5. Javítsd ki a két hibát, és ellenőrizd a javított programot is lépésenként.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Töréspont a `sum += grade;` soron, első jegy: 5 | megáll; Locals: `grade` = 5, `sum` = 0, `i` = 1 (a sor még nem futott le) |
| F10 | `sum` = 5, pirossal jelölve |
| Tovább F5-tel, a 4. körben | `i` = 4; a következő F5 után a ciklus véget ér, mert az `i` = 5 már nem kisebb, mint 5 |
| Watch, a hibás programban (összeg: 17) | `sum / GradeCount` = 3, `(double)sum / GradeCount` = 3,4 |
| A javított program, 5, 4, 3, 5, 4 | öt jegyet kér, `Az átlag: 4,20` |

**Továbbfejlesztési lehetőségek:**

- A töréspontra jobb gombbal kattintva feltételt adhatsz meg (*Conditions…*), például `i == 3`: a program csak akkor áll meg, ha a feltétel igaz. Próbáld ki.
- Keresd meg ugyanígy a hibát a fejezet kapott programjában.

> **Háttér: az első „bug”**
>
> A programhibát az egész világon *bug*nak, vagyis bogárnak hívják, a hibakeresés angol neve ezért *debugging*. A szó a mérnökök nyelvében régi: Thomas Edison már az 1870-es években így nevezte a találmányai apró hibáit.
>
> A leghíresebb bogár azonban igazi volt. 1947. szeptember 9-én a Harvard Egyetem Mark II nevű számítógépe hibásan működött, és a kezelői az egyik relében egy beszorult molylepkét találtak. Beragasztották a gép naplójába, és odaírták: „az első eset, amikor tényleg bogarat találtunk”. A történetet Grace Hopper tette ismertté, aki a gép csapatában dolgozott, és a programozás egyik úttörője volt. A naplólap ma egy washingtoni múzeumban látható.

---

## 2.8 Alapműveletek gyakorlása

**Cél:** fejszámolást gyakoroltató program. Menüből választhatod ki a műveletet; a program tíz feladatot ad véletlen számokkal, minden válaszról megmondja (színesen), hogy helyes-e, a végén pedig értékel. Ez a fejezet záró feladata.

A számok: összeadásnál 1 és 50 között; kivonásnál szintén, de az eredmény nem lehet negatív; szorzásnál 2 és 10 között; osztásnál az osztó 2 és 10 között van, az osztandó legfeljebb 100, és az eredmény mindig egész. Az értékelés: 10 jó válasz kitűnő, 9 nagyon jó, 8 jó, 7 közepes, 6 fejlődőképes, 6-nál kevesebb: „Neked készült ez a program!”.

**Minta kimenet** (a számok minden futásban mások):

<!-- szín: cián: Alapműveletek gyakorlása; zöld: helyes; piros: helytelen (jó válasz: 70); sárga: Eredmény: 9/10, nagyon jó -->
```text
Alapműveletek gyakorlása
  1. Összeadás
  2. Kivonás
  3. Szorzás
  4. Osztás
Válassz menüpontot (1–4): «1»
 1. 20 + 44 = «64»
    helyes
 2. 34 + 3 = «37»
    helyes
...
 6. 23 + 47 = «hetven»
    helytelen (jó válasz: 70)
...
10. 44 + 2 = «46»
    helyes
Eredmény: 9/10, nagyon jó
```

A cím cián, a `helyes` zöld, a `helytelen` piros, az eredmény sora sárga.

> **Új elem: `switch` utasítás**
>
> ```csharp
> switch (choice)
> {
>     case "1":
>         a = Random.Shared.Next(1, 51);
>         b = Random.Shared.Next(1, 51);
>         sign = "+";
>         result = a + b;
>         break;
>     case "2":
>         …
>         break;
> }
> ```
>
> - A `switch` kifejezés (2.1) egy **értéket** ad. Ha esetenként több utasítást kell végrehajtani, a `switch` **utasítás** (switch statement) kell.
> - Minden `case` ága `break`-kel zárul: ez jelzi, hol ér véget az ág. Kötelező, mert C#-ban egy ág nem folytatódhat a következőben; ha elhagyod, fordítási hiba (`CS0163`).
> - Ez a `break` a `switch` része: csak az ágat zárja le. Ha a `switch` egy ciklusban áll, a ciklus megy tovább a következő körrel.
> - Ha egyik ág sem illeszkedik, és van `default:` ág, az fut le.
>
> Bővebben: [switch utasítás](https://learn.microsoft.com/dotnet/csharp/language-reference/statements/selection-statements#the-switch-statement)

**Működés:**

1. Konstans: a feladatok száma (10).
2. Írd ki a címet ciánnal, alá a menüt, és kérd be a választást szövegként. Ha nem `1`, `2`, `3` vagy `4`, a program piros üzenettel búcsúzzon el, és érjen véget: minden további lépés az `else` ágba kerül.
3. Ciklus tízszer: a `switch` utasítás a választás szerint előállítja a két számot, a műveleti jelet és a helyes eredményt.
   - Kivonásnál a második szám legfeljebb akkora, mint az első: `b = Random.Shared.Next(1, a + 1);`.
   - Osztásnál előbb az osztót és az eredményt sorsold ki, az osztandó a kettő szorzata.
4. Írd ki a feladatot sorszámmal, és kérd be a választ. Ha a válasz egész szám, és egyezik az eredménnyel, zölden írd ki, hogy helyes, és növeld a számlálót; egyébként pirossal, hogy helytelen, a jó válasszal együtt. A szín beállítása és visszaállítása ugyanaz, mint az 1.2 feladatban.
5. A ciklus után írd ki sárgával az eredményt és az értékelést (`switch` kifejezés).

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Menüpontnak `5`, `0` vagy `x` | `Nincs ilyen menüpont. Viszlát!` (pirossal), és a program véget ér |
| Mind a tíz válasz jó | `Eredmény: 10/10, kitűnő` |
| Egy válasz helyett `hetven` | a program nem áll le; helytelen, `9/10, nagyon jó` |
| Két válasznál csak Enter | `8/10, jó` |
| Kivonás, többször lefuttatva | az eredmény soha nem negatív (lehet 0) |
| Osztás, többször lefuttatva | az osztandó legfeljebb 100, az eredmény mindig egész |
| Egy válasz után nincs `ResetColor()` | a következő feladat szövege is színes marad |
| Az első `case` ág végéről elhagyod a `break;` sort | fordítási hiba: `CS0163: Control cannot fall through from one case label to another` |

**Továbbfejlesztési lehetőségek:**

- A menü a feladatsor után jelenjen meg újra, és egy `0. Kilépés` menüpont zárja a programot.
- Legyen egy `5. Vegyes` menüpont, amely feladatonként véletlenszerűen választ műveletet.
- Mérd az időt: a feladatsor elején `DateTime start = DateTime.Now;`, a végén írd ki, hány másodperc telt el (`(DateTime.Now - start).TotalSeconds`).

---

## Összefoglalás

- Elágazás: `if`, `else if`, `else`; legfeljebb egy ág fut le. Összehasonlítás: `==`, `!=`, `<`, `<=`, `>`, `>=`; logikai műveletek: `&&`, `||`, `!` (rövidzárasak).
- `switch` kifejezés: egy értékből másik érték; relációs minta (`>= 88 => 5`), `_` minden másra; az első illeszkedő sor nyer. `switch` utasítás: esetenként több utasítás, `case … break;`; a `break` itt az ágat zárja le.
- Feltételes operátor: `feltétel ? ha igaz : ha hamis`.
- `for`: kezdés; feltétel; léptetés. Gyűjtőváltozó és számláló a ciklus előtt.
- Hatókör: a változó abban a blokkban létezik, amelyben létrehoztad. A ciklusváltozó és a ciklusmag változói a ciklus után nem használhatók.
- `while`: a feltétel a kör előtt; `do`–`while`: a kör után, a mag legalább egyszer lefut. Bemenet ellenőrzése: `do`–`while` és `TryParse`.
- Véletlenszám: `Random.Shared.Next(min, max)`, a `max` nem jár bele. Teszteléshez rögzített érték.
- A hiba három fajtája: fordítási (a program el sem indul), futási (leáll), logikai (lefut, de rossz eredményt ad).
- Hibakeresés: töréspont (F9), indítás (F5), léptetés (F10, F11), leállítás (Shift+F5); Locals és Watch ablak.

A fejezet mintái egy programban:

```csharp
#nullable disable
const int MaxScore = 50;

int score;
bool valid;
do                                                          // hátultesztelő: legalább egyszer lefut
{
    Console.Write($"Pontszám (0–{MaxScore}): ");
    valid = int.TryParse(Console.ReadLine(), out score)
        && score >= 0 && score <= MaxScore;                 // összetett feltétel
} while (!valid);

string result = score switch                                // switch kifejezés, relációs minták
{
    >= 40 => "kiváló",
    >= 25 => "megfelelt",
    _ => "nem felelt meg",
};
Console.WriteLine($"Eredmény: {result}");

for (int i = 1; i <= score / 10; i++)                       // számlálós ciklus
{
    Console.Write("*");
}
Console.WriteLine(score % 10 >= 5 ? "+" : "");              // feltételes operátor
```

A program kimenete `60`, `-3`, `ötven`, `42` bemenetekre: háromszor újra kérdez, aztán `Eredmény: kiváló` és `****`. `27`-re: `Eredmény: megfelelt` és `**+`.

## Mit ír ki?

Előbb gondold végig papíron, utána futtasd le. Ha elakadsz, lépj végig rajta a hibakeresővel.

**1.**

```csharp
int total = 0;
for (int i = 1; i <= 4; i++)
{
    total += i;
}
Console.WriteLine($"A: {total}");

Console.Write("B: ");
for (int i = 10; i > 0; i -= 3)
{
    Console.Write($"{i} ");
}
Console.WriteLine();

int n = 0;
while (n < 20)
{
    n += 7;
}
Console.WriteLine($"C: {n}");

int k = 5;
do
{
    k--;
} while (k > 10);
Console.WriteLine($"D: {k}");
```

**2.**

```csharp
int x = 7;
string a = x switch
{
    < 5 => "kicsi",
    < 10 => "közepes",
    _ => "nagy",
};
Console.WriteLine($"A: {a}");
Console.WriteLine($"B: {x > 5 && x % 2 == 0}");
Console.WriteLine($"C: {x > 5 || x / 0 == 1}");
Console.WriteLine($"D: {!(x == 7)}");
Console.WriteLine($"E: {(x % 2 == 0 ? "páros" : "páratlan")}");
```

Mi történne, ha a C sorban `||` helyett `&&` állna?

**3.**

```csharp
Console.Write("A: ");
for (int i = 1; i <= 3; i++)
{
    for (int j = 1; j <= i; j++)
    {
        Console.Write(j);
    }
    Console.Write(" ");
}
Console.WriteLine();

int count = 0;
for (int i = 0; i < 5; i++)
{
    for (int j = i; j < 5; j++)
    {
        count++;
    }
}
Console.WriteLine($"B: {count}");
```

**4.** Mit ír ki a program? És mi történik, ha a két megjegyzésbe tett sor elől kitörlöd a `//` jelet?

```csharp
int total = 0;
for (int i = 1; i <= 3; i++)
{
    int square = i * i;
    total += square;
}
Console.WriteLine($"A: {total}");
// Console.WriteLine($"B: {square}");
// Console.WriteLine($"C: {i}");
```

## Kapott program: PIN-kód

A `ch02-pin.cs` fájl a jegyzet `given-programs` mappájában van. Készíts új projektet, a program szövegét másold a `Program.cs` fájlba, és futtasd le, mielőtt bármit átírsz.

```csharp
// Kapott program a 2. fejezethez: a telefon PIN-kódjának bekérése.
#nullable disable
const string Pin = "4321";
const int MaxTries = 3;

int tries = 0;
bool unlocked = false;
while (tries <= MaxTries && !unlocked)
{
    Console.Write("PIN: ");
    string input = Console.ReadLine();
    tries++;
    if (input == Pin)
    {
        unlocked = true;
    }
    else
    {
        Console.WriteLine($"Hibás PIN. Még {MaxTries - tries} próbálkozás.");
    }
}

if (unlocked)
{
    Console.WriteLine("A telefon feloldva.");
}
else
{
    Console.WriteLine("Hibás PIN-kód, csak a 112 hívható!");
}
```

**Előbb értsd meg:**

1. Mire való az `unlocked` változó? Mi történne, ha a ciklus feltételéből elhagynád a `&& !unlocked` részt?
2. Futtasd le négy rossz PIN-nel. Hányszor kérdez a program, és mi a furcsa az utolsó hibaüzenetben? Lépj végig rajta a hibakeresővel, és figyeld a `tries` értékét a ciklus feltételénél.
3. Miért szöveg (`string`) a PIN, és nem szám? (Gondolj a `0123` kódra.)

**Módosítsd:**

1. Javítsd ki: legfeljebb három próbálkozás legyen.
2. Írd át `do`–`while` ciklusra. A kérdés mutassa, hányadik próbálkozás jön: `PIN (2/3):`.
3. Az utolsó rossz próbálkozás után ne írja ki, hogy „Még 0 próbálkozás”, csak a záró üzenetet.
4. Ha a beírt kód nem 4 karakter hosszú, a program szóljon (`A PIN-kód 4 számjegyből áll.`). Ez is próbálkozásnak számít.
5. Feloldáskor írja ki, hányadik próbálkozásra sikerült.
6. A feloldás üzenete zöld, a záró hibaüzenet piros legyen.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Az eredeti program, négy rossz PIN | négyszer kérdez; az utolsó üzenet `Még -1 próbálkozás.` |
| A módosított program, három rossz PIN | háromszor kérdez, a harmadik után csak `Hibás PIN-kód, csak a 112 hívható!` (pirossal) |
| `1111`, `4321` | `A telefon feloldva (2. próbálkozásra).` (zölddel) |
| `1111`, `2222`, `4321` | feloldva a 3. próbálkozásra: az utolsó lehetőség is érvényes |
| `123`, `1111`, `2222` | az első után `A PIN-kód 4 számjegyből áll.`; a harmadik után a záró üzenet |

## Gyakorló feladatok

1. **Bekérés ellenőrzéssel.** Írj egy-egy `do`–`while` ciklust, amely addig kér, amíg (a) 10 és 50 közötti; (b) háromjegyű pozitív; (c) páros; (d) 3-mal és 5-tel is osztható; (e) 5-tel vagy 7-tel osztható egész számot nem kap.
2. **Napok és hónapok.** Kérd be egy nap sorszámát (1–7), és írd ki a nevét (hétfő, …, vasárnap); kérd be egy hónap sorszámát (1–12), és írd ki a nevét. Más számra `Hibás adat` legyen a válasz (`switch` kifejezés, `_`).
3. **Településtípus.** Kérd be egy település nevét és lélekszámát. Írd ki a típusát: 5000 alatt község, 20 000 alatt kisváros, 100 000 alatt középváros, 1 000 000 alatt nagyváros, egyébként metropolisz. 0 vagy negatív lélekszámra `Hibás adat`.
4. **Számológép.** Kérj be két számot és egy műveleti jelet (`+`, `-`, `*`, `/`), és írd ki az eredményt (`switch` kifejezés a műveleti jelre). Nullával osztásnál és ismeretlen műveleti jelnél piros hibaüzenet jelenjen meg.
5. **Vásárlás.** Kérd be egy termék egységárát, a kívánt darabszámot és azt, mennyi pénzed van. Ha elég, írd ki, mennyi marad; ha nem, írd ki, hány darabra elég a pénzed.
6. **Apa és fia.** Kérj be két életkort 10 és 90 között (hibás bemenetnél újra). Nem tudni, melyik az apáé: a nagyobb. Írd ki, hány éves volt az apa, amikor a fia született; ha 18-nál fiatalabb vagy 50-nél idősebb, írd mellé: `bár ez nehezen hihető`.
7. **Páros számok.** Kérj be egy pozitív `a` számot, majd egy `b` számot, amely legalább 10-zel nagyobb `a`-nál (mindkettőt ellenőrzéssel). Írd ki az `[a; b]` intervallum páros számait egy sorba.
8. **Kockadobások.** Dobj 600-szor egy kockával (`Random.Shared.Next(1, 7)`), és írd ki (a két számot sárgával), hányszor jött ki a hatos, és hányszor páros szám. Futtasd többször: mennyire térnek el az eredmények a várhatótól (100 és 300)?
9. **Számháromszög.** Kérj be egy `n` számot (1–9), és írd ki a mintát egymásba ágyazott ciklusokkal (`n` = 4 esetén):

   ```text
   1
   1 2
   1 2 3
   1 2 3 4
   ```

10. **Jegyek gyakorisága.** Kérj be dolgozatjegyeket (1–5) addig, amíg 0-t nem kapsz; más számra kérje újra. A végén írd ki, hány jegyet vittél be, mennyi az átlaguk, mi a legrosszabb és a legjobb jegy, és melyik jegyből hány darab volt (öt számláló).

> **Vizsgaszemmel.**
>
> - **Határértékek:** a feladat szövegében figyeld a „legalább”, „több mint”, „legfeljebb”, „között” szavakat, és ezek szerint válassz a `>=` és a `>` között. Az Ellenőrizd táblázatok határeseteit (87 és 88 pont) a vizsgán magadnak kell végiggondolnod.
> - **Besorolás:** a vizsgafeladatokban jellemzően előfordul, hogy egy értéket kategóriába kell sorolni (pontszám, ár vagy életkor alapján). Erre a `switch` kifejezés relációs mintákkal a legrövidebb és a legolvashatóbb.
> - **Logikai hiba:** a fordítási hibát a Visual Studio megmutatja, a futási hibánál a program leáll; a rossz eredményt viszont csak te veheted észre. Számolj utána kézzel egy-két értéknek, mielőtt továbblépsz.
> - **Hibakeresés:** ha a program rossz eredményt ad, ne találgass és ne írj át mindent: tegyél töréspontot, lépkedj, és nézd meg a változókat. Ez a leggyorsabb út a hibához.
> - **Végtelen ciklus:** ha a program „lefagy”, a ciklus feltétele sosem lesz hamis. Shift+F5 leállítja; utána nézd meg, mi változik a ciklusmagban.

<!-- pdf-page-break -->

# 03 – Tömb, lista, szótár, érték- és referenciatípus

| | |
|---|---|
| **Témakör** | tömb (`int[]`, `string[]`), indexelés, `Length`, `foreach`; `Array.Sort`; lista (`List<T>`): `Add`, `Insert`, `Remove`, `Count`, `Contains`, `IndexOf`, `Sort`; a típusparaméter (`<T>`); `string.Join`; kétdimenziós tömb (`bool[,]`, `GetLength`); érték- és referenciatípus, verem, halom, szemétgyűjtés; párhuzamos listák; szótár (`Dictionary<TKey, TValue>`): kulcs és érték, `ContainsKey`, bejárás (`KeyValuePair`) |
| **Előfeltétel** | 02. fejezet: elágazás, `for`, `do`–`while`, bekérés ellenőrzéssel |
| **Törzsfeladatok** | 3.1, 3.2, 3.3, 3.5, 3.6, 3.7 |
| **Becsült idő** | kb. 9 tanóra |
| **Forrás** | a 3.1, 3.2, 3.3, 3.6 és 3.8 feladat, valamint az 1–5. gyakorló feladat Molnár Judit Zita feladatai alapján készült |

Eddig minden adatnak saját változója volt. Ha öt ember magasságát kell eltárolni, öt változó még elmegy, de ötszáznál már nem. Ebben a fejezetben egy névvel sok adatot tárolsz: **tömbben** (array), ha előre tudod, hány adat lesz, és **listában** (list), ha nem. A fejezet közepén kiderül egy fontos dolog is: a tömb és a lista másképp viselkedik értékadáskor, mint egy szám. A végén jön a **szótár** (dictionary): ebben az adatot nem a sorszáma, hanem egy általad választott kulcs alapján találod meg.

**Olvasnivaló a fejezethez** (csharptutorial.hu, *Helló C#! Helló Világ!*): [Lista](https://csharptutorial.hu/docs/hellovilag-hellocsharp/6-adatstrukturak/lista/), [Asszociatív tömb (Dictionary)](https://csharptutorial.hu/docs/hellovilag-hellocsharp/6-adatstrukturak/asszociativ-tomb-dictionary/), [Alap típusok a C# nyelvben](https://csharptutorial.hu/docs/hellovilag-hellocsharp/2-a-nyelv-alapjai/alap-tipusok-a-c-nyelvben/).

---

## 3.1 Magasságok

**Cél:** öt diák neve a programban van. A program bekéri a magasságukat, kiírja a neveket és a magasságokat táblázatosan, az átlagmagasságot, végül a neveket névsorban.

**Minta kimenet:**

<!-- színek: 12:1-15 sárga -->
```text
Bodnár Zsófi magassága (cm): «168»
Antal Máté magassága (cm): «175»
Kovács Lili magassága (cm): «162»
Erdős Bence magassága (cm): «181»
Dénes Panna magassága (cm): «170»

Bodnár Zsófi   168 cm
Antal Máté     175 cm
Kovács Lili    162 cm
Erdős Bence    181 cm
Dénes Panna    170 cm
Átlag: 171,2 cm
Névsorban: Antal Máté; Bodnár Zsófi; Dénes Panna; Erdős Bence; Kovács Lili;
```

Az átlag sora sárga.

> **Új elem: tömb**
>
> ```csharp
> string[] names = ["Bodnár Zsófi", "Antal Máté", "Kovács Lili", "Erdős Bence", "Dénes Panna"];
> int[] heights = new int[names.Length];   // 5 elem, mind 0
> ```
>
> - A tömb (array) egyforma típusú elemek sora, közös névvel. A típus után szögletes zárójel áll: `int[]`, `string[]`.
> - Kétféleképpen jön létre: a kezdőértékek felsorolásával (gyűjteménykifejezés, collection expression: `[…]`), vagy üresen, a méret megadásával (`new int[5]`). Az üres tömb elemei a típus alapértékét kapják: számnál 0, `bool` esetén `false`, szövegnél `null`.
> - Az elemeket **index** alapján éred el, és az első index a **0**: `names[0]` az első, `names[4]` az ötödik név. Az elemek száma `names.Length`, az utolsó index tehát `Length - 1`.
> - A tömb mérete létrehozás után **nem változik**.
> - Ha a tömbön kívüli indexet használsz, a program leáll: `IndexOutOfRangeException: Index was outside the bounds of the array.`
>
> Bővebben: [Tömbök](https://learn.microsoft.com/dotnet/csharp/language-reference/builtin-types/arrays), [Gyűjteménykifejezések](https://learn.microsoft.com/dotnet/csharp/language-reference/operators/collection-expressions)

> **Új elem: bejárás (`for` és `foreach`)**
>
> ```csharp
> for (int i = 0; i < names.Length; i++)   // ha kell az index
> {
>     Console.WriteLine($"{names[i]}: {heights[i]} cm");
> }
>
> foreach (string name in names)           // ha csak az elemek kellenek
> {
>     Console.WriteLine(name);
> }
> ```
>
> A `foreach` sorban végigmegy az elemeken; a `name` változó körönként a következő elem. Rövidebb és nem lehet elrontani az indexet, de az elemet nem lehet vele átírni, és nem tudod, hányadik elemnél tartasz. Ha a tömböt fel akarod tölteni, vagy két tömb azonos indexű elemei kellenek, `for` kell.
>
> Rendezés helyben: `Array.Sort(names);` (szövegnél ábécérendbe, számnál növekvő sorrendbe).
>
> Bővebben: [foreach utasítás](https://learn.microsoft.com/dotnet/csharp/language-reference/statements/iteration-statements#the-foreach-statement), [Array.Sort](https://learn.microsoft.com/dotnet/api/system.array.sort)

**Működés:**

1. Hozd létre a nevek tömbjét a fenti öt névvel, és egy ugyanakkora `int` tömböt a magasságoknak.
2. `for` ciklussal kérd be a magasságokat (a kérdésben szerepeljen a név).
3. Egy második `for` ciklussal írd ki a táblázatot (a név 14 karakteren balra, a magasság 4 karakteren jobbra igazítva), és közben összegezd a magasságokat.
4. Írd ki az átlagot egy tizedesjegyre, sárgával (vigyázz az egész osztásra).
5. Rendezd a neveket, és `foreach` ciklussal írd ki őket egy sorban.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A minta kimenet magasságai | átlag 171,2 cm; névsorban Antal Máté az első |
| A második ciklus feltétele `i <= names.Length` | a táblázat után leáll: `IndexOutOfRangeException` |
| A rendezés után kiírod a táblázatot még egyszer | a nevek névsorban állnak, a magasságok a régi helyükön: a táblázat **hamis** (Antal Máté 168 cm) |
| Az átlagnál `sum / heights.Length` | `171,0`: egész osztás |

Az utolsó előtti sor tanulsága: két, egymáshoz index alapján tartozó tömb (párhuzamos tömbök) könnyen szétcsúszik. A 08. fejezetben a nevet és a magasságot egy objektumba tesszük, és ez a hiba eltűnik.

**Továbbfejlesztési lehetőségek:**

- Írd ki, ki a legmagasabb, és hány centi.
- Írd ki a táblázatot magasság szerint növekvő sorrendben úgy, hogy a nevek is velük mozogjanak: `Array.Sort(heights, names);` (a második tömböt az első szerint rendezi).
- Hány diák magasabb az átlagnál?

> **Háttér: miért 0 az első index?**
>
> Az emberek egytől számolnak, a C# tömbje nullától. Az ok a C nyelvből öröklődött: ott az index azt mondja meg, **hány elemnyit kell lépni** a tömb elejétől. Az első elemhez nem kell lépni, ezért az indexe 0; az utolsóé eggyel kisebb, mint az elemek száma.
>
> A nullától számolásnak van egy kényelmes következménye: a `for (int i = 0; i < n; i++)` ciklus pontosan `n` kört fut, és a feltételben maga az elemszám áll. Edsger Dijkstra holland informatikus 1982-ben rövid írásban érvelt amellett, hogy ez a legtisztább jelölés. Nem minden nyelv számol így: a Lua és a MATLAB tömbjeinek első indexe 1.

---

## 3.2 Névsor

**Cél:** a program legfeljebb 10 nevet kér be; üres sorra (Enter) előbb is abbahagyja. A végén névsorba rendezve, sorszámozva kiírja a neveket, és megmondja, ki az első és az utolsó.

**Minta kimenet:**

<!-- színek: 6:1-17 cián -->
```text
1. név (Enter: vége): «Kovács Lili»
2. név (Enter: vége): «Antal Máté»
3. név (Enter: vége): «Zsigmond Ede»
4. név (Enter: vége): «Bodnár Zsófi»
5. név (Enter: vége): «»
4 név, névsorban:
 1. Antal Máté
 2. Bodnár Zsófi
 3. Kovács Lili
 4. Zsigmond Ede
Első: Antal Máté, utolsó: Zsigmond Ede
```

A felsorolás címsora cián.

> **Új elem: lista (`List<T>`)**
>
> ```csharp
> List<string> names = [];       // üres lista
> names.Add("Kovács Lili");      // a végére fűz
> Console.WriteLine(names.Count); // 1
> ```
>
> - A tömb mérete rögzített. Ha nem tudod előre, hány elem lesz, **lista** kell: ez magától bővül.
> - A `List<string>` jelentése: szövegek listája. A csúcsos zárójelbe az elemek típusa kerül: `List<int>`, `List<double>`.
> - A dokumentáció a típust `List<T>` néven írja le. A `T` a **típusparaméter** (type parameter): annak a helye, ahová te írod be az elemek típusát. Az ilyen típus neve **generikus típus** (generic type). A fordító számon tartja, mit írtál a helyére: a `List<string>` listába csak szöveg kerülhet.
> - Az elemszám a listánál `Count` (a tömbnél `Length`). Az indexelés ugyanaz: `names[0]` az első elem.
> - Az utolsó elem: `names[names.Count - 1]`, rövidebben `names[^1]` (a `^1` jelentése: hátulról az első).
> - Rendezés: `names.Sort();`.
>
> | Művelet | Jelentése |
> |---|---|
> | `Add(x)` | a végére fűzi |
> | `Insert(i, x)` | az `i` indexű helyre szúrja be, a többit hátrébb tolja |
> | `Remove(x)` | az **első** `x` elemet törli |
> | `RemoveAt(i)` | az `i` indexű elemet törli |
> | `Contains(x)` | van-e benne `x` (`true` vagy `false`) |
> | `IndexOf(x)` | az első `x` indexe, vagy −1, ha nincs benne |
> | `Clear()` | minden elemet töröl |
>
> Bővebben: [List&lt;T&gt;](https://learn.microsoft.com/dotnet/api/system.collections.generic.list-1), [Lista](https://csharptutorial.hu/docs/hellovilag-hellocsharp/6-adatstrukturak/lista/)

**Működés:**

1. Konstans: a nevek legnagyobb száma (10).
2. `do`–`while` ciklus: kérd be a nevet; ha nem üres, add a listához. A ciklus addig fut, amíg a név nem üres, és még nincs 10 név.
3. Rendezd a listát, és írd ki sorszámozva. A felsorolás előtti címsor (`4 név, névsorban:`) cián legyen.
4. Ha van név, írd ki az elsőt és az utolsót.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A minta kimenet nevei | 4 név névsorban; első Antal Máté, utolsó Zsigmond Ede |
| Elsőre Enter | `0 név, névsorban:`, és nincs „Első” sor (üres listán a `names[0]` leállna) |
| 11 nevet próbálsz beírni | a 10. után már nem kérdez |
| `Név1`, `Név2`, …, `Név10` | a `Név10` a `Név1` után áll: a szövegek karakterenként hasonlítódnak össze, a számértéküket nem nézi |
| Az `if (name != "")` vizsgálat nélkül | az üres sor is bekerül a listába, a rendezés után az elejére |
| A listához számot adsz: `names.Add(5);` | fordítási hiba: `CS1503: Argument 1: cannot convert from 'int' to 'string'` |

**Továbbfejlesztési lehetőségek:**

- Ha egy név már szerepel a listán, ne vedd fel újra, és szólj (`Contains`).
- A végén kérj be egy nevet, és írd ki, hányadik a névsorban (`IndexOf`), vagy hogy nincs a listán.
- Írd ki a neveket fordított sorrendben is (`for` ciklus visszafelé, vagy `names.Reverse()`).

---

## 3.3 Lottó

**Cél:** ötöslottó-húzás. A program bekér öt különböző tippet 1 és 90 között, kihúz öt különböző számot, és kiírja őket növekvő sorrendben, majd a találatok számát.

**Minta kimenet** (a kihúzott számok itt rögzítettek, teszteléshez):

<!-- színek: 3:3-23 piros; 5:3-35 piros; 11:1-18 sárga -->
```text
1. tipp (1–90): «7»
2. tipp (1–90): «7»
  Ezt már megtippelted.
2. tipp (1–90): «91»
  1 és 90 közötti egész számot írj!
2. tipp (1–90): «13»
3. tipp (1–90): «42»
4. tipp (1–90): «88»
5. tipp (1–90): «55»
Kihúzott számok: 7, 13, 42, 55, 80
Találatok száma: 4
```

A hibaüzenetek pirosak, a találatok száma sárga.

> **Új elem: különböző véletlenszámok listába**
>
> ```csharp
> List<int> drawn = [];
> while (drawn.Count < Count)
> {
>     int number = Random.Shared.Next(1, MaxNumber + 1);
>     if (!drawn.Contains(number))
>     {
>         drawn.Add(number);
>     }
> }
> ```
>
> A ciklus addig húz, amíg öt **különböző** szám nincs a listában. Ha egy szám már benne van, egyszerűen újat húz. (Ugyanez a minta jó a tippek bekéréséhez is.)

> **Új elem: lista kiírása egy sorban (`string.Join`)**
>
> ```csharp
> Console.WriteLine(string.Join(", ", drawn));   // 7, 13, 42, 55, 80
> ```
>
> A `string.Join` a lista (vagy tömb) elemeit egy szöveggé fűzi, közéjük az első paramétert írva. A `Console.WriteLine(drawn)` csak a típus nevét írná ki (`System.Collections.Generic.List`1[System.Int32]`).
>
> Bővebben: [String.Join](https://learn.microsoft.com/dotnet/api/system.string.join)

**Működés:**

1. Konstansok: a számok darabszáma (5) és a legnagyobb szám (90).
2. Kérd be a tippeket egy listába. Hibás vagy ismételt tippnél szólj pirossal, és kérd újra.
3. Húzd ki az öt számot a fenti minta szerint, és rendezd őket. **Teszteléshez** a húzás helyett írd ideiglenesen: `List<int> drawn = [80, 7, 42, 13, 55];`.
4. Írd ki a kihúzott számokat `string.Join` segítségével.
5. Számold meg, hány tipp szerepel a kihúzott számok között, és írd ki sárgával.

**Ellenőrizd** (rögzített húzás: 80, 7, 42, 13, 55):

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A minta kimenet tippjei | `Kihúzott számok: 7, 13, 42, 55, 80`, 4 találat |
| Tippek: 1, 2, 3, 4, 5 | 0 találat |
| Tippek: 7, 13, 42, 55, 80 | 5 találat |
| `hét`, `0`, `91` | mindhárom hibaüzenet, és nem számít tippnek |
| Visszaállítod a véletlen húzást, és többször futtatod | minden futásban öt különböző, növekvő sorrendű szám 1 és 90 között |

**Továbbfejlesztési lehetőségek:**

- A tippeket is rendezve írd ki, és a talált számokat jelöld csillaggal (`42*`).
- Szimulálj 1000 húzást ugyanazokkal a tippekkel, és írd ki, hányszor volt 0, 1, 2, … találat.
- Hatoslottó: 6 szám 1 és 45 között. Mit kell átírni a programban? (Ha jól dolgoztál: csak a két konstanst.)

---

## 3.4 Mozi

**Cél:** egy kisterem 5 sorból áll, soronként 8 székkel. A program helyfoglalásokat kér be („sor szék” alakban), amíg üres sort nem kap, majd kirajzolja a termet: a foglalt hely `X`, a szabad `.`. Végül kiírja a szabad helyek számát.

**Minta kimenet:**

<!-- színek: 3:3-24 piros; 7:3-36 piros; 11:8-22 cián; 12:8-8 sárga; 14:16-18 sárga; 16:22-22 sárga -->
```text
Sor és szék (például 3 5; Enter: vége): «3 5»
Sor és szék (például 3 5; Enter: vége): «3 5»
  Ez a hely már foglalt.
Sor és szék (például 3 5; Enter: vége): «1 1»
Sor és szék (például 3 5; Enter: vége): «5 8»
Sor és szék (például 3 5; Enter: vége): «6 1»
  Hibás hely. A sor 1–5, a szék 1–8.
Sor és szék (például 3 5; Enter: vége): «3 6»
Sor és szék (például 3 5; Enter: vége): «»

       1 2 3 4 5 6 7 8
1. sor X . . . . . . .
2. sor . . . . . . . .
3. sor . . . . X X . .
4. sor . . . . . . . .
5. sor . . . . . . . X
Szabad hely: 36
```

A hibaüzenetek pirosak, a székszámok sora cián, a foglalt helyek jele sárga.

> **Új elem: kétdimenziós tömb**
>
> ```csharp
> bool[,] reserved = new bool[Rows, SeatsPerRow];   // 5 sor, 8 oszlop, mind false
> reserved[2, 4] = true;                            // 3. sor, 5. szék
> int rowCount = reserved.GetLength(0);             // 5
> int seatCount = reserved.GetLength(1);            // 8
> ```
>
> - A kétdimenziós tömb (two-dimensional array) táblázat: két index adja meg az elemet, előbb a sor, aztán az oszlop. Mindkét index 0-tól indul, ezért a 3. sor 5. széke a `[2, 4]`.
> - A `GetLength(0)` a sorok, a `GetLength(1)` az oszlopok száma. A `Length` az összes elem száma (itt 40).
> - Bejárása két egymásba ágyazott `for` ciklussal történik (2.6).
>
> Bővebben: [Többdimenziós tömbök](https://learn.microsoft.com/dotnet/csharp/language-reference/builtin-types/arrays#multidimensional-arrays)

> **Új elem: szöveg darabolása**
>
> A `"3 5".Split(' ')` a szöveget a szóközöknél darabolja, és egy `string[]` tömböt ad: `["3", "5"]`. A darabok számát a `Length` adja. A szövegekről a 04. fejezet szól részletesen; itt ennyi elég.

**Működés:**

1. Konstansok: a sorok és a székek száma. Hozd létre a `bool[,]` tömböt.
2. Ciklusban kérd be a helyet. Ha nem üres: darabold, és ellenőrizd, hogy két szám jött-e, a határokon belül. Ha a hely foglalt, szólj pirossal; ha szabad, foglald le. A hibás helyre is piros üzenet válaszoljon. A felhasználó 1-től számoz, a tömb 0-tól: vonj le egyet.
3. Rajzold ki a termet: cián fejléc a székszámokkal, alatta soronként a jelek; a foglalt hely `X` jele sárga. Közben számold a szabad helyeket.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A minta kimenet bemenetei | 4 foglalt hely, 36 szabad |
| `5 8`, majd `1 1` | a jobb alsó és a bal felső sarok foglalt (határesetek) |
| `6 1`, `0 3`, `3 9` | mind hibás hely; a program nem áll le |
| `3` (szék nélkül), `harom ot`, `3  5` (két szóközzel) | hibás hely (a két szóköznél a darabolás három darabot ad, a középső üres) |
| Elsőre Enter | üres terem, 40 szabad hely |
| Az indexből nem vonsz le egyet | a `5 8` foglalásnál leáll: `IndexOutOfRangeException` |

**Továbbfejlesztési lehetőségek:**

- Írd ki, melyik sorban van a legtöbb szabad hely.
- Egyszerre több szomszédos hely foglalása: `3 5 4` = a 3. sor 5. székétől 4 hely, ha mind szabad.
- A terem közepén egy folyosó van: a 4. és az 5. szék között jelenjen meg egy üres oszlop.

---

## 3.5 Mi változik meg?

**Cél:** egy rövid program, amelyet előbb **fejben** futtatsz le, aztán a gépen. A kérdés minden sornál ugyanaz: ha az egyik változót módosítod, megváltozik-e a másik is?

```csharp
#nullable disable
int a = 5;
int b = a;
b++;
Console.WriteLine($"1. a = {a}, b = {b}");

int[] first = [1, 2, 3];
int[] second = first;
second[0] = 99;
Console.WriteLine($"2. first[0] = {first[0]}, second[0] = {second[0]}");

List<string> colors = ["piros", "zöld"];
List<string> sameColors = colors;
sameColors.Add("kék");
Console.WriteLine($"3. colors.Count = {colors.Count}");

int[] copy = [.. first];
copy[1] = 0;
Console.WriteLine($"4. first[1] = {first[1]}, copy[1] = {copy[1]}");

string word = "alma";
string other = word;
other += "fa";
Console.WriteLine($"5. word = {word}, other = {other}");

int[] x = [1, 2];
int[] y = [1, 2];
Console.WriteLine($"6. x == y: {x == y}, x[0] == y[0]: {x[0] == y[0]}");

second = [7, 8, 9];
Console.WriteLine($"7. first[0] = {first[0]}, second[0] = {second[0]}");
```

> **Új elem: érték- és referenciatípus**
>
> - **Értéktípus** (value type): az `int`, `double`, `decimal`, `bool` és a többi egyszerű típus. A változó magát az értéket tárolja. A `b = a` **lemásolja** az értéket: utána a két változónak semmi köze egymáshoz.
> - **Referenciatípus** (reference type): a tömb, a lista és a saját osztályok (08. fejezet). A változó csak egy **hivatkozást** (referenciát) tárol arra a helyre, ahol az adat a memóriában van. A `second = first` a hivatkozást másolja le, nem a tömböt: utána **ugyanarra az egy tömbre** mutat mindkét név. Amit az egyiken át módosítasz, a másikon át is látszik.
> - Igazi másolat: `int[] copy = [.. first];` (a `..` a `first` elemeit rakja az új tömbbe; listánál ugyanígy: `List<string> copy = [.. colors];`).
> - A `==` referenciatípusnál azt nézi, **ugyanaz-e** a két tömb, nem azt, hogy egyformák-e az elemeik.
> - A `string` referenciatípus, de **nem módosítható** (immutable): a `+=` nem az eredeti szöveget írja át, hanem új szöveget hoz létre. Ezért úgy viselkedik, mintha értéktípus volna.
> - Ha a változónak új tömböt adsz (`second = [7, 8, 9];`), az a régi tömböt nem változtatja meg: a `second` innentől egy másik tömbre mutat.
>
> Bővebben: [Érték- és referenciatípusok](https://learn.microsoft.com/dotnet/csharp/fundamentals/types/#value-types-and-reference-types)

> **Jó tudni: hol vannak az adatok a memóriában?**
>
> ![A 3.5 feladat változói a 4. kiírás után: az a és a b saját értéket tárol, a first és a second ugyanarra a tömbre hivatkozik, a copy külön tömbre.](img/fig-03-value-reference.svg)
>
> - A változók a memória **verem** (stack) nevű részében kapnak helyet. Értéktípusnál itt van maga az érték, referenciatípusnál csak a hivatkozás.
> - A tömbök, a listák, a szövegek és az objektumok a **halomban** (heap) vannak. Egy halomban lévő adatra több változó is hivatkozhat: az ábrán a `first` és a `second` ugyanarra a tömbre mutat.
> - A **szemétgyűjtő** (garbage collector, GC) a futtatókörnyezet része. Időnként megkeresi azokat az adatokat a halomban, amelyekre már egyetlen hivatkozás sem mutat, és felszabadítja a helyüket; C#-ban ezért semmit nem kell kézzel törölni. A program utolsó sora után a `[99, 2, 3]` tömbre már csak a `first` mutat. Ha az is új tömböt kapna, a régire senki nem hivatkozna, és a szemétgyűjtő eltakarítaná.
>
> Bővebben: [A szemétgyűjtés alapjai](https://learn.microsoft.com/dotnet/standard/garbage-collection/fundamentals)

**Működés:**

1. Írd le papírra, szerinted mit ír ki a program a hét sorban.
2. Futtasd le, és hasonlítsd össze. Ahol tévedtél, olvasd el újra az „Új elem” dobozt, és nézd meg az ábrát.
3. Tegyél töréspontot a 4. kiírás sorára, és nézd meg a Locals ablakban a `first`, a `second` és a `copy` elemeit (a változó előtti kis háromszöggel nyitható ki).

**Ellenőrizd:**

| Sor | Mi az elvárt eredmény? |
|---|---|
| 1. | `a = 5, b = 6`: értéktípus, a másolat független |
| 2. | `first[0] = 99, second[0] = 99`: egy tömb, két név |
| 3. | `colors.Count = 3`: a lista is referenciatípus |
| 4. | `first[1] = 2, copy[1] = 0`: a `copy` valódi másolat |
| 5. | `word = alma, other = almafa`: a `string` nem módosítható |
| 6. | `x == y: False, x[0] == y[0]: True`: két külön tömb, egyforma elemekkel |
| 7. | `first[0] = 99, second[0] = 7`: a `second` új tömbre mutat, a `first` maradt |

**Továbbfejlesztési lehetőségek:**

- Készíts kétdimenziós tömböt, add értékül egy másik változónak, és módosíts egy elemét. Mit vársz?
- Ez a különbség a metódusoknál (05. fejezet) lesz igazán fontos: ha egy metódus tömböt kap, és módosítja, a hívó is látja a változást. Jegyezd meg ezt a feladatot.

> **Háttér: ki takarít a memóriában?**
>
> A régebbi nyelvekben (például a C-ben) a memória visszaadása a programozó dolga: amit lefoglalt, azt neki kell felszabadítania. Ha elfelejti, a program egyre több memóriát foglal; ez a memóriaszivárgás (memory leak). Ha túl korán teszi, a program olyan adathoz nyúl, amely már nincs ott.
>
> A szemétgyűjtést John McCarthy amerikai kutató találta ki 1959 körül, a Lisp nyelvhez: a futó program időnként maga keresi meg, mire nem hivatkozik már semmi, és azt a helyet újra felhasználja. Az ötlet sokáig lassúnak számított. Ma a legtöbb elterjedt nyelv így működik: a C#, a Java, a Python és a JavaScript is.

---

## 3.6 Traffipax

**Cél:** az út mellé szerelt sebességmérő rögzíti az elhaladó járművek rendszámát és sebességét; a megengedett sebesség 90 km/h. A program legfeljebb 10 jármű adatait kéri be; üres rendszámnál abbahagyja (sebességet ekkor már nem kér). A végén kiírja a gyorshajtók rendszámát, sebességét és a túllépést, vagy azt, hogy nem volt gyorshajtó.

**Minta kimenet:**

<!-- színek: 12:3-37 sárga; 13:3-36 sárga -->
```text
1. rendszám (Enter: vége): «ABC-123»
   sebesség (km/h): «85»
2. rendszám (Enter: vége): «RBX-456»
   sebesség (km/h): «112»
3. rendszám (Enter: vége): «AAAA-999»
   sebesség (km/h): «gyors»
   sebesség (km/h): «91»
4. rendszám (Enter: vége): «KLM-777»
   sebesség (km/h): «90»
5. rendszám (Enter: vége): «»
Mért járművek: 4
  Gyorshajtó: RBX-456, 112 km/h (+22)
  Gyorshajtó: AAAA-999, 91 km/h (+1)
```

A gyorshajtók sora sárga. Ha nem volt gyorshajtó, az erről szóló sor zöld.

> **Új elem: párhuzamos listák**
>
> ```csharp
> List<string> plates = [];
> List<int> speeds = [];
> …
> plates.Add(plate);
> speeds.Add(speed);
> …
> for (int i = 0; i < plates.Count; i++)
> {
>     if (speeds[i] > SpeedLimit) { … plates[i] … }
> }
> ```
>
> Két lista, amelyek azonos indexű elemei összetartoznak: a `plates[2]` rendszámú autó sebessége a `speeds[2]`. Ez működik, de figyelni kell, hogy a két lista mindig együtt bővüljön, és sose rendezd csak az egyiket (3.1). A 08. fejezetben egy jármű adatai egyetlen objektumba kerülnek, és egy lista elég lesz.

**Működés:**

1. Konstansok: a sebességhatár (90) és a járművek legnagyobb száma (10).
2. Ciklus: kérd be a rendszámot; ha nem üres, kérd be a sebességet (pozitív egész, ellenőrzéssel), és tedd mindkettőt a saját listájába.
3. Írd ki a mért járművek számát, majd `for` ciklussal a gyorshajtókat sárgával. Számold meg őket; ha nem volt, írd ki zölddel, hogy nem volt gyorshajtó.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A minta kimenet bemenetei | 4 jármű, 2 gyorshajtó; a 90 km/h-s KLM-777 nem gyorshajtó (`>`) |
| Egyetlen autó, 85 km/h | `Nem volt gyorshajtó.` (zölddel) |
| Elsőre Enter | `Mért járművek: 0`, `Nem volt gyorshajtó.` |
| 10 autó után | a program nem kér 11. rendszámot |
| A sebességnél `0` vagy `-50` | újra kérdez |

**Továbbfejlesztési lehetőségek:**

- Írd ki a leggyorsabb járművet és az átlagsebességet.
- A bírság: 10 km/h túllépésig 30 000 Ft, 30 km/h-ig 50 000 Ft, felette 100 000 Ft (`switch` kifejezés). Írd ki a gyorshajtók mellé.
- Ugyanaz a rendszám többször is szerepelhet. Írd ki, melyik autó volt a legtöbbször gyorshajtó.

---

## 3.7 Szótárfüzet

**Cél:** angol–magyar szótárfüzet informatikai szavakkal. A füzetben négy szó már benne van. A program angol szót kér: ha ismeri, kiírja a jelentését; ha nem, megkérdezi, és megjegyzi. Üres sorra (Enter) kiírja a füzet teljes tartalmát.

**Minta kimenet:**

<!-- színek: 1:1-32 cián; 5:3-34 sárga; 9:1-21 cián -->
```text
Angol–magyar szótárfüzet (4 szó)
Angol szó (Enter: vége): «mouse»
  mouse: egér
Angol szó (Enter: vége): «printer»
  Ezt még nem ismerem. Mit jelent? «nyomtató»
Angol szó (Enter: vége): «printer»
  printer: nyomtató
Angol szó (Enter: vége): «»
A füzetben 5 szó van:
  keyboard   billentyűzet
  mouse      egér
  screen     képernyő
  folder     mappa
  printer    nyomtató
```

A cím és a lista fejsora cián, a visszakérdezés sárga.

> **Új elem: szótár (`Dictionary<TKey, TValue>`)**
>
> <!-- pdf-breakable -->
>
> A listában az elemet a **sorszáma** (indexe) alapján éred el: `names[2]`. A **szótárban** (dictionary) a sorszám helyén egy általad választott **kulcs** (key) áll, és ahhoz tartozik az **érték** (value). Úgy működik, mint a szótárfüzet: a szó a kulcs, a jelentése az érték.
>
> ```csharp
> Dictionary<string, string> meanings = [];      // a kulcs típusa string, az értéké is string
> meanings["mouse"] = "egér";                    // új kulcs–érték pár
> meanings["screen"] = "képernyő";
>
> Console.WriteLine(meanings["mouse"]);          // egér: az érték a kulcs alapján
> Console.WriteLine(meanings.Count);             // 2: a párok száma
> ```
>
> | Mit szeretnél? | Hogyan? |
> |---|---|
> | Új pár felvétele | `meanings["folder"] = "mappa";` |
> | Meglévő érték átírása | ugyanígy: `meanings["mouse"] = "egér (eszköz)";` |
> | Érték kiolvasása | `meanings["mouse"]` |
> | Van-e ilyen kulcs? | `meanings.ContainsKey("mouse")` (`true` vagy `false`) |
> | Pár törlése | `meanings.Remove("mouse");` |
> | Hány pár van? | `meanings.Count` |
>
> - A típus neve után két típus áll: elöl a kulcsé, utána az értéké (a 3.2 feladat listájának egy típusparamétere volt, a szótárnak kettő van). A `Dictionary<string, int>` szótárban a kulcs szöveg, az érték egész szám.
> - **A kulcs egyedi.** Egy kulcshoz egy érték tartozik; ha meglévő kulcsnak adsz értéket, a régi érték elvész.
> - **Nem létező kulcs olvasása hiba.** Ha nincs `printer` kulcs, a `meanings["printer"]` leállítja a programot (`KeyNotFoundException`). Olvasás előtt kérdezz rá: `ContainsKey`.
> - A kulcs betűre pontos: a `"mouse"` és a `"Mouse"` két külön kulcs.
>
> Bejárás: a szótár elemei **kulcs–érték párok**, a típusuk `KeyValuePair<TKey, TValue>`. A pár két része a `Key` és a `Value`:
>
> ```csharp
> foreach (KeyValuePair<string, string> pair in meanings)
> {
>     Console.WriteLine($"{pair.Key}: {pair.Value}");
> }
> ```
>
> A szótár keresésre való, nem sorba rakásra: a bejárás sorrendjére ne építs (többnyire a felvétel sorrendje, de ezt a szótár nem ígéri).
>
> Bővebben: [Dictionary](https://learn.microsoft.com/dotnet/api/system.collections.generic.dictionary-2), [Asszociatív tömb (Dictionary)](https://csharptutorial.hu/docs/hellovilag-hellocsharp/6-adatstrukturak/asszociativ-tomb-dictionary/)

> **Jó tudni: lista vagy szótár?**
>
> - **Lista** kell, ha az adatokat sorban tárolod és sorban járod be, vagy ha ugyanaz az adat többször is szerepelhet.
> - **Szótár** kell, ha egy adatot egy másik alapján keresel: a szóhoz a jelentését, a névhez a pontszámot, a rendszámhoz a sebességet. A 3.6 két párhuzamos listájában egy autó sebességéhez előbb a rendszám sorszámát kellene megkeresni (`IndexOf`); a szótárban a rendszám maga a kulcs.

**Működés:**

1. Hozz létre egy `Dictionary<string, string>` szótárat, és vedd fel a négy szót: `keyboard` (billentyűzet), `mouse` (egér), `screen` (képernyő), `folder` (mappa).
2. Írd ki a címet a szavak számával (`Count`).
3. Ciklus: kérj be egy angol szót. Ha nem üres, és a szótár ismeri (`ContainsKey`), írd ki a jelentését. Ha nem ismeri, kérd be a jelentését, és vedd fel a szótárba.
4. Üres sor után írd ki a szavak számát, majd `foreach` ciklussal az összes párt: a kulcsot 10 karakter szélesen, balra igazítva (`{pair.Key,-10}`).

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A minta kimenet bemenetei | a `printer` elsőre ismeretlen, másodszorra már megvan; a végén 5 szó |
| Elsőre Enter | a négy eredeti szó |
| `Mouse` nagy kezdőbetűvel | a program nem ismeri, új szóként veszi fel; a végén a `mouse` és a `Mouse` is szerepel |
| A `ContainsKey` vizsgálat nélkül, rögtön `meanings[word]`, ismeretlen szóval | a program leáll: `KeyNotFoundException: The given key 'printer' was not present in the dictionary.` |
| A ciklus előtt még egy sor: `meanings["mouse"] = "egér (eszköz)";` | továbbra is 4 szó; a `mouse` jelentése az új |

**Továbbfejlesztési lehetőségek:**

- Írd ki a szavakat ábécérendben: a kulcsokból készíts listát (`List<string> words = [.. meanings.Keys];`), rendezd, és a listán végigmenve olvasd ki a jelentéseket.
- Kikérdező: sorsolj egy szót a kulcsok listájából, kérdezd meg a jelentését, és írd ki, jó volt-e a válasz.
- Írd át a 3.6 feladatot szótárral: a kulcs a rendszám, az érték a sebesség. Mi történik, ha ugyanaz a rendszám kétszer halad el? Mikor jobb mégis a két lista?

---

## 3.8 Szekrénysor

**Cél:** az iskola öltözőjében 100 szekrény áll sorban, mind zárva. Száz diák sorban végigmegy a szekrénysoron. Az 1. diák minden szekrényt kinyit. A 2. diák minden második szekrény állapotát megváltoztatja (ha nyitva van, bezárja, ha zárva, kinyitja), a 3. diák minden harmadikét, és így tovább, egészen a 100. diákig, aki csak a 100. szekrényhez nyúl. Melyik szekrények maradnak nyitva? Ez a fejezet záró feladata.

(Az informatika alapismeretek 2006. májusi emelt szintű érettségi egyik feladata alapján.)

**Minta kimenet:**

```text
Nyitva maradt: 1 4 9 16 25 36 49 64 81 100
Nyitott szekrények: 10
```

> **Új elem: `bool` tömb és tagadás**
>
> ```csharp
> bool[] open = new bool[LockerCount + 1];   // minden elem false: zárva
> open[locker] = !open[locker];              // megfordítja az állapotot
> ```
>
> - A szekrények 1-től 100-ig vannak számozva, a tömb 0-tól. Ha a tömböt eggyel nagyobbra hozod létre, és a 0. elemet nem használod, a szekrény száma maga az index: nem kell mindenhol `- 1`. Ez a fogás akkor jó, ha a szöveg 1-től számozott dolgokról szól; írd mellé megjegyzésben, hogy a 0. elem üres.
> - A `!` megfordítja a `bool` értékét.

**Működés:**

1. Konstans: a szekrények száma (100). Hozd létre a `bool` tömböt.
2. Külső ciklus a diákokon (1-től 100-ig). Belső ciklus a diák szekrényein: a diák sorszámától indul, és a diák sorszámával lép (`locker += student`).
3. A belső ciklusban fordítsd meg a szekrény állapotát.
4. A végén írd ki a nyitott szekrények számát egy sorban, és a darabszámukat.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Futtatás | 10 nyitott szekrény: 1, 4, 9, …, 100 (a négyzetszámok) |
| A szekrények száma 10 | 1, 4, 9: 3 nyitott szekrény |
| A tömb mérete `LockerCount` (`+ 1` nélkül) | leáll a 100. szekrénynél: `IndexOutOfRangeException` |
| A belső ciklus `locker++` lépéssel | minden diák a saját sorszámától kezdve minden szekrényhez nyúl: más eredmény |

**Továbbfejlesztési lehetőségek:**

- Írd ki, hányszor nyúltak az egyes szekrényekhez. Mi a közös a nyitva maradtakban?
- Kérd be a szekrények számát (1–1000), és ellenőrizd, hogy a nyitott szekrények száma mindig a szám négyzetgyökének egészrésze (`(int)Math.Sqrt(n)`).
- Írd ki a szekrénysor állapotát 10 × 10-es rácsban (`#` nyitott, `.` zárt); a nyitott szekrény jele legyen zöld.

---

## Összefoglalás

- Tömb: `int[] a = [1, 2, 3];` vagy `new int[5]`. Mérete rögzített (`Length`), az index 0-tól `Length - 1`-ig megy. Rendezés: `Array.Sort(a)`.
- Lista: `List<string> names = [];`, bővül (`Add`, `Insert`), szűkül (`Remove`, `RemoveAt`), elemszám: `Count`. Keresés: `Contains`, `IndexOf`. Rendezés: `names.Sort()`. Utolsó elem: `names[^1]`. A `List<T>` típusparamétere (`T`) az elemek típusa.
- Bejárás: `for`, ha kell az index; `foreach`, ha csak az elemek. Kiírás egy sorban: `string.Join(", ", names)`.
- Kétdimenziós tömb: `bool[,] t = new bool[5, 8];`, elem: `t[sor, oszlop]`, méretek: `GetLength(0)`, `GetLength(1)`.
- Értéktípus (`int`, `double`, `bool`): az értékadás másol. Referenciatípus (tömb, lista, osztály): az értékadás a hivatkozást másolja, a két név ugyanarra az adatra mutat. Másolat: `[.. first]`. A `string` nem módosítható.
- A változók a veremben vannak, a tömbök, a listák és az objektumok a halomban. Amire már semmi nem hivatkozik, azt a szemétgyűjtő felszabadítja.
- Párhuzamos listák: azonos indexű elemek tartoznak össze. Működik, de könnyű elrontani; a 08. fejezetben az objektumlista váltja fel.
- Szótár: `Dictionary<string, string> meanings = [];`, kulcshoz érték. Felvétel és átírás: `meanings["mouse"] = "egér";`, olvasás: `meanings["mouse"]`. A kulcs egyedi; nem létező kulcs olvasása hiba, előtte `ContainsKey`. Bejárás: `foreach (KeyValuePair<string, string> pair in meanings)`, benne `pair.Key` és `pair.Value`.

A fejezet mintái egy programban:

```csharp
#nullable disable
int[] scores = [12, 7, 15, 9];                    // tömb: rögzített méret
List<string> passed = [];                         // lista: bővíthető

string[] names = ["Anna", "Bence", "Csilla", "Dani"];
for (int i = 0; i < scores.Length; i++)           // index: 0 … Length - 1
{
    if (scores[i] >= 10)
    {
        passed.Add(names[i]);                     // a végére fűz
    }
}
Console.WriteLine($"Megfelelt: {passed.Count} fő ({string.Join(", ", passed)})");

int[] sameScores = scores;                        // referencia: ugyanaz a tömb
sameScores[1] = 10;
Console.WriteLine($"scores[1] = {scores[1]}");    // 10 lett

int[,] table = new int[2, 3];                     // kétdimenziós tömb: 2 sor, 3 oszlop
table[1, 2] = 5;
Console.WriteLine($"{table.GetLength(0)} × {table.GetLength(1)}, utolsó elem: {table[1, 2]}");

Dictionary<string, int> scoreByName = [];         // szótár: kulcs a név, érték a pontszám
for (int i = 0; i < names.Length; i++)
{
    scoreByName[names[i]] = scores[i];
}
if (scoreByName.ContainsKey("Csilla"))            // nem létező kulcs olvasása hiba lenne
{
    Console.WriteLine($"Csilla pontszáma: {scoreByName["Csilla"]}");
}
```

A program kimenete: `Megfelelt: 2 fő (Anna, Csilla)`, `scores[1] = 10`, `2 × 3, utolsó elem: 5`, `Csilla pontszáma: 15`.

## Mit ír ki?

Előbb gondold végig papíron, utána futtasd le.

**1.**

```csharp
int[] numbers = [4, 8, 15, 16, 23, 42];
Console.WriteLine($"A: {numbers[2]}");
Console.WriteLine($"B: {numbers.Length}");
Console.WriteLine($"C: {numbers[numbers.Length - 1]}");
Console.WriteLine($"D: {numbers[^2]}");
int sum = 0;
for (int i = 0; i < numbers.Length; i += 2)
{
    sum += numbers[i];
}
Console.WriteLine($"E: {sum}");
```

**2.**

```csharp
List<string> fruits = ["szilva", "alma"];
fruits.Add("körte");
fruits.Insert(0, "dió");
fruits.Remove("alma");
Console.WriteLine($"A: {fruits.Count}");
Console.WriteLine($"B: {string.Join(" ", fruits)}");
fruits.Sort();
Console.WriteLine($"C: {fruits[0]}");
Console.WriteLine($"D: {fruits.Contains("Alma")}");
Console.WriteLine($"E: {fruits.IndexOf("szilva")}");
```

**3.**

```csharp
int[] p = [1, 2, 3];
int[] q = p;
int[] r = [.. p];
q[0] = 10;
r[1] = 20;
Console.WriteLine($"A: {p[0]} {p[1]}");

int[,] grid = new int[3, 4];
grid[2, 3] = 1;
Console.WriteLine($"B: {grid.Length} {grid.GetLength(0)} {grid.GetLength(1)}");

string s = "nap";
string t = s;
t = t + "fény";
Console.WriteLine($"C: {s}");
```

**4.**

```csharp
Dictionary<string, int> stock = [];
stock["toll"] = 12;
stock["füzet"] = 5;
stock["toll"] = 9;
stock["radír"] = stock["füzet"] + 1;
Console.WriteLine($"A: {stock.Count}");
Console.WriteLine($"B: {stock["toll"]}");
Console.WriteLine($"C: {stock.ContainsKey("Toll")}");
stock.Remove("füzet");
Console.WriteLine($"D: {stock.Count} {stock.ContainsKey("füzet")}");
Console.WriteLine($"E: {stock["radír"]}");
```

## Kapott program: bevásárlólista

A `ch03-shopping-list.cs` fájl a jegyzet `given-programs` mappájában van. Készíts új projektet, a program szövegét másold a `Program.cs` fájlba, és futtasd le, mielőtt bármit átírsz.

```csharp
// Kapott program a 3. fejezethez: bevásárlólista.
#nullable disable
List<string> items = ["kenyér", "tej", "alma", "sajt", "tej"];

Console.WriteLine($"A listán {items.Count} tétel van.");
for (int i = 0; i <= items.Count; i++)
{
    Console.WriteLine($"{i + 1}. {items[i]}");
}

items.Remove("tej");
Console.WriteLine($"Tej nélkül: {items.Count} tétel");
```

**Előbb értsd meg:**

1. A program kiírja az öt tételt, aztán leáll. Melyik sor a hibás, és mit jelent a hibaüzenet (`ArgumentOutOfRangeException: Index was out of range.`)? Miért nem `IndexOutOfRangeException`, mint a tömbnél?
2. Javítsd ki ideiglenesen a hibát, és futtasd újra. Hány tétel marad a `Remove` után, és miért nem 3?
3. Mi lenne, ha a listát `foreach` ciklussal írnád ki? Elkövethető-e ott ugyanez a hiba?

**Módosítsd:**

1. Javítsd ki a kiírást.
2. A program elején kérjen be további tételeket, amíg üres sort nem kap. Ami már a listán van, azt ne vegye fel újra.
3. Minden tejet töröljön a listáról (`while` ciklus a `Contains` és a `Remove` segítségével).
4. A végén rendezze a listát, és írja ki egy sorban, vesszővel elválasztva, a tételek számával együtt.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Az eredeti program | öt tétel, utána `ArgumentOutOfRangeException` |
| A módosított program, bemenet: `körte`, `tej`, Enter | 6 tétel (a második `tej` nem kerül fel újra); `Tej nélkül, ábécérendben: alma, kenyér, körte, sajt (4 tétel)` |
| A módosított program, elsőre Enter | 5 tétel; tej nélkül 3 tétel: `alma, kenyér, sajt` |

## Gyakorló feladatok

1. **Véletlen tömb.** Tölts fel egy 20 elemű tömböt 50 és 150 közötti véletlen számokkal, rendezd, és írd ki. Írd ki az összegüket, az átlagukat és azt, hány 0-ra végződő szám van köztük.
2. **Növekvő sorozat.** Tölts fel egy 20 elemű tömböt kétjegyű véletlen számokkal úgy, hogy minden elem legalább akkora legyen, mint az előző (rendezés nélkül: a következő szám az előzőtől 99-ig sorsolódjon).
3. **Páratlanok és különbözők.** Tölts fel egy 50 elemű tömböt kétjegyű páratlan véletlen számokkal, és döntsd el, szerepel-e köztük a 13. Utána tölts fel egy 50 elemű listát kétjegyű, **különböző** véletlen számokkal. (Miért nem lehetne a második listát csupa különböző **páratlan** kétjegyű számmal feltölteni?)
4. **Átutalások.** Egy bank 12 napon át rögzíti az átutalások számát. Kérd be őket egy tömbbe, és írd ki a napi átlagot, valamint azt, hány napon volt az átlagnál több átutalás.
5. **Internetezés.** Egy 10 fős csoport tagjainak neve egy tömbben van (gyűjteménykifejezéssel add meg), a napi internetezésük órában egy másik tömbben (0 és 9 közötti véletlen számok). Írd ki az átlagot, azt, hányan interneteznek két óránál többet, és hogy van-e, aki egyáltalán nem.
6. **Torpedó.** Egy 10 × 10-es `bool[,]` tábla mezői kezdetben üresek (`false`). Helyezz el rajta véletlenszerűen 10 hajót (két hajó nem kerülhet ugyanarra a mezőre), és rajzold ki a táblát sor- és oszlopjelöléssel (`A`–`J`, `1`–`10`): a hajó jele `H`, az üres mezőé `.`. A jelölések ciánok, a hajók sárgák.
7. **Lista műveletei.** Indulj a `["hétfő", "kedd", "csütörtök", "péntek"]` listából. Szúrd be a szerdát a helyére (`Insert`), fűzd a végére a szombatot és a vasárnapot, töröld a pénteket (`Remove`), és írd ki a listát minden lépés után. Melyik index lett a csütörtöké? A végén írd ki a napokat fordított sorrendben, `for` ciklussal visszafelé haladva.
8. **Fővárosok.** Egy szótár kulcsa az ország, értéke a főváros; legalább hat párt adj meg a programban. Kérj be országokat üres sorig: ha a szótár ismeri, írd ki a fővárosát, ha nem, írd ki, hogy nincs a szótárban. A végén írd ki az összes párt `ország: főváros` formában és a párok számát.
9. **Mi lett vele?** Írj programot, amely egy tömböt két külön változón keresztül módosít, és egy másolaton keresztül is. Írd ki az eredményt, és magyarázd el megjegyzésben, miért ez lett (3.5).
10. **Hőmérsékleti napló.** Egy hét minden napján négyszer mérték a hőmérsékletet (`double[7, 4]`, a mérések legyenek a programban megadva). Írd ki naponként az átlagot és a napi legnagyobb ingadozást (a legnagyobb és a legkisebb mérés különbsége).

> **Vizsgaszemmel.**
>
> - **Lista a tömb helyett:** a vizsgafeladatok adatainak száma jellemzően előre nem ismert (egy fájl ismeretlen számú sora), ezért az adatokat listába olvassuk. Tömbbel csak akkor dolgozz, ha a méret biztosan rögzített (például a hét napjai).
> - **Index és darabszám:** a `for` ciklus feltétele `i < lista.Count`, nem `<=`. Az utolsó elem indexe `Count - 1`.
> - **Párhuzamos listák helyett objektumlista:** a vizsgán az adatokat saját osztály példányaiba olvassuk be (08–09. fejezet). Ez a fejezet megmutatta, miért: két lista könnyen szétcsúszik.
> - **Referencia:** ha egy listát átadsz egy másik változónak, nem másolatot kapsz. Ha másolat kell, kérd kifejezetten (`[.. lista]`).

<!-- pdf-page-break -->

# 04 – Szövegek

| | |
|---|---|
| **Témakör** | a `string` mint karakterek sora (`Length`, indexelés, `^1`); `char` és a `char.Is…` vizsgálatok; szövegmetódusok (`ToUpper`, `ToLower`, `Trim`, `Contains`, `StartsWith`, `EndsWith`, `IndexOf`, `Replace`); tartomány (`s[1..3]`, `s[..2]`, `s[^2..]`) és `Substring`; darabolás (`Split` több elválasztóval, `StringSplitOptions`); `ToCharArray`, `new string(…)`; `StringBuilder`; `Random.Shared.Shuffle`; haladóknak: reguláris kifejezés (`Regex`), szó szerinti szöveg (`@"…"`) |
| **Előfeltétel** | 03. fejezet: tömb, lista, `foreach`, `Array.Sort`, `string.Join`; a `string` nem módosítható (3.5); 02. fejezet: `switch` kifejezés, `do`–`while` |
| **Törzsfeladatok** | 4.1, 4.2, 4.3, 4.4, 4.6, 4.7 |
| **Becsült idő** | kb. 9 tanóra |
| **Forrás** | a 4.1–4.5 és a 4.7 feladat, valamint az 1–6. gyakorló feladat Molnár Judit Zita feladatai alapján készült |

A programok adatainak nagy része szöveg: név, cím, jelszó, egy fájl egy sora. Ebben a fejezetben szétszeded a szöveget karakterekre és szavakra, keresel benne, átalakítod, és újat építesz belőle. Ami a 3.5-ben kiderült, itt mindenütt számít: a `string` nem módosítható, minden szövegmetódus **új** szöveget ad vissza.

**Olvasnivaló a fejezethez** (csharptutorial.hu, *Helló C#! Helló Világ!*): [Szövegek kezelése, formázása](https://csharptutorial.hu/docs/hellovilag-hellocsharp/3-alkalmazaskeszites-alapjai/szovegek-kezelese-formazasa/).

---

## 4.1 Mondatelemző

**Cél:** a program bekér egy mondatot, és kiírja a hosszát, nagy- és kisbetűvel, visszafelé, megszámolja benne az „e” betűket és a szavakat, végül az utolsó írásjel alapján megmondja a mondat típusát.

**Minta kimenet:**

```text
Írj be egy mondatot: «  Holnap is   esni fog az eső?  »
Hossza: 28 karakter
Nagybetűvel: HOLNAP IS   ESNI FOG AZ ESŐ?
Kisbetűvel: holnap is   esni fog az eső?
Visszafelé: ?őse za gof inse   si panloH
Az „e” betűk száma: 2
Szavak száma: 6
Mondattípus: kérdő
```

> **Új elem: a szöveg mint karakterek sora**
>
> ```csharp
> string word = "alma";
> char first = word[0];          // 'a'
> char last = word[^1];          // 'a'
> foreach (char c in word)       // a, l, m, a
> {
>     Console.Write(c);
> }
> ```
>
> - A `string` karakterek (`char`) sora. A hossza `Length`, a karaktereit index alapján éred el, mint a tömb elemeit: az első `word[0]`, az utolsó `word[^1]` vagy `word[word.Length - 1]`.
> - A `char` **egyetlen** karakter, aposztrófok közé írjuk: `'a'`, `'?'`, `' '`. A `"a"` viszont egy karakterből álló szöveg (`string`). A kettő nem ugyanaz: `word[0] == "a"` le sem fordul (CS0019).
> - Egy karaktert olvasni lehet, átírni nem: `word[0] = 'A';` fordítási hiba (CS0200), mert a `string` nem módosítható. Új szöveget építeni lehet: `reversed += c;`.
> - Üres szövegnek (`""`) nincs `[0]` és `[^1]` eleme: `IndexOutOfRangeException`.
>
> Bővebben: [Karakterláncok](https://learn.microsoft.com/dotnet/csharp/programming-guide/strings/), [char típus](https://learn.microsoft.com/dotnet/csharp/language-reference/builtin-types/char)

> **Új elem: szövegmetódusok**
>
> Egyik sem módosítja az eredeti szöveget: az eredmény új szöveg (vagy szám, `bool`), amit eltárolsz vagy kiírsz.
>
> | Metódus | Példa | Eredmény |
> |---|---|---|
> | `ToUpper()`, `ToLower()` | `"Alma".ToUpper()` | `"ALMA"` |
> | `Trim()` | `"  alma ".Trim()` | `"alma"` (csak a két végéről vág) |
> | `Contains(x)` | `"körte".Contains("rt")` | `true` (kis- és nagybetűt megkülönbözteti) |
> | `StartsWith(x)`, `EndsWith(x)` | `"körte".EndsWith("te")` | `true` |
> | `IndexOf(x)`, `LastIndexOf(x)` | `"banán".IndexOf('a')` | `1` (az első előfordulás indexe; ha nincs: −1) |
> | `Replace(régi, új)` | `"banán".Replace("n", "")` | `"baá"` (minden előfordulást cserél) |
> | `Split(c)` | `"a b".Split(' ')` | `["a", "b"]` (3.4) |
>
> - A szavak számlálásánál vigyázz: a `Split(' ')` két egymás melletti szóköz között **üres** darabot is ad. Ezt hagyja el a `StringSplitOptions.RemoveEmptyEntries`: `sentence.Split(' ', StringSplitOptions.RemoveEmptyEntries)`.
>
> Bővebben: [String osztály metódusai](https://learn.microsoft.com/dotnet/api/system.string), [Szövegek kezelése, formázása](https://csharptutorial.hu/docs/hellovilag-hellocsharp/3-alkalmazaskeszites-alapjai/szovegek-kezelese-formazasa/)

**Működés:**

1. Kérd be a mondatot, és rögtön vágd le a két végéről a szóközöket (`Trim`).
2. Írd ki a hosszát, nagybetűvel és kisbetűvel.
3. Egy `for` ciklussal haladj hátulról előre, és fűzd a karaktereket egy üres szöveghez.
4. Egy `foreach` ciklussal számold meg az „e” betűket a kisbetűs változatban (így a nagy `E` is számít).
5. Darabold a mondatot szóközöknél, az üres darabok nélkül, és írd ki a darabok számát.
6. Ha a mondat nem üres, az utolsó karakterére írj `switch` kifejezést (2.1): `'?'` kérdő, `'!'` felkiáltó vagy felszólító, `'.'` kijelentő, minden más: nincs a végén írásjel.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A minta kimenet mondata | 28 karakter (a belső szóközök megmaradnak), 6 szó, kérdő |
| A darabolás `RemoveEmptyEntries` nélkül | `Szavak száma: 8`: a három szóköz között két üres darab van |
| `Éva éppen evett.` | 3 „e” betű: az `é` másik karakter, nem számít bele |
| Csak Enter | `Hossza: 0 karakter`, `Mondattípus: üres a mondat` |
| Az üres mondat vizsgálata nélkül, csak Enter | `IndexOutOfRangeException`: az üres szövegnek nincs utolsó karaktere |

**Továbbfejlesztési lehetőségek:**

- Számold meg a magánhangzókat is (`"aáeéiíoóöőuúüű".Contains(c)`).
- Írd ki a leghosszabb szót.
- Döntsd el, hogy a mondat nagybetűvel kezdődik-e (`char.IsUpper(sentence[0])`).

> **Háttér: az ASCII-tól a Unicode-ig**
>
> A számítógép a betűket is számként tárolja; hogy melyik szám melyik betű, azt egy kódtábla mondja meg. Az 1963-as amerikai ASCII tábla 128 kódot tartalmazott: az angol ábécét, a számjegyeket, az írásjeleket és néhány vezérlőjelet. Ékezetes betű nem fért bele, ezért később minden nyelvterület saját kiegészítést kapott. A Nyugat-Európának szánt táblából hiányzott az ő és az ű: régi weboldalakon és feliratokban ezért áll néha „õ” az „ő”, és „û” az „ű” helyén.
>
> A megoldás a **Unicode** (1991): egyetlen közös tábla a világ minden írásának, ma már jóval több mint százezer jellel, az emojikkal együtt. A C# `char` és `string` típusa Unicode-ot használ, ezért működik gond nélkül az „árvíztűrő tükörfúrógép”. Fájlba leggyakrabban az UTF-8 nevű kódolással kerül a szöveg (a 09. fejezetben lesz róla szó); ezt Ken Thompson és Rob Pike tervezte 1992-ben.

---

## 4.2 Budapesti kerület

**Cél:** a budapesti irányítószám második és harmadik számjegye a kerület sorszáma (1137: XIII. kerület). A program bekér egy irányítószámot, ellenőrzi, és kiírja a kerületet római számmal.

**Minta kimenet:**

<!-- színek: 2:1-13 sárga -->
```text
Budapesti irányítószám: «1137»
XIII. kerület
```

A kerület sárga; a hibaüzenetek pirosak.

> **Új elem: tartomány és `Substring`**
>
> ```csharp
> string zip = "1137";
> string district = zip[1..3];     // "13": az 1. indextől a 3. előttig
> string tail = zip[2..];          // "37": a 2. indextől a végéig
> string head = zip[..2];          // "11": az elejétől a 2. előttig
> string end = zip[^2..];          // "37": az utolsó két karakter
> string same = zip.Substring(1, 2);   // "13": az 1. indextől 2 karakter
> ```
>
> - A tartomány (range) `[kezdet..vég]` alakú: a kezdet benne van, a vég **már nincs**. Ezért `[1..3]` két karakter (az 1. és a 2. indexű), és a hossza `vég − kezdet`.
> - Bármelyik vége elhagyható; a `^` hátulról számol (`^2` az utolsó előtti).
> - A `Substring(kezdet, hossz)` ugyanezt tudja, csak a második szám a **hossz**. A régebbi programokban ezt látod; a tartomány rövidebb, és nem kell számolni.
> - Ha a tartomány kilóg a szövegből, a program leáll: `ArgumentOutOfRangeException`.
> - Ha csak az a kérdés, hogy egy szöveg szám-e, az eredmény nem kell: `int.TryParse(zip, out _)`. Az `_` jelentése: az értéket eldobjuk.
>
> Bővebben: [Indexek és tartományok](https://learn.microsoft.com/dotnet/csharp/tutorials/ranges-indexes), [String.Substring](https://learn.microsoft.com/dotnet/api/system.string.substring)

**Működés:**

1. Tömbbe tedd a római számokat I-től XXIII-ig (Budapestnek 23 kerülete van).
2. Kérd be az irányítószámot, és vágd le róla a szóközöket.
3. Érvényes, ha 4 karakter hosszú, az első karaktere `'1'`, és szám.
4. Ha érvényes, a 2–3. számjegyből (`zip[1..3]`) számot csinálj. Ha 1 és 23 közé esik, írd ki sárgával a tömb megfelelő elemét (vigyázz: a tömb 0-tól indexel), különben pirossal azt, hogy nincs ilyen kerület. A formai hibáról szóló üzenet is piros.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| `1011` | `I. kerület` |
| `1239` | `XXIII. kerület` |
| `1000`, illetve `1240` | `Nincs 0. kerület.`, illetve `Nincs 24. kerület.` |
| `2600` | `A budapesti irányítószám négy számjegy, és 1-gyel kezdődik.` |
| `1a23` | ugyanez az üzenet: a `TryParse` nem tudta számmá alakítani |
| `zip[1..3]` helyett `zip[1..2]` | `1137` esetén `I. kerület`: a tartomány vége már nincs benne, csak egy számjegy maradt |

**Továbbfejlesztési lehetőségek:**

- A kerület mellé írd ki a nevét is (I. Várkerület, II., …, a nevek egy második tömbben).
- A program ismételten kérjen irányítószámot, amíg üres sort nem kap.

---

## 4.3 Felhasználónév

**Cél:** egy iskolai rendszer felhasználónevet javasol a diákoknak. A program bekéri a vezeték- és a keresztnevet, ékezet nélküli kisbetűsre alakítja, és három javaslatot ad: a vezetéknév első két betűje és a keresztnév első két betűje; a vezetéknév első két betűje és a keresztnév utolsó két betűje; a vezetéknév első három betűje és egy háromjegyű véletlen szám.

**Minta kimenet** (a szám véletlen):

<!-- színek: 3:1-26 cián -->
```text
Vezetéknév: «Szőke»
Keresztnév: «Ádám»
Javasolt felhasználónevek:
  szad
  szam
  szo303
```

> **Új elem: keresés karakterre és ékezetmentesítés**
>
> ```csharp
> const string Accented = "áéíóöőúüű";
> const string Plain = "aeiooouuu";
>
> int index = Accented.IndexOf('ő');   // 5
> char plain = Plain[index];          // 'o'
> ```
>
> - Az `IndexOf` megmondja, hányadik helyen áll a karakter a szövegben, vagy −1-et ad, ha nincs benne. Két egyforma hosszú szöveg azonos helyén álló karakterek így „összepárosíthatók”: ami az egyikben az 5. helyen áll, annak párja a másikban is az 5. helyen van.
> - Az ékezetmentes szöveget karakterenként építed fel: ha a karakter ékezetes, a párját fűzöd hozzá, különben önmagát.
> - A feltételes operátor (2.2) itt rövidíti a kódot: `plain += index >= 0 ? Plain[index] : c;`.
>
> Bővebben: [String.IndexOf](https://learn.microsoft.com/dotnet/api/system.string.indexof)

**Működés:**

1. Kérd be a két nevet, fűzd össze egy szóközzel, vágd le a széleiről a szóközöket, és alakítsd kisbetűsre.
2. Karakterenként építsd fel az ékezet nélküli változatot.
3. Darabold szóközöknél (üres darabok nélkül). Ha nem pontosan két darab jött, vagy a vezetéknév 3-nál, a keresztnév 2-nél rövidebb, írj piros hibaüzenetet.
4. Írd ki ciánnal a címsort, alá a három javaslatot tartományokkal (`[..2]`, `[^2..]`, `[..3]`); a véletlen szám 100 és 999 között legyen (`Random.Shared.Next(100, 1000)`).

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| `Szőke`, `Ádám` | `szad`, `szam`, `szo` és egy háromjegyű szám |
| `Kiss`, `Ádám` | `kiad`, `kiam`, `kis` és egy háromjegyű szám |
| `Ő`, `Anna` | hibaüzenet: a vezetéknév túl rövid (a `last[..3]` leállna) |
| `Nagy Kovács`, `Éva` | hibaüzenet: három névtag lett |
| Az ékezetmentesítés nélkül, `Szőke`, `Ádám` | `szád`, `szám`, `sző…`: az ékezetes betű a felhasználónévbe kerül |

**Továbbfejlesztési lehetőségek:**

- Kezeld az összetett vezetéknevet is: a vezetéknév az utolsó előtti névtagig tart, kötőjel nélkül összefűzve.
- Egy listában tartsd nyilván a kiosztott neveket; ha a javaslat foglalt, írj a végére számot (`szad2`).

---

## 4.4 Anagramma

**Cél:** két szó anagramma, ha ugyanazokból a betűkből állnak, csak más sorrendben (kalap – lapka). A program bekér két szót vagy kifejezést, és eldönti, anagrammák-e. A szóközök és a kis- és nagybetűk nem számítanak.

**Minta kimenet:**

<!-- színek: 4:1-9 zöld -->
```text
Első szó: «Kalap»
Második szó: «lapka»
Betűi rendezve: aaklp és aaklp
Anagramma
```

> **Új elem: szövegből karaktertömb és vissza**
>
> ```csharp
> char[] letters = "kalap".ToCharArray();   // ['k', 'a', 'l', 'a', 'p']
> Array.Sort(letters);                       // ['a', 'a', 'k', 'l', 'p']
> string sorted = new string(letters);       // "aaklp"
> ```
>
> - A `string` nem módosítható, de a karaktertömb igen: rendezhető, az elemei átírhatók. A `ToCharArray()` a szöveg karaktereit új tömbbe másolja, a `new string(tömb)` a tömbből újra szöveget készít.
> - Két szó akkor anagramma, ha rendezett betűsoruk egyforma. A rendezés így egy nehéz összehasonlítást egyszerű `==` vizsgálattá alakít.
> - A karakterek rendezése a **karakterkód** szerint történik, nem ábécérendben: az ékezetes betűk a `z` után kerülnek (`almpá`). Az anagrammánál ez nem baj, mert mindkét szót ugyanígy rendezed.
>
> Bővebben: [String.ToCharArray](https://learn.microsoft.com/dotnet/api/system.string.tochararray)

**Működés:**

1. Kérd be a két szót.
2. Mindkettőből hagyd el a szóközöket (`Replace(" ", "")`), alakítsd kisbetűsre, és készíts karaktertömböt.
3. Rendezd mindkét tömböt, és csinálj belőlük szöveget.
4. Írd ki a két rendezett szöveget, majd hasonlítsd össze őket: az `Anagramma` zöld, a `Nem anagramma` piros legyen.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| `Kalap`, `lapka` | `aaklp és aaklp`, anagramma |
| `kalap`, `lap ka` | anagramma: a szóköz nem számít |
| `rét`, `TÉR` | `rté és rté`, anagramma |
| `alma`, `lámpa` | `aalm és almpá`, nem anagramma |
| A `ToLower` nélkül: `Kalap`, `lapka` | nem anagramma: a `K` és a `k` két különböző karakter |

**Továbbfejlesztési lehetőségek:**

- A program ne csak két szót kérjen be, hanem egy szólistából (gyűjteménykifejezés) írja ki a beírt szó összes anagrammáját.
- Hagyd el az írásjeleket is (`char.IsLetter`).

---

## 4.5 Jelszó

**Cél:** a program bekéri, hány jelszót kérsz (1–10), és mindegyikhez 8 karakteres véletlen jelszót készít a `abcdefgh1234567890_!` karakterekből. Egy jelszó csak akkor jó, ha van benne betű, számjegy és írásjel is; ha nem, a program újat sorsol, és kiírja, hányadik próbálkozásra sikerült.

**Minta kimenet** (a jelszavak véletlenek):

<!-- színek: 2:1-27 piros; 3:1-27 piros -->
```text
Hány jelszót kérsz (1–10)? «0»
1 és 10 közötti számot írj: «három»
1 és 10 közötti számot írj: «4»
 1. !793h1ab  (2. próbálkozásra)
 2. _c0d91d2  (2. próbálkozásra)
 3. bfda1fe_  (4. próbálkozásra)
 4. 5!ad0c2_  (2. próbálkozásra)
```

> **Új elem: `StringBuilder`**
>
> ```csharp
> using System.Text;
>
> StringBuilder builder = new();
> builder.Append('a');
> builder.Append("bc");
> string result = builder.ToString();   // "abc"
> ```
>
> - A `reversed += c` minden lépésben **új** szöveget hoz létre, és a régit eldobja, mert a `string` nem módosítható. Néhány karakternél ez nem számít, de 100 000 karakter összefűzése így már érezhető ideig, nagyjából egy másodpercig tart.
> - A `StringBuilder` módosítható szövegépítő: az `Append` a végére fűz, a `ToString()` a kész szöveget adja. Ugyanaz a 100 000 karakter így egy ezredmásodpercnél rövidebb idő alatt elkészül.
> - Ökölszabály: ha egy ciklusban sokszor fűzöl hozzá egy szöveghez, `StringBuilder` kell. Néhány összefűzéshez elég a `+` és a string interpoláció.
> - A `StringBuilder` a `System.Text` névtérben van, ezért kell a program elejére a `using System.Text;` (a `#nullable disable` után).
>
> A `char` osztály vizsgálatai: `char.IsLetter(c)` (betű-e, az ékezetes is), `char.IsDigit(c)` (számjegy-e), `char.IsUpper(c)`, `char.IsLower(c)`, `char.IsWhiteSpace(c)`.
>
> Bővebben: [A StringBuilder használata](https://learn.microsoft.com/dotnet/standard/base-types/stringbuilder), [Char.IsLetter](https://learn.microsoft.com/dotnet/api/system.char.isletter)

**Működés:**

1. Konstansok: a felhasználható karakterek és a jelszó hossza.
2. Kérd be a darabszámot ellenőrzéssel (1.6, 2.4: `while` ciklus `TryParse`-szal és határokkal); az újrakérdezés szövege piros.
3. Minden jelszónál `do`–`while` ciklus: építs `StringBuilder`-rel 8 véletlen karaktert, növeld a próbálkozások számát, majd egy `foreach` ciklussal állapítsd meg, van-e benne betű, számjegy és egyéb karakter. A ciklus addig ismétlődik, amíg mindhárom nincs meg.
4. Írd ki a jelszót és a próbálkozások számát.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| `0`, `három`, `11`, majd `4` | háromszor kér újra, utána 4 jelszó |
| Többször futtatod | gyakori a 2–4. próbálkozás: a 20 karakterből csak 2 írásjel, így sok jelszóból hiányzik |
| A jelszó hossza 3 | a próbálkozások száma nagyon megnő |
| Az írásjel feltételét elhagyod | szinte minden jelszó elsőre jó |

**Továbbfejlesztési lehetőségek:**

- A felhasználható karakterek közé vedd fel a nagybetűket is, és követeld meg, hogy legyen benne nagybetű.
- Írj jelszóerősség-mérőt: a program bekér egy jelszót, és pontozza (hossz, betű, számjegy, írásjel, nagybetű).

---

## 4.6 Mondatok

**Cél:** a programban egy rövid szöveg van. A program mondatokra bontja, kiírja a mondatok számát, a leghosszabb mondatot (a legtöbb szóból állót), a mondatonkénti átlagos szószámot, és azt, hogy előfordul-e benne a „hullám” szó.

**Minta kimenet:**

```text
Mondatok száma: 5
A leghosszabb mondat (17 szó): A matrózok a hullámokat figyelték, a kapitány a térképet nézte, a szakács pedig  már a vacsorán gondolkodott
Átlagosan 7,4 szó egy mondatban
Szerepel-e a „hullám” szó: igen
```

A szöveg (a programban egy konstans; a „pedig” után szándékosan két szóköz áll):

```text
A hajó lassan kifutott a kikötőből. Vajon látjuk még valaha a partot? A matrózok a hullámokat
figyelték, a kapitány a térképet nézte, a szakács pedig  már a vacsorán gondolkodott. Milyen szép a
tenger! Estére a szél elcsendesedett.
```

> **Új elem: darabolás több elválasztóval**
>
> ```csharp
> string[] sentences = text.Split(['.', '?', '!'],
>     StringSplitOptions.RemoveEmptyEntries | StringSplitOptions.TrimEntries);
> ```
>
> - A `Split` egyszerre több elválasztó karaktert is kaphat, tömbben (gyűjteménykifejezéssel).
> - A `StringSplitOptions` két beállítása a `|` jellel kapcsolható össze: a `RemoveEmptyEntries` elhagyja az üres darabokat (a szöveg végi `.` után ilyen keletkezne), a `TrimEntries` minden darab két végéről levágja a szóközöket.
> - A 09. fejezetben a fájl minden sorát így daraboljuk, csak ott egyetlen elválasztóval (`','` vagy `';'`).
> - A `Contains` szövegrészt keres: a `"hullámokat"` szóban is megtalálja a `"hullám"` részt.
>
> Bővebben: [Szöveg darabolása a Split metódussal](https://learn.microsoft.com/dotnet/csharp/how-to/parse-strings-using-split)

> **Új elem: a legnagyobb megjegyzése**
>
> ```csharp
> int mostWords = 0;
> string longest = "";
> …
>     if (wordCount > mostWords)      // jobb, mint az eddigi legjobb?
>     {
>         mostWords = wordCount;      // akkor mostantól ez a legjobb
>         longest = sentence;
>     }
> ```
>
> A ciklus előtt két változót hozol létre: az eddigi legnagyobb értéket és azt, amihez tartozik. A ciklusban minden elemet összevetsz az eddigi legnagyobbal; ha nagyobb, mindkét változót lecseréled. A ciklus végén a két változóban a legnagyobb érték és a gazdája áll.

**Működés:**

1. Konstansba tedd a szöveget (hosszú szöveg több sorban: `"…" + "…"`).
2. Darabold mondatokra, és írd ki a darabszámot.
3. Egy `foreach` ciklusban minden mondatot darabolj szavakra (üres darabok nélkül), összegezd a szavak számát, és jegyezd meg a legtöbb szóból álló mondatot a fenti minta szerint.
4. Írd ki a leghosszabb mondatot és az átlagos szószámot (vigyázz az egész osztásra).
5. Vizsgáld meg, hogy a kisbetűs szöveg tartalmazza-e a „hullám” részt.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A fenti szöveg | 5 mondat, a leghosszabb 17 szó, átlag 7,4 |
| A `RemoveEmptyEntries` nélkül | `Mondatok száma: 6`: a szöveg végi pont után egy üres darab is keletkezik |
| A szavakra bontásnál `RemoveEmptyEntries` nélkül | a leghosszabb mondat 18 „szó” lesz: a dupla szóköz között üres darab van |
| A `TrimEntries` nélkül | a mondatok szóközzel kezdődnek |
| `"hullám"` helyett `"Hullám"` | `nem`: a `Contains` megkülönbözteti a kis- és nagybetűt |

**Továbbfejlesztési lehetőségek:**

- Írd ki minden mondat típusát is (4.1). Mi a gond? (A `Split` elhagyja az írásjeleket. Ötlet: a mondatvégeket az `IndexOfAny` metódussal keresd meg.)
- Számold meg, hány szóban van „a” betű.

---

## 4.7 j vagy ly?

**Cél:** helyesírás-gyakorló. A programban tíz szó van, mindegyikben j vagy ly. A program véletlen sorrendben kiírja a szavakat úgy, hogy a j és az ly helyén `_` áll, és bekéri a választ (`j` vagy `ly`; más válasz esetén újra kérdez). Rossz válasznál kiírja a helyes szót, a végén a jó válaszok számát és arányát.

**Minta kimenet** (a sorrend véletlen):

<!-- színek: 6:5-18 piros; 13:5-17 piros; 14:1-21 sárga -->
```text
 1. moso_og  (j vagy ly?) «ly»
 2. ba_usz  (j vagy ly?) «j»
 3. gó_a  (j vagy ly?) «ly»
 4. fe_sze  (j vagy ly?) «j»
 5. kirá_  (j vagy ly?) «j»
    Nem jó: király
 6. to_ás  (j vagy ly?) «j»
 7. fo_osó  (j vagy ly?) «ly»
 8. ha_ó  (j vagy ly?) «i»
 8. ha_ó  (j vagy ly?) «j»
 9. _uk  (j vagy ly?) «ly»
10. pá_a  (j vagy ly?) «j»
    Nem jó: pálya
Jó válasz: 8/10 (80%)
```

> **Új elem: keverés**
>
> `Random.Shared.Shuffle(words);` helyben, véletlen sorrendbe keveri a tömb elemeit. (A keverést a 05. fejezetben saját metódussal is megírjuk.)
>
> Bővebben: [Random.Shuffle](https://learn.microsoft.com/dotnet/api/system.random.shuffle)

Ez a fejezet záró feladata: az eddigiekből áll össze.

**Működés:**

1. A szavak tömbje: `mosolyog`, `bajusz`, `gólya`, `fejsze`, `király`, `tojás`, `folyosó`, `hajó`, `lyuk`, `pálya`. Keverd össze.
2. Minden szónál állapítsd meg a helyes választ (`Contains("ly")`), és készítsd el a feladványt két `Replace` hívással: az `ly` és a `j` helyére is `_` kerül.
3. `do`–`while` ciklussal kérd be a választ (`Trim`, `ToLower`), amíg `j` vagy `ly` nem jön.
4. Számold a jó válaszokat; rossz válasznál írd ki pirossal a szót.
5. A végén írd ki sárgával az eredményt és a százalékot egészre kerekítve.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A minta kimenet válaszai (a keverést megjegyzésbe téve) | `Jó válasz: 8/10 (80%)` |
| `LY`, ` ly ` | elfogadja: a `Trim` és a `ToLower` miatt |
| Csak a `j`-t cseréled | `mosolyog`: az ly-os szavakban ott a megoldás |
| A százaléknál `correct / words.Length * 100` | `(0%)`: a `8 / 10` egész osztás, az eredménye 0 |

**Továbbfejlesztési lehetőségek:**

- A szavak száma legyen 20, és a program minden körben csak 10-et kérdezzen közülük.
- Akasztófa (szorgalmi): lásd a 6. gyakorló feladatot.

---

## 4.8 Rendszámok a szövegben (haladóknak)

**Cél:** a programban egy parkoló naplójának részlete áll. A program kigyűjti belőle a rendszámokat és az időpontokat, majd a beírt rendszámokról eldönti, hogy formailag jók-e. A rendszám három vagy négy nagybetű, kötőjel és három számjegy (`ABC-123`, `AAAA-999`). Kiegészítő feladat: a későbbi fejezetek nem építenek rá.

**Minta kimenet:**

<!-- színek: 4:3-19 zöld; 6:3-14 piros; 8:3-20 zöld -->
```text
Rendszámok: ABC-123, RBX-456, AAAA-999
Időpontok: 7:45, 8:05, 14:30
Rendszám (Enter: vége): «abc-123»
  érvényes: ABC-123
Rendszám (Enter: vége): «ABC123»
  nem érvényes
Rendszám (Enter: vége): «AAAA-999»
  érvényes: AAAA-999
Rendszám (Enter: vége): «»
```

A szöveg (a programban egy konstans):

```text
Reggel 7:45-kor az ABC-123 állt a kapu előtt, 8:05-kor a RBX-456 és az AAAA-999 érkezett. Délután
14:30-kor egy külföldi autó jött (W-12345X), a kamera pedig tévesen XABCD-1234-et olvasott.
```

> **Új elem: reguláris kifejezés**
>
> A **reguláris kifejezés** (regular expression, röviden regex) egy **minta**: azt írja le, hogyan néz ki, amit keresel. A `Contains` egy adott szöveget keres; a minta mindent megtalál, ami az adott formára illik.
>
> ```csharp
> using System.Text.RegularExpressions;
>
> const string PlatePattern = @"\b[A-Z]{3,4}-\d{3}\b";
>
> bool found = Regex.IsMatch(text, PlatePattern);            // van benne ilyen?
> foreach (Match match in Regex.Matches(text, PlatePattern)) // az összes találat
> {
>     Console.WriteLine(match.Value);
> }
> ```
>
> - A `Regex.IsMatch` megmondja, van-e a szövegben a mintára illő rész. A `Regex.Matches` minden találatot megad; egy találat szövege a `match.Value`.
> - A `@"…"` **szó szerinti szöveg** (verbatim string): a `\` jel benne közönséges karakter. A mintákat mindig így írjuk, különben minden `\` jelet duplázni kellene.
>
> Bővebben: [Reguláris kifejezések a .NET-ben](https://learn.microsoft.com/dotnet/standard/base-types/regular-expressions)

> **Új elem: a minta elemei**
>
> | A mintában | Mire illik? |
> |---|---|
> | `\d` | egy számjegy |
> | `[A-Z]` | egy nagybetű A-tól Z-ig (az ékezetesekre nem) |
> | `{3}` | az előtte álló elem pontosan háromszor |
> | `{3,4}` | háromszor vagy négyszer |
> | `+` | az előtte álló elem egyszer vagy többször |
> | `\b` | szóhatár: itt kezdődik vagy végződik egy szó |
> | `^` és `$` | a szöveg eleje és vége |
> | `.` | bármilyen karakter (maga a pont: `\.`) |
> | bármi más | önmaga: a `-` kötőjelre, a `:` kettőspontra illik |
>
> - A `Regex.IsMatch` akkor is igaz, ha a szövegnek csak egy **része** illik a mintára. Ha egy bemenetet ellenőrzöl, az egész szövegnek illenie kell: a minta `^` jellel kezdődjön, és `$` jellel végződjön.
> - A `Regex.Replace(szöveg, minta, új)` minden találatot kicserél.
> - Mikor jó a minta? Ha a keresett szövegnek **formája** van: rendszám, időpont, irányítószám, telefonszám. Ha egy `Contains`, `StartsWith` vagy `Split` is megoldja, az olvashatóbb.
>
> Bővebben: [A mintanyelv rövid áttekintése](https://learn.microsoft.com/dotnet/standard/base-types/regular-expression-language-quick-reference)

**Működés:**

1. A `#nullable disable` után: `using System.Text.RegularExpressions;`. A szöveg és a két minta legyen konstans.
2. Gyűjtsd listába a rendszámokat (`Regex.Matches`), és írd ki őket egy sorban (`string.Join`).
3. Ugyanígy az időpontokat: egy vagy két számjegy, kettőspont, két számjegy, szóhatárok között.
4. Ciklusban kérj be rendszámokat üres sorig. A beírt szövegről vágd le a szóközöket, alakítsd nagybetűsre, és a `Regex.IsMatch` döntse el, hogy az **egész** szöveg rendszám-e. A jó válasz zöld, a rossz piros.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A fenti szöveg | 3 rendszám és 3 időpont; a `W-12345X` és az `XABCD-1234` nem rendszám |
| A rendszám mintájából elhagyod a két `\b` jelet | negyedik „rendszám” is lesz: `ABCD-123`, az `XABCD-1234` közepe |
| `abc-123`, ` AAAA-999 ` | érvényes: a `Trim` és a `ToUpper` miatt |
| `ABC123`, `AB-123`, `ABC-1234` | nem érvényes |
| `ÁBC-123` | nem érvényes: az `[A-Z]` az ékezetes betűkre nem illik |
| Az ellenőrző mintából elhagyod a `^` és a `$` jelet; bemenet: `xABC-123x` | érvényesnek mondja: elég, ha a szöveg egy része illik a mintára |
| A minta elől elhagyod a `@` jelet | fordítási hiba: `CS1009: Unrecognized escape sequence` |

**Továbbfejlesztési lehetőségek:**

- Takard ki a rendszámokat a szövegben: `Regex.Replace(Text, PlatePattern, "***-***")`.
- Írj mintát dátumra (`2026-12-23`) és telefonszámra (`06 30 123 4567`), és próbáld ki jó és rossz bemenettel.
- Oldd meg mintával a 9. gyakorló feladatot (e-mail-cím) is. Melyik megoldás rövidebb, és melyik mondja meg, mi a hiba?

> **Háttér: honnan jön a reguláris kifejezés?**
>
> A furcsa név a matematikából származik. Stephen Kleene amerikai matematikus az 1950-es években azt vizsgálta, milyen szövegmintákat képes felismerni egy egyszerű gép, és az így leírható mintákat nevezte „regulárisnak”. Tőle való a csillag jelölés is: a `*` azt jelenti, „akárhányszor”.
>
> A gyakorlatba Ken Thompson vitte át az ötletet: 1968-ban szövegszerkesztőbe építette a mintakeresést. Ebből született később a Unix `grep` parancsa, amely ma is fájlokban keres minta szerint. Azóta szinte minden programozási nyelv és szövegszerkesztő ismeri a reguláris kifejezést; a Visual Studio keresője is.

---

## Összefoglalás

- A `string` karakterek (`char`) sora: `Length`, `s[0]`, `s[^1]`, `foreach (char c in s)`. Nem módosítható: minden metódus új szöveget ad.
- Gyakori metódusok: `ToUpper`, `ToLower`, `Trim`, `Contains`, `StartsWith`, `EndsWith`, `IndexOf` (ha nincs: −1), `Replace`.
- Részszöveg: tartomány `s[1..3]` (a vég már nincs benne), `s[..2]`, `s[^2..]`; vagy `s.Substring(kezdet, hossz)`.
- Darabolás: `Split(elválasztó)`; több elválasztóval tömbben; `RemoveEmptyEntries`, `TrimEntries`. Összefűzés: `string.Join`.
- Karaktertömb: `ToCharArray()`, rendezés `Array.Sort`, vissza `new string(tömb)`. A karakterek rendezése kód szerint történik.
- `char` vizsgálatok: `char.IsLetter`, `char.IsDigit`, `char.IsUpper`, `char.IsWhiteSpace`.
- Sok hozzáfűzés ciklusban: `StringBuilder` (`Append`, `ToString`).
- Haladóknak: minta szerinti keresés reguláris kifejezéssel (`Regex.IsMatch`, `Regex.Matches`); a mintát szó szerinti szövegbe írjuk: `@"\d{3}"`.

A fejezet mintái egy programban:

```csharp
#nullable disable
using System.Text;

string line = "  Kovács Anna;11.B;  4,5 ";
string trimmed = line.Trim();                     // szóközök le a két végéről
string[] fields = trimmed.Split(';');             // darabolás elválasztó mentén
Console.WriteLine($"{fields.Length} mező, a név: {fields[0]}");

string name = fields[0];
Console.WriteLine($"{name.Length} karakter, első: {name[0]}, utolsó: {name[^1]}");
Console.WriteLine($"Vezetéknév: {name[..name.IndexOf(' ')]}");  // tartomány: [..vége)
Console.WriteLine($"Nagybetűvel: {name.ToUpper()}");           // új szöveg, name változatlan
Console.WriteLine($"Van benne „nn”: {name.Contains("nn")}");

StringBuilder builder = new();                    // sok hozzáfűzéshez
foreach (char c in name)
{
    if (char.IsUpper(c))
    {
        builder.Append(c).Append('.');
    }
}
Console.WriteLine($"Monogram: {builder}");
```

A program kimenete: `3 mező, a név: Kovács Anna`, `11 karakter, első: K, utolsó: a`, `Vezetéknév: Kovács`, `Nagybetűvel: KOVÁCS ANNA`, `Van benne „nn”: True`, `Monogram: K.A.`.

## Mit ír ki?

Előbb gondold végig papíron, utána futtasd le.

**1.**

```csharp
string s = "Programozás";
Console.WriteLine($"A: {s.Length}");
Console.WriteLine($"B: {s[0]}{s[^1]}");
Console.WriteLine($"C: {s[3..7]}");
Console.WriteLine($"D: {s.IndexOf('o')} {s.LastIndexOf('o')}");
Console.WriteLine($"E: {s.ToUpper().Contains("GRAM")}");
Console.WriteLine($"F: {s.Replace("r", "")}");
```

**2.**

```csharp
string list = " alma; körte ;;szilva ";
string[] a = list.Split(';');
string[] b = list.Split(';', StringSplitOptions.RemoveEmptyEntries | StringSplitOptions.TrimEntries);
Console.WriteLine($"A: {a.Length} {b.Length}");
Console.WriteLine($"B: [{a[1]}]");
Console.WriteLine($"C: {string.Join("|", b)}");
Console.WriteLine($"D: [{list.Trim()}]");
```

**3.**

```csharp
Console.WriteLine($"A: {'a' + 1}");
Console.WriteLine($"B: {(char)('a' + 1)}");
Console.WriteLine($"C: {"3" + 4}");
Console.WriteLine($"D: {'3' + 4}");
Console.WriteLine($"E: {char.IsDigit('7')} {char.IsLetter('é')}");
Console.WriteLine($"F: {"alma".CompareTo("körte")}");
```

A 3. blokk magyarázata a futtatás után: a `char` belül egy szám (a karakter kódja), ezért a `+` számként adja össze. A `"3" + 4` viszont szöveg és szám, az eredmény összefűzés. A `CompareTo` negatív számot ad, ha az első szöveg ábécérendben előbb áll, pozitívat, ha később, és 0-t, ha egyformák.

## Kapott program: monogram

A `ch04-monogram.cs` fájl a jegyzet `given-programs` mappájában van. Készíts új projektet, a program szövegét másold a `Program.cs` fájlba, és futtasd le, mielőtt bármit átírsz.

```csharp
// Kapott program a 4. fejezethez: monogram.
#nullable disable
Console.Write("Teljes név: ");
string name = Console.ReadLine();
int space = name.IndexOf(' ');
string monogram = name[0] + "." + name[space] + ".";
Console.WriteLine($"Monogram: {monogram}");
Console.WriteLine($"Vezetéknév: {name.Substring(0, space)}, keresztnév: {name.Substring(space)}");
```

**Előbb értsd meg:**

1. Futtasd a `Kovács Anna` névvel. Miért `K. .` a monogram? Melyik karaktert írja ki a `name[space]`?
2. A kiírásban a „keresztnév:” után két szóköz látszik. Honnan jön a második?
3. Futtasd a `Kovács` névvel (szóköz nélkül). Mit ad az `IndexOf`, és miért áll le a program (`IndexOutOfRangeException`)?

**Módosítsd:**

1. Darabold a nevet szóközöknél, az üres darabok nélkül. Ha kettőnél kevesebb névtag jött, írj piros hibaüzenetet.
2. A monogram minden névtag első betűjéből álljon (`Kovács Anna Mária`: `K.A.M.`).
3. Minden névtagot alakíts át nagy kezdőbetűsre, a többi betűt kisbetűsre (`char.ToUpper(part[0]) + part[1..].ToLower()`).
4. A keresztnév az első névtag utáni összes névtag legyen, szóközzel összefűzve (`string.Join(" ", parts[1..])`: a tartomány tömbön is működik).

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Az eredeti program, `Kovács Anna` | `Monogram: K. .`, `keresztnév:  Anna` (két szóköz) |
| Az eredeti program, `Kovács` | `IndexOutOfRangeException` |
| A módosított program, `  kovács   anna  mária ` | `Monogram: K.A.M.`, `Vezetéknév: Kovács, keresztnév: Anna Mária` |
| A módosított program, `Kovács` | `Legalább két névtag kell.` (pirossal) |

## Gyakorló feladatok

1. **Ritkítva, függőlegesen, átlósan.** Kérj be egy szót, és írd ki ritkítva, a betűk közé szóközt téve (`alma` → `a l m a`; a végén ne legyen szóköz), utána betűnként egymás alá, végül átlósan: minden betű eggyel több szóközzel beljebb, mint az előző (`new string(' ', i)`).
2. **Keret.** Kérj be egy szöveget, és írd ki csillagokból álló keretben: a keret felső és alsó sora a szöveg hosszánál 4-gyel hosszabb, a szöveg előtt és után `* ` és ` *` áll.
3. **Szavanként.** Kérj be egy mondatot, és írd ki szavanként külön sorba, mindegyik mellé a hosszát. Végül írd ki a leghosszabb szót.
4. **Különböző karakterek.** Kérj be egy szöveget, és írd ki, hány különböző karakter van benne, és melyek ezek (gyűjtsd egy listába azokat, amelyek még nincsenek benne).
5. **Nagy kezdőbetűk.** Kérj be egy mondatot, és írd ki úgy, hogy minden szava nagybetűvel kezdődjön, a többi betűje kisbetű legyen.
6. **Akasztófa (szorgalmi).** A program egy szólistából véletlenszerűen választ egy szót, és vonalakkal (`_ _ _ _`) kiírja. A játékos betűket tippel; a jó tipp betűi megjelennek a helyükön, a rossz tippeket a program számolja, és ki is írja. Hat rossz tipp után vége a játéknak. A már tippelt betűt ne számolja újra.
7. **Palindrom.** Döntsd el egy beírt mondatról, hogy visszafelé olvasva ugyanaz-e, ha a szóközöket és a kis- és nagybetűket nem nézzük (`Indul a görög aludni` → palindrom).
8. **Caesar-kód.** Kérj be egy szöveget kisbetűkkel, ékezet nélkül, és told el minden betűjét az angol ábécében hárommal (`a` → `d`, `x` → `a`). Ami nem betű, maradjon változatlan. Utána írd ki a visszafejtett szöveget is. (Ötlet: `(char)('a' + (c - 'a' + 3) % 26)`.)
9. **E-mail-cím.** Kérj be egy e-mail-címet, és döntsd el, formailag jó-e: pontosan egy `@` van benne, előtte nem üres, utána van pont, de nem közvetlenül a `@` után és nem a végén, és nincs benne szóköz. Ha rossz, írd ki pirossal az első hibát.
10. **Keresd meg!** A jegyzet nem tanít meg minden metódust: ami hiányzik, azt a dokumentációban találod meg. Nyisd meg a [String osztály](https://learn.microsoft.com/dotnet/api/system.string) leírását, és keresd meg a metódusok között azt, amelyik egy szöveget **balról** egészít ki adott hosszúságúra egy megadott karakterrel, és a párját, amelyik jobbról. Írd ki velük a sorszámokat 1-től 12-ig három számjegyen (`001`, `002`, …, `012`), utána egy háromtételes árlistát, amelyben a tétel neve után pontok töltik ki a helyet az árig (`kenyér........ 899 Ft`). Megjegyzésben írd a program elejére, mi a két metódus neve, és milyen paramétereket várnak.

> **Vizsgaszemmel.**
>
> - **Darabolás:** a vizsgafeladatok forrásfájljának minden sorát jellemzően `Split` bontja mezőkre (09. fejezet). Nézd meg az elválasztót a fájlban, mielőtt elkezded.
> - **Tartomány és `Substring`:** a kódokból, azonosítókból (rendszám, irányítószám, dátum szövegként) gyakran egy részt kell kivágni. Írd fel papírra az indexeket, és ne feledd: a tartomány vége már nincs benne.
> - **Kis- és nagybetű:** a `Contains`, a `StartsWith` és a `==` megkülönbözteti őket. Ha a feladat nem kéri, hasonlíts kisbetűsítve.
> - **Üres szöveg:** mielőtt `s[0]`-t vagy `s[^1]`-et írsz, gondold végig, lehet-e üres a szöveg.

<!-- pdf-page-break -->

# 05 – Metódusok

| | |
|---|---|
| **Témakör** | saját metódus a `Program.cs` végén (`static`); paraméter és argumentum; visszatérési érték (`return`), `void`; a metódus hatóköre; saját színes kiíró metódus; egysoros metódus (`=>`); ciklus, amely megáll a találatnál; `bool`, `string`, `List<int>` visszatérés; több visszatérési érték: tuple és `out`; érték és referencia átadása; konstans a metódusban; mikor kell megjegyzés; refaktorálás: metódus kiemelése; léptetés metódusba (F11) |
| **Előfeltétel** | 04. fejezet: szövegek; 03. fejezet: tömb, lista, érték- és referenciatípus (3.5); 02. fejezet: `switch` kifejezés, ciklusok, szökőév (2.2) |
| **Törzsfeladatok** | 5.1, 5.2, 5.3, 5.4, 5.5, 5.8 |
| **Becsült idő** | kb. 8 tanóra |
| **Forrás** | az 5.2–5.8 feladat és az 1–8. gyakorló feladat Molnár Judit Zita feladatai alapján készült |

Az eddigi programjaid felülről lefelé futottak, és ha valamit kétszer kellett csinálni (például ellenőrzötten bekérni egy számot, vagy színesen kiírni egy sort), a kódot lemásoltad. Ebben a fejezetben a kód egy darabjának nevet adsz: ez a **metódus** (method). Egyszer megírod, és ahányszor kell, meghívod. A metódus kap adatot (paraméter), és visszaadhat eredményt (visszatérési érték). Jó metódusnevekkel a program főrésze úgy olvasható, mint egy tartalomjegyzék.

**Olvasnivaló a fejezethez:** [Metódusok](https://learn.microsoft.com/dotnet/csharp/methods), [Helyi függvények](https://learn.microsoft.com/dotnet/csharp/programming-guide/classes-and-structs/local-functions) (Microsoft Learn).

---

## 5.1 Hullámvasút

**Cél:** a vidámpark hullámvasútjára az ülhet fel, aki legalább 10 éves és legalább 140 cm magas. A program bekéri, hányan állnak a sorban (1–6), majd mindenkinek az életkorát és a magasságát, ellenőrzötten. Mindenkiről megmondja, felülhet-e, a végén összesít.

**Minta kimenet:**

<!-- színek: 1:1-24 cián; 2:1-24 cián; 6:4-12 zöld; 9:4-24 piros; 11:1-33 piros; 13:1-35 piros; 14:4-12 zöld; 15:1-36 sárga -->
```text
Hullámvasút – beléptetés
========================
Hány fő áll a sorban (1–6)? «3»
1. fő életkora (3–99): «12»
1. fő magassága (cm, 80–220): «151»
   Felülhet.
2. fő életkora (3–99): «8»
2. fő magassága (cm, 80–220): «145»
   Sajnos nem ülhet fel.
3. fő életkora (3–99): «húsz»
3 és 99 közötti egész számot írj: «35»
3. fő magassága (cm, 80–220): «250»
80 és 220 közötti egész számot írj: «182»
   Felülhet.
Felülhet: 2 fő, nem ülhet fel: 1 fő.
```

A cím cián, a `Felülhet.` zöld, a `Sajnos nem ülhet fel.` és a hibás válasz utáni újrakérdezés piros, az összesítés sárga.

> **Új elem: saját metódus**
>
> ```csharp
> WriteLineColored("   Felülhet.", ConsoleColor.Green);                   // hívás
> int visitors = ReadInt("Hány fő áll a sorban (1–6)? ", 1, 6);         // hívás; az eredmény változóba kerül
>
> static void WriteLineColored(string text, ConsoleColor color)         // fej
> {                                                                     // törzs
>     Console.ForegroundColor = color;
>     Console.WriteLine(text);
>     Console.ResetColor();
> }
>
> static int ReadInt(string prompt, int min, int max)
> {
>     Console.Write(prompt);
>     int number;
>     while (!int.TryParse(Console.ReadLine(), out number) || number < min || number > max)
>     {
>         Console.ForegroundColor = ConsoleColor.Red;
>         Console.Write($"{min} és {max} közötti egész számot írj: ");
>         Console.ResetColor();
>     }
>     return number;                                                    // eredmény
> }
> ```
>
> - A metódus **feje** (header) sorrendben: `static`, a visszatérési érték típusa (`void`, `int`), a név (PascalCase, igével kezdődik: `ReadInt`, `WriteLineColored`), zárójelben a **paraméterek** típussal. A **törzs** kapcsos zárójelek között áll.
> - A metódust a nevével és zárójelben az **argumentumokkal** hívod: `ReadInt("Életkor: ", 3, 99)`. Az argumentumok sorrendben a paraméterekbe kerülnek: `prompt = "Életkor: "`, `min = 3`, `max = 99`. A paraméter típusa bármi lehet, a `ConsoleColor` is.
> - A `ReadInt` eredményt ad: a `return` befejezi a metódust, és az utána álló értéket adja vissza a hívás helyére. A `WriteLineColored` nem ad vissza semmit, csak kiír: a típusa `void`, és nem kell bele `return`.
> - A metódusokat a `Program.cs` **végére** írjuk, a főprogram után; a főprogram ettől még felülről indul. Előbb is hívhatod, mint ahol a metódus áll.
> - A `static` azt jelenti: a metódus nem látja a főprogram változóit, mindent paraméterként kap. Fordítva is igaz: a paraméterek és a metódusban létrehozott változók (`number`) csak a metódus törzsében élnek. Ez a metódus **hatóköre** (2.3). Így a metódus magában is érthető, és bármelyik programodba átmásolható. (A konstansokat látja: 5.7.)
> - Az 1–4. fejezetben minden színes sor három utasítás volt. Mostantól egy hívás: `WriteLineColored("szöveg", ConsoleColor.Red);`. A `ReadInt` a piros hibaüzenetét maga intézi, mert ott `Console.Write` kell: a válasz a kérdés mellé kerül.
>
> Bővebben: [Metódusok](https://learn.microsoft.com/dotnet/csharp/methods), [Felső szintű utasítások](https://learn.microsoft.com/dotnet/csharp/fundamentals/program-structure/top-level-statements)

> **Jó tudni: metódus kiemelése (refaktorálás).** Ha egy kódrészletből utólag csinálnál metódust, a Visual Studio megteszi helyetted: jelöld ki a sorokat, kattints a sor elején megjelenő csavarhúzó ikonra, vagy nyomd meg a **Ctrl + .** billentyűt (Quick Actions and Refactorings), és válaszd az **Extract local function** pontot. A Visual Studio a `Program.cs` végén álló metódusokat *local function* néven emlegeti, ezért ez a pont neve; osztály belsejében (a 08. fejezettől) ugyanitt *Extract method* is áll. Az új metódus `NewMethod` néven jön létre; a szükséges paramétereket és a visszatérési értéket a Visual Studio magától kitalálja. A nevet utána írd át beszédesre (átnevezés: az 1.2 feladat táblázata). A program működése nem változik, csak a szerkezete: ez a **refaktorálás** (refactoring).
>
> Bővebben: [Metódus kiemelése](https://learn.microsoft.com/visualstudio/ide/reference/extract-method)

**Működés:**

1. Konstansok: a legkisebb életkor (10), a legkisebb magasság (140) és a cím szövege.
2. Írd meg a `WriteLineColored` metódust, és írd ki vele ciánnal a címet, alá annyi `=` jelet, ahány karakteres a cím (`new string('=', Title.Length)`).
3. Írd meg a `ReadInt` metódust a fenti formában.
4. A főprogram: a létszám bekérése, majd `for` ciklusban az életkor és a magasság bekérése `ReadInt` hívásokkal, döntés (zöld vagy piros sor), számlálás.
5. A végén írd ki sárgával, hányan ülhetnek fel, és hányan nem.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A minta kimenet bemenetei | `Felülhet: 2 fő, nem ülhet fel: 1 fő.` |
| Létszám: `7`, `0`, majd `1`; 10 év, 139 cm | kétszer kér újra; `Sajnos nem ülhet fel.` |
| A `ReadInt` végéről törlöd a `return number;` sort | fordítási hiba: `CS0161: 'ReadInt(string, int, int)': not all code paths return a value` |
| `ReadInt("Életkor: ", 3)` (hiányzik egy argumentum) | fordítási hiba: `CS7036: There is no argument given that corresponds to the required parameter 'max'…` |
| A főprogram végére: `Console.WriteLine(number);` | fordítási hiba: `CS0103: The name 'number' does not exist in the current context`. A `number` a `ReadInt` változója, a metóduson kívül nem létezik |
| Megszámolod, hányszor szerepel a programban a bekérő ciklus | egyszer; a metódus nélkül háromszor kellene leírni |
| Megszámolod a `WriteLineColored` hívásait | öt hívás; a metódus nélkül ez tizenöt sor lenne |

**Továbbfejlesztési lehetőségek:**

- Írj `bool AskYesNo(string question)` metódust, amely `i` vagy `n` választ fogad el, és a program a végén kérdezze meg, jön-e még egy csoport.
- Emeld ki a döntést egy `bool CanRide(int age, int height)` metódusba (5.3).
- Írj `void PrintTitle(string title)` metódust, amely ciánnal kiírja a címet, alá az `=` jeleket. A főprogramban így egyetlen hívás marad: `PrintTitle("Hullámvasút – beléptetés");`.

> **Háttér: az első alprogramok**
>
> A metódus ötlete majdnem egyidős a számítógéppel. Az 1949-ben elkészült cambridge-i EDSAC gép programozói hamar észrevették, hogy ugyanazokat a részeket (például a számok kiírását) újra meg újra megírják. David Wheeler megoldása: a közös részt egyszer kell megírni, a program bárhonnan „odaugorhat”, a végén pedig visszatér oda, ahonnan jött. A kész részeket lyukszalagon gyűjtötték; a kész programrészek gyűjteményét ma is könyvtárnak (library) hívjuk.
>
> Maurice Wilkes, David Wheeler és Stanley Gill 1951-ben könyvet írt a módszerről: ezt tartják az első programozási tankönyvnek. Amit ők alprogramnak (subroutine) hívtak, azt a különböző nyelvek ma eljárásnak, függvénynek vagy metódusnak nevezik.

---

## 5.2 Osztályzat és hónap

**Cél:** két metódus. A `GradeName` a számjegyes osztályzathoz (1–5) a szöveges nevét adja, érvénytelen számra ezt jelzi. A `MonthNumber` a hónap nevéhez a sorszámát adja (kis- és nagybetűtől, a szélein álló szóközöktől függetlenül), ismeretlen névre 0-t. A főprogram több argumentummal is kipróbálja őket.

**Minta kimenet:**

<!-- színek: 11:1-27 piros -->
```text
0: érvénytelen osztályzat
1: elégtelen
2: elégséges
3: közepes
4: jó
5: jeles
6: érvénytelen osztályzat
„január”: a(z) 1. hónap
„Május”: a(z) 5. hónap
„ december ”: a(z) 12. hónap
„Smarch”: nincs ilyen hónap
```

Az ismeretlen hónap sora piros.

> **Új elem: egysoros metódus; ciklus, amely megáll a találatnál**
>
> ```csharp
> static string GradeName(int grade) => grade switch
> {
>     1 => "elégtelen",
>     // …
>     5 => "jeles",
>     _ => "érvénytelen osztályzat",
> };
>
> static int MonthNumber(string name)
> {
>     string[] months = ["január", "február", "március", "április", "május", "június",
>         "július", "augusztus", "szeptember", "október", "november", "december"];
>     string cleaned = name.Trim().ToLower();
>     int i = 0;
>     while (i < months.Length && months[i] != cleaned)
>     {
>         i++;
>     }
>     return i < months.Length ? i + 1 : 0;
> }
> ```
>
> - Ha a metódus törzse egyetlen kifejezés, a kapcsos zárójelek és a `return` helyett `=>` is írható (expression-bodied member). A `switch` kifejezés (2.1) erre tökéletes: a metódus a kiválasztott ág értékét adja vissza.
> - A `MonthNumber` ciklusa addig lép tovább, amíg **van még elem** (`i < months.Length`), **és** a mostani **nem az**, amit keresünk. Két okból állhat meg: megvan a találat (ekkor `i` a helye), vagy elfogytak az elemek (ekkor `i` a tömb hosszával egyenlő). A ciklus után az `i` megmondja, melyik történt.
> - A két feltétel sorrendje számít. A `&&` rövidzáras (2.2): ha az `i < months.Length` hamis, a `months[i]` vizsgálatára már nem kerül sor. Fordított sorrendben a program a tömb vége után is megnézne egy elemet.
> - Miért nem `for`? A `for` arra való, amikor előre tudod, hányszor fut a ciklus. Itt nem tudod: a keresés az első találatnál véget ér, a hátralevő elemeket meg sem nézi. Összetett feltételű `while` ciklust a 2.4-ben már írtál.
> - A visszaadott 0 itt azt jelenti: nincs ilyen hónap. Ez a „nincs eredmény” jelzése, mint a 4. fejezetben az `IndexOf` −1-e.
>
> Bővebben: [Kifejezéstörzsű tagok](https://learn.microsoft.com/dotnet/csharp/programming-guide/statements-expressions-operators/expression-bodied-members)

**Működés:**

1. A `GradeName` `switch` kifejezéssel, `=>` törzzsel.
2. A `MonthNumber` egy tömbben tárolja a hónapneveket. A kapott nevet tisztítsd meg (`Trim`, `ToLower`), majd keresd meg a tömbben a fenti ciklussal; ha megvan, add vissza az index + 1-et, ha nincs, 0-t.
3. A főprogram `for` ciklussal 0-tól 6-ig kiírja az osztályzatok nevét, és egy tömb neveivel kipróbálja a `MonthNumber`-t. Az ismeretlen hónap sora piros (`WriteLineColored`, 5.1).

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A minta kimenet | 0 és 6: `érvénytelen osztályzat`; `„ december ”`: 12. hónap |
| A `_` ág nélkül | figyelmeztetés: `CS8509`; futáskor a `GradeName(0)` hívásnál `SwitchExpressionException` (*Unmatched value was 0.*) |
| A `MonthNumber` utolsó sorában `i + 1` helyett `i` | minden hónap eggyel kisebb, a január `nincs ilyen hónap` lesz |
| Töréspont a `while` sorára, majd **F10** többször, a `„Május”` névnél | az `i` 0-ról 4-re nő, ott a ciklus megáll: megvan a találat, a hátralevő hét hónapot nem nézi meg |
| A ciklus feltételében felcseréled a két felét: `months[i] != cleaned && i < months.Length` | a `„Smarch”` névnél futási hiba: `IndexOutOfRangeException`. A létező hónapokra jól működik, ezért könnyű nem észrevenni |

**Továbbfejlesztési lehetőségek:**

- Írj fordított irányú `string MonthName(int number)` metódust.
- A `MonthNumber` fogadja el a rövidítést is (`jan`, `febr`, `márc`): elég, ha a hónap neve így kezdődik (`StartsWith`).

> **Háttér: DRY, vagyis ne ismételd önmagad**
>
> A programozók egyik legismertebb jelszava a **DRY**: *Don't Repeat Yourself*, „ne ismételd önmagad”. Andrew Hunt és David Thomas fogalmazta meg *The Pragmatic Programmer* című, 1999-ben megjelent könyvében. Az elv szerint minden tudnivalónak egyetlen helye legyen a programban.
>
> Miért baj az ismétlés? Ha ugyanaz a számítás három helyen áll, és változik a szabály, mindhárom helyen át kell írni; amelyik kimarad, abból hiba lesz. A konstans és a metódus ugyanarra való: a szabályt egyszer írod le, és névvel hivatkozol rá. Ezért lett a kezelési költség konstans az 1.3 feladatban (`FeeRate`), és ezért került a szám bekérése a `ReadInt` metódusba (5.1).

---

## 5.3 Háromszög

**Cél:** a program bekéri egy háromszög három oldalát (pozitív valós számok), és ha szerkeszthető belőlük háromszög, kiírja a kerületét és a területét két tizedesjegyre.

**Minta kimenet:**

<!-- színek: 5:1-14 sárga; 6:1-13 sárga -->
```text
A háromszög oldalai:
a = «3»
b = «4»
c = «5»
Kerület: 12,00
Terület: 6,00
```

A két eredmény sárga; a hibaüzenetek pirosak.

> **Új elem: `bool` metódus és metódus a metódusban**
>
> ```csharp
> static bool IsTriangle(double a, double b, double c)
> {
>     return a + b > c && a + c > b && b + c > a;
> }
>
> static double Area(double a, double b, double c)
> {
>     double s = Perimeter(a, b, c) / 2;              // másik metódust hív
>     return Math.Sqrt(s * (s - a) * (s - b) * (s - c));
> }
> ```
>
> - A `bool` metódus eldöntendő kérdésre válaszol, ezért a neve `Is`, `Has` vagy `Can` kezdetű, és elágazás feltételében olvasható: `if (IsTriangle(a, b, c))`.
> - A feltétel értéke maga is `bool`, ezért `return a + b > c && …;` elég. Fölösleges így írni: `if (feltétel) { return true; } else { return false; }`.
> - Egy metódus hívhat másik metódust: az `Area` a `Perimeter` eredményéből számol (Hérón-képlet: *s* a félkerület).
> - A paraméter neve lehet ugyanaz, mint a főprogram egy változójáé (`a`, `b`, `c`): a kettő külön hatókörben él, a metódusban a paraméter számít.
> - A `Math` osztály metódusai: `Math.Sqrt(x)` négyzetgyök, `Math.Pow(x, y)` hatvány, `Math.Abs(x)` abszolút érték, `Math.Min`, `Math.Max`, `Math.Round(x, 2)`.
>
> Bővebben: [Math osztály](https://learn.microsoft.com/dotnet/api/system.math)

**Működés:**

1. Írj `double ReadPositive(string prompt)` metódust (a `ReadInt` mintájára, `double.TryParse`-szal, piros hibaüzenettel), és kérd be vele az oldalakat.
2. Írd meg az `IsTriangle`, a `Perimeter` (egysoros) és az `Area` metódust.
3. A főprogram csak bekér, dönt és kiír: a számolás a metódusokban van. Az eredmény sárga, a „nem szerkeszthető” üzenet piros (`WriteLineColored`, 5.1).

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| `3`, `4`, `5` | kerület 12,00, terület 6,00 |
| `1`, `2`, `3` | pirossal: `Ebből a három szakaszból nem szerkeszthető háromszög.` (1 + 2 nem nagyobb 3-nál) |
| `0`, `-2`, `három`, majd `2,5`, `2,5`, `2,5` | háromszor kér újra; kerület 7,50, terület 2,71 |
| Töréspont az `Area` hívásánál, majd **F11** (*Step Into*, 2.7) | a végrehajtás belép az `Area`-ba, onnan a `Perimeter`-be; a *Locals* ablakban a paraméterek értéke látszik. Az **F10** a hívást egy lépésben hajtja végre. |

**Továbbfejlesztési lehetőségek:**

- Írj `string TriangleType(double a, double b, double c)` metódust: szabályos, egyenlő szárú vagy általános.
- Döntsd el, derékszögű-e a háromszög. (A valós számok miatt ne `==`-vel hasonlíts, hanem azt nézd, hogy a különbség abszolút értéke kisebb-e 0,0001-nél.)
- Írd meg a `WriteLineColored` párját: a `WriteColored` ugyanaz, csak `Console.Write`-tal, sortörés nélkül. A `ReadPositive` ezt hívja a három színállító sor helyett.

---

## 5.4 Kerület és terület

**Cél:** egy lakás három szobájának méretei (szélesség és hosszúság méterben) két tömbben vannak. Egyetlen metódus adja vissza a téglalap kerületét **és** területét; a program szobánként kiírja őket, a végén az összes alapterületet.

**Minta kimenet:**

```text
nappali      4 × 3,5 m: kerület 15,0 m, terület 14,00 m²
gyerekszoba  3,2 × 2,8 m: kerület 12,0 m, terület 8,96 m²
konyha       5,5 × 4 m: kerület 19,0 m, terület 22,00 m²
Összes alapterület: 44,96 m²
Ugyanez out paraméterekkel (nappali): 15,0 m, 14,00 m²
```

> **Új elem: több visszatérési érték (tuple és `out`)**
>
> ```csharp
> static (double Perimeter, double Area) Rectangle(double width, double length)
> {
>     return (2 * (width + length), width * length);
> }
>
> (double perimeter, double area) = Rectangle(4, 3.5);   // szétbontás két változóba
> ```
>
> - A `return` egyetlen értéket ad vissza. Ha kettő kell, zárójelben összefogod őket: ez a **tuple** (rendezett pár, n-es). A típusa zárójelben a tagok típusa és neve: `(double Perimeter, double Area)`.
> - A hívó két változóba bonthatja szét az eredményt. A változók nevét te adod, a **sorrend** számít, nem a név.
> - A régebbi megoldás az `out` paraméter: a metódus ezekbe írja az eredményt, a hívásnál is ki kell írni az `out` szót. Ilyet használ a `TryParse` (1.6): egy `bool` a visszatérési érték, a szám `out` paraméterben jön.
>
> ```csharp
> static void RectangleOut(double width, double length, out double perimeter, out double area)
> {
>     perimeter = 2 * (width + length);
>     area = width * length;
> }
>
> RectangleOut(4, 3.5, out double p, out double t);
> ```
>
> Saját metódusban a tuple-t használd; az `out` paramétert a beépített metódusok miatt kell ismerned.
>
> Bővebben: [Tuple típusok](https://learn.microsoft.com/dotnet/csharp/language-reference/builtin-types/value-tuples), [Metódusparaméterek (`out`)](https://learn.microsoft.com/dotnet/csharp/language-reference/keywords/method-parameters)

**Működés:**

1. A szobák neve, szélessége és hossza három tömbben (párhuzamos tömbök, 3.6).
2. Írd meg a `Rectangle` metódust tuple visszatérési értékkel.
3. `for` ciklusban hívd meg minden szobára, bontsd szét az eredményt, írd ki, és összegezd a területet.
4. Írd meg az `out` paraméteres változatot is, és hívd meg a nappalira.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A három szoba | 15,0 / 12,0 / 19,0 m; összesen 44,96 m² |
| `(double area, double perimeter) = …` | a kerület és a terület felcserélődik: a változók neve nem számít, csak a sorrend |
| A hívásban elhagyod az utolsó `out` szót (előre deklarált `t` változóval: `out p, t`) | fordítási hiba: `CS1620: Argument 4 must be passed with the 'out' keyword` |
| Az `out` metódusban az `area = …` sort törlöd | fordítási hiba: `CS0177`, az `out` paraméternek a metódus végéig értéket kell kapnia |

**Továbbfejlesztési lehetőségek:**

- A metódus adja vissza a szoba átlójának hosszát is (három tagú tuple).
- Kérd be a szobák méretét a felhasználótól (`ReadPositive`, 5.3).

---

## 5.5 Keverés

**Cél:** írj `Shuffle` metódust, amely egy karaktertömb elemeit véletlen sorrendbe keveri, és erre építve `Anagram` metódust, amely egy szó egy véletlen anagrammáját adja vissza. A program háromszor kiírja az INFORMATIKA szó egy anagrammáját.

**Minta kimenet** (véletlen):

```text
Összekeverve: MRNIAATIFKO
1. anagramma: ARFNTIIOKAM
2. anagramma: NORFIATKIAM
3. anagramma: AKOIRITAMFN
Az eredeti szó: INFORMATIKA
```

> **Új elem: tömb paraméter – a metódus a hívó tömbjét módosítja**
>
> ```csharp
> static void Shuffle(char[] items)
> {
>     for (int i = items.Length - 1; i > 0; i--)
>     {
>         int j = Random.Shared.Next(i + 1);           // 0 … i
>         (items[i], items[j]) = (items[j], items[i]); // csere
>     }
> }
> ```
>
> - A 3.5-ben láttad: a tömb referenciatípus. A metódus paramétere ugyanarra a tömbre mutat, mint a hívó változója, ezért a `Shuffle` a **hívó tömbjét** keveri össze, és nem kell visszaadnia semmit (`void`).
> - Az értéktípusú paraméter (`int`, `double`, `bool`) **másolat**: ha a metódus átírja, a hívó változója nem változik. A `string` paraméter sem változik a hívónál, mert a szöveg nem módosítható: a metódus csak új szöveget készíthet, és azt vissza kell adnia.
> - A keverés módja: hátulról haladva minden elemet kicserélünk egy véletlen, nála nem hátrébb álló elemmel (Fisher–Yates-keverés). Minden sorrend egyforma eséllyel jön ki. A `Random.Shared.Shuffle` (4.7) ugyanezt teszi.
> - Két változó cseréje egy sorban: `(x, y) = (y, x);` (tuple, 5.4). Segédváltozóval: `char temp = x; x = y; y = temp;`.
>
> Bővebben: [Metódusparaméterek](https://learn.microsoft.com/dotnet/csharp/language-reference/keywords/method-parameters)

**Működés:**

1. Írd meg a `Shuffle` metódust.
2. Az `Anagram(string text)` készítsen karaktertömböt a szövegből (`ToCharArray`, 4.4), keverje meg a `Shuffle`-lel, és adja vissza új szövegként.
3. A főprogram keverjen meg egyszer egy karaktertömböt közvetlenül is, majd hívja meg háromszor az `Anagram`-ot.
4. Végül írd ki az eredeti szót tartalmazó változót.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Többször futtatod | minden futáskor más sorrend; mindig 11 betű, két I és két A |
| `Anagram(word);` után kiírod a `word` változót | `INFORMATIKA`: a szöveg nem változott, az eredményt a hívás eldobta |
| A `Shuffle` hívás után kiírod a `letters` tömböt | összekeveredett: a metódus a hívó tömbjét módosította |
| A `Shuffle`-ben `Next(i + 1)` helyett `Next(i)` | az utolsó betű soha nem marad a helyén: nem minden sorrend jöhet ki, a keverés nem egyenletes |

**Továbbfejlesztési lehetőségek:**

- Írj `int[] Permutation(int n)` metódust, amely az 1, 2, …, *n* számok egy véletlen sorrendjét adja vissza (3. gyakorló feladat).
- Írj `void Reverse(int[] numbers)` metódust, amely helyben megfordítja a tömböt.

---

## 5.6 Osztók és prímek

**Cél:** a program bekér egy pozitív egész számot, kiírja az osztóit és azok számát, megmondja, prímszám-e, végül kiírja a prímszámokat 50-ig. Az osztókat egy metódus listában adja vissza, a prímvizsgálat egy `bool` metódus.

**Minta kimenet:**

```text
Pozitív egész szám (1–100000): «360»
Osztói (24 db): 1, 2, 3, 4, 5, 6, 8, 9, 10, 12, 15, 18, 20, 24, 30, 36, 40, 45, 60, 72, 90, 120, 180, 360
Nem prímszám.
Prímek 50-ig: 2 3 5 7 11 13 17 19 23 29 31 37 41 43 47
```

> **Új elem: lista visszatérési érték; keresés `bool` eredménnyel**
>
> ```csharp
> static List<int> Divisors(int n)
> {
>     List<int> result = [];
>     for (int d = 1; d <= n; d++)
>     {
>         if (n % d == 0)
>         {
>             result.Add(d);
>         }
>     }
>     return result;
> }
>
> static bool IsPrime(int n)
> {
>     int d = 2;
>     while (d * d <= n && n % d != 0)
>     {
>         d++;
>     }
>     return n >= 2 && d * d > n;
> }
> ```
>
> - A metódus listát is visszaadhat: a hívó megkapja a kész listát, és azt csinál vele, amit akar (kiírja, megszámolja, összegzi).
> - Az `IsPrime` osztót keres 2-től, ugyanolyan ciklussal, mint az 5.2 `MonthNumber` metódusa: megáll az első osztónál, vagy ha elfogytak a jelöltek. Ha már van egy osztó, fölösleges tovább keresni.
> - Elég a szám négyzetgyökéig keresni (`d * d <= n`), mert ha *n*-nek van osztója a gyöke fölött, akkor van alatta is.
> - A ciklus után a `d * d > n` azt jelenti: a jelöltek elfogytak, osztó nem volt, a szám prím. Az 1 nem prímszám, ezért áll előtte az `n >= 2`.

**Működés:**

1. Kérd be a számot a `ReadInt` metódussal (5.1; másold át).
2. Írd meg a `Divisors` metódust, és írd ki az eredményét `string.Join`-nal.
3. Írd meg az `IsPrime` metódust a fenti formában.
4. Gyűjtsd listába a prímeket 1-től 50-ig, és írd ki őket.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| `360` | 24 osztó, nem prímszám |
| `97` | `Osztói (2 db): 1, 97`, prímszám |
| `1` | `Osztói (1 db): 1`, nem prímszám |
| `49` | `Osztói (3 db): 1, 7, 49`, nem prímszám: a ciklus a 7-nél áll meg |
| Az `IsPrime` helyett `Divisors(n).Count == 2` | ugyanaz az eredmény, egyszerűbb kód, de nagy számnál lassabb (minden osztót végignéz) |
| Az `IsPrime` utolsó sorából elhagyod az `n >= 2 &&` részt | az 1 prímnek látszik (a `Prímek 50-ig` sor is 1-gyel kezdődik): a ciklus egyszer sem fut le, a jelöltek rögtön „elfogytak” |

**Továbbfejlesztési lehetőségek:**

- Írj `int DivisorCount(int n)` metódust, és keresd meg 1 és 1000 között azt a számot, amelynek a legtöbb osztója van.
- Írj `int Gcd(int a, int b)` metódust a legnagyobb közös osztóra (4. gyakorló feladat).

---

## 5.7 Hangrend

**Cél:** a magyar szavak magánhangzói alapján egy szó lehet mély (a, á, o, ó, u, ú), magas (e, é, i, í, ö, ő, ü, ű) vagy vegyes hangrendű. Írj metódust, amely egy szóról eldönti, melyik; ha nincs benne magánhangzó, azt jelezze. A főprogram egy szólistán próbálja ki.

**Minta kimenet:**

```text
autó     mély hangrendű
kenyér   magas hangrendű
papír    vegyes hangrendű
Ödön     magas hangrendű
TÜKÖR    magas hangrendű
pszt     nincs benne magánhangzó
kávé     vegyes hangrendű
```

> **Új elem: konstans a metódusban; eredmény több ágból**
>
> ```csharp
> const string LowVowels = "aáoóuú";
> const string HighVowels = "eéiíöőüű";
>
> static string VowelHarmony(string word)
> {
>     // … a ciklus: LowVowels.Contains(c) …
>     string result;
>     if (hasLow && hasHigh)
>     {
>         result = "vegyes hangrendű";
>     }
>     else if (hasLow)
>     {
>         result = "mély hangrendű";
>     }
>     // … a másik két ág …
>     return result;
> }
> ```
>
> - A `static` metódus a főprogram **változóit** nem látja, a **konstansait** viszont igen. Ami a program egészére rögzített (betűkészlet, határérték), azt konstansba teszed a program elején, és a metódusok használhatják.
> - Ha a `LowVowels` változó lenne (`string lowVowels = …`), a fordító nem engedné: `CS8421: A static local function cannot contain a reference to 'lowVowels'.` Ilyenkor paraméterként add át.
> - A `string.Contains` egy karaktert is kereshet: `"aáoóuú".Contains(c)`. Ezzel egyetlen feltételben vizsgálod, hogy a karakter mély magánhangzó-e.
> - Ha az eredmény több ágon dől el, az ágak egy változóba (`result`) írják, és a metódus utolsó sora adja vissza. A metódusnak így egy kijárata van: bárhol tartasz benne, tudod, hogy a végén ér véget, és ott adja vissza az eredményt.

> **Jó tudni: mikor írj megjegyzést?**
>
> ```csharp
> // A szó hangrendje a magánhangzói alapján: mély, magas vagy vegyes.
> // Ha a szóban nincs magánhangzó, azt jelzi.
> static string VowelHarmony(string word)
> ```
>
> - A jó név a legjobb megjegyzés. Az `IsTriangle(a, b, c)` mellé fölösleges odaírni, hogy „megnézi, háromszög-e”; az `i++; // i növelése` megjegyzés pedig csak zaj.
> - Megjegyzést oda írj, ahol a kódból nem látszik a **miért** vagy a **különleges eset**: `// elég a gyökéig keresni: a nagyobb osztónak van kisebb párja`, `// 0: nincs ilyen hónap`.
> - A metódus fölé egy-két sorban azt írd le, amit a hívónak tudnia kell: mit ad vissza, és mi történik a határesetekben. Azt ne, hogy **hogyan** csinálja: az a törzsből látszik.
> - Ha a megjegyzés és a kód mást mond, a kód az igaz. A megjegyzést a kóddal együtt javítsd.
> - A jegyzet mintaprogramjaiban a sorok végén álló megjegyzések a tanulást segítik; a saját programodba ennyi nem kell.

**Működés:**

1. Konstansba tedd a mély és a magas magánhangzókat.
2. A `VowelHarmony` két `bool` változóban jegyzi meg, talált-e mély, illetve magas magánhangzót (kisbetűsítve vizsgálj).
3. A ciklus után négy eset (`if` – `else if` – `else`): mindkettő → vegyes, csak mély, csak magas, egyik sem. Az eredmény egy `string` változóba kerül, és a metódus utolsó sora adja vissza.
4. Írj a metódus fölé kétsoros megjegyzést arról, mit ad vissza.
5. A főprogram egy szótömbön `foreach` ciklussal hívja meg, a szót 8 karakter szélesen, balra igazítva írja ki.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A minta szavai | `papír` és `kávé` vegyes, `Ödön` és `TÜKÖR` magas |
| A `ToLower` nélkül | `TÜKÖR`: `nincs benne magánhangzó`; az `Ödön` magas marad, mert a második `ö` kisbetű |
| A konstansok helyett változók | fordítási hiba: `CS8421` |

**Továbbfejlesztési lehetőségek:**

- A metódus a szó helyett egy egész mondatot kapjon, és szavanként adja vissza az eredményt (`Split`, 4.6).
- Számold meg egy szövegben a mély, a magas és a vegyes hangrendű szavakat.

---

## 5.8 Az év hány százaléka telt el?

**Cél:** a program bekér egy időpontot (év, hónap, nap, óra, perc), és kiírja, hogy az év szökőév-e, hány napos, hányadik napja a megadott nap, és az évnek hány százaléka telt el addig a percig. A napot csak az adott hónap napjainak száma szerint fogadja el.

**Minta kimenet:**

<!-- színek: 9:1-30 sárga -->
```text
Add meg az időpontot!
Év (1901–2100): «2026»
Hónap (1–12): «12»
Nap (1–31): «9»
Óra (0–23): «19»
Perc (0–59): «30»
2026. nem szökőév, 365 napos.
Ez az év 343. napja.
Az évből eddig 93,92% telt el.
```

Az utolsó sor sárga. Ez a fejezet záró feladata: új elem nincs benne, a metódusok egymásra épülnek.

**Működés:**

1. Másold át a `ReadInt` és a `WriteLineColored` metódust (5.1).
2. Írd meg a következő metódusokat; mindegyik a korábbiakat használja:
   - `bool IsLeapYear(int year)`: a 2.2 szabálya;
   - `int DaysInYear(int year)`: 365 vagy 366 (egysoros);
   - `int DaysInMonth(int year, int month)`: tömbből, szökőévben a február 29;
   - `int DayOfYear(int year, int month, int day)`: az előző hónapok napjai összeadva, plusz a nap;
   - `double YearPercent(int year, int month, int day, int hour, int minute)`: az eltelt percek és az év perceinek aránya százalékban.
3. A nap bekérésénél a felső határ a `DaysInMonth(year, month)`.
4. A főprogram csak bekér és kiír; a százalék sora sárga.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| 2026. 12. 09. 19:30 | 343. nap, 93,92% |
| 2024. 02. `30`, majd `29`, 12:00 | a 30-at nem fogadja el (`Nap (1–29)`, piros újrakérdezés); 60. nap, 16,26% |
| 2026. 01. 01. 0:00 | 1. nap, 0,00% |
| 2024. 07. 02. 0:00 | 184. nap, 50,00%: a szökőév pontosan fele |
| 2100. 12. 31. 23:59 | `nem szökőév` (100-zal osztható, 400-zal nem); 100,00%, mert a hiányzó egy perc két tizedesjegyre kerekítve eltűnik |
| A `DayOfYear`-ben `m <= month` | minden nap egy hónappal később lesz, decemberben a százalék 100 fölé megy |

A 09. fejezetben a `DateTime` típus ezt egyszerűbben tudja (`DayOfYear`, `DateTime.IsLeapYear`). Most az a cél, hogy lásd, hogyan épül fel egy nagyobb feladat kis, egyenként kipróbálható metódusokból.

**Továbbfejlesztési lehetőségek:**

- Írd ki azt is, hány nap van hátra az évből, és hány nap van hátra a születésnapodig.
- Írj `string DayName(int year, int month, int day)` metódust, amely megmondja, a hét melyik napjára esik a dátum. (Ötlet: 2026. január 1. csütörtök; számold ki, hány nap telt el azóta, és vedd a 7-tel való osztás maradékát.)

---

## Összefoglalás

- Metódus: `static` + visszatérési típus + név + paraméterek, törzs kapcsos zárójelben. A `Program.cs` végére írjuk.
- Hívás: név és argumentumok: `ReadInt("Kor: ", 3, 99)`. Az argumentumok sorrendben a paraméterekbe kerülnek.
- `return` érték: befejezi a metódust; a metódus utolsó sora. `void`: nincs visszatérési érték. Egysoros törzs: `=> kifejezés;`.
- Hatókör: a paraméter és a metódus változója csak a metódusban él. A `static` metódus a főprogram változóit nem látja, a konstansait igen.
- `bool` metódus: `Is…`, `Has…`, `Can…` név, `return feltétel;`.
- Ciklus, amely megáll a találatnál: `while (i < n && nem ez az) { i++; }`; utána az `i < n` jelenti, hogy volt találat. Előbb a határ, utána az elem vizsgálata.
- Ha az eredmény több ágon dől el: változóba gyűjtöd, a metódus végén egy `return` adja vissza.
- Több eredmény: tuple (`(double Perimeter, double Area)`), a hívó szétbontja; régebbi forma az `out` paraméter.
- Értéktípusú paraméter másolat; tömb és lista paraméter a hívó adatára mutat, a metódus módosíthatja. A `string` nem módosítható: az új szöveget vissza kell adni.
- Színes sor egy hívással: `WriteLineColored(szöveg, szín)`.
- Megjegyzés: a miértet és a határesetet írd le, ne azt, amit a kód amúgy is elmond.
- Refaktorálás: kijelölés, **Ctrl + .**, *Extract local function*; léptetés metódusba: **F11**.

> **Jó tudni: túlterhelés.** A beépített metódusoknak gyakran több változata van ugyanazzal a névvel, más paraméterekkel: `Math.Round(x)` és `Math.Round(x, 2)`, vagy a `Console.WriteLine` szöveggel, számmal, paraméter nélkül. Ez a **túlterhelés** (overloading). A `Program.cs` végére írt metódusoknál ez nem megy: két azonos nevű metódusra a fordító `CS0128` hibát ad (*A local variable or function named 'Area' is already defined in this scope*). Osztályban már írhatsz túlterhelt metódusokat; a 19. fejezetben több konstruktor is lesz ugyanabban az osztályban.

A fejezet mintái egy programban:

```csharp
#nullable disable
int[] scores = [12, 18, 7, 20];
Console.WriteLine($"Átlag: {Average(scores):F2}");       // hívás: név, zárójelben az argumentum
(int min, int max) = MinMax(scores);                     // két érték egyszerre
Console.WriteLine($"Legkisebb: {min}, legnagyobb: {max}");
int index = IndexOfFirstBelow(scores, 10);               // keresés: hol az első 10 pont alatti?
Console.WriteLine(index >= 0 ? $"Az első 10 pont alatti: a(z) {index + 1}. dolgozat" : "Nincs 10 pont alatti.");
AddBonus(scores, 2);                                     // a tömböt a metódus módosítja
Console.WriteLine($"Pótponttal: {string.Join(", ", scores)}");
if (IsPassed(scores[2]))
{
    WriteLineColored("A 3. dolgozat megfelelt.", ConsoleColor.Green);
}
else
{
    WriteLineColored("A 3. dolgozat nem felelt meg.", ConsoleColor.Red);
}

static double Average(int[] numbers)                     // visszatérési típus, név, paraméterek
{
    int sum = 0;
    foreach (int n in numbers)
    {
        sum += n;
    }
    return (double)sum / numbers.Length;                 // return: az eredmény
}

static (int Min, int Max) MinMax(int[] numbers)          // tuple: több visszatérési érték
{
    int min = numbers[0];
    int max = numbers[0];
    foreach (int n in numbers)
    {
        min = Math.Min(min, n);
        max = Math.Max(max, n);
    }
    return (min, max);
}

static int IndexOfFirstBelow(int[] numbers, int limit)   // a ciklus megáll a találatnál
{
    int i = 0;
    while (i < numbers.Length && numbers[i] >= limit)
    {
        i++;
    }
    return i < numbers.Length ? i : -1;                  // -1: nincs ilyen elem
}

static void AddBonus(int[] numbers, int bonus)           // void: nincs visszatérési érték
{
    for (int i = 0; i < numbers.Length; i++)
    {
        numbers[i] += bonus;
    }
}

static bool IsPassed(int score) => score >= 10;          // egysoros metódus

static void WriteLineColored(string text, ConsoleColor color)
{
    Console.ForegroundColor = color;
    Console.WriteLine(text);
    Console.ResetColor();
}
```

A program kimenete (az utolsó sor piros):

<!-- színek: 5:1-29 piros -->
```text
Átlag: 14,25
Legkisebb: 7, legnagyobb: 20
Az első 10 pont alatti: a(z) 3. dolgozat
Pótponttal: 14, 20, 9, 22
A 3. dolgozat nem felelt meg.
```

## Mit ír ki?

Előbb gondold végig papíron, utána futtasd le. Mind a négy blokk egy-egy önálló program; a metódusok a végén állnak.

**1.**

```csharp
Console.WriteLine($"A: {Square(3) + Square(4)}");
Console.WriteLine($"B: {Square(Square(2))}");
Console.WriteLine($"C: {Bigger(7, Square(3))}");
Console.WriteLine($"D: {Bigger(Square(-3), 9)}");

static int Square(int x) => x * x;
static int Bigger(int x, int y) => x > y ? x : y;
```

**2.**

```csharp
int n = 5;
int[] a = [5, 5];
Change(n, a);
Console.WriteLine($"A: {n} {a[0]} {a[1]}");
string s = "nap";
Append(s);
Console.WriteLine($"B: {s}");
s = Appended(s);
Console.WriteLine($"C: {s}");

static void Change(int x, int[] numbers)
{
    x = 10;
    numbers[0] = 10;
    numbers = [20, 20];
}
static void Append(string text)
{
    text += "fény";
}
static string Appended(string text) => text + "fény";
```

**3.**

```csharp
(int low, int high) = MinMax([4, 9, 1, 7]);
Console.WriteLine($"A: {low} {high}");
bool ok = int.TryParse("12a", out int value);
Console.WriteLine($"B: {ok} {value}");
Console.WriteLine($"C: {Sign(0)} {Sign(-3)} {Sign(8)}");

static (int Min, int Max) MinMax(int[] numbers)
{
    int min = numbers[0];
    int max = numbers[0];
    foreach (int x in numbers)
    {
        if (x < min)
        {
            min = x;
        }
        if (x > max)
        {
            max = x;
        }
    }
    return (min, max);
}
static string Sign(int x)
{
    string result;
    if (x > 0)
    {
        result = "pozitív";
    }
    else if (x < 0)
    {
        result = "negatív";
    }
    else
    {
        result = "nulla";
    }
    return result;
}
```

**4.**

```csharp
int[] heights = [4, 8, 15, 16, 23];
Console.WriteLine($"A: {FirstOver(heights, 10)}");
Console.WriteLine($"B: {FirstOver(heights, 3)}");
Console.WriteLine($"C: {FirstOver(heights, 30)}");
Console.WriteLine($"D: {FirstOver([], 0)}");

static int FirstOver(int[] numbers, int limit)
{
    int i = 0;
    while (i < numbers.Length && numbers[i] <= limit)
    {
        i++;
    }
    return i < numbers.Length ? numbers[i] : -1;
}
```

A 2. blokkban a `numbers = [20, 20];` sor a paramétert egy **új** tömbre állítja át; ettől a hívó tömbje már nem változik. Gondold végig, mi történt előtte a `numbers[0] = 10;` sornál. A 4. blokknál azt is gondold végig, melyik sorok változnának, ha a `while` feltételének két fele fordított sorrendben állna.

## Kapott program: dolgozatpontok

A `ch05-test-scores.cs` fájl a jegyzet `given-programs` mappájában van. Készíts új projektet, a program szövegét másold a `Program.cs` fájlba, és futtasd le, mielőtt bármit átírsz.

```csharp
// Kapott program az 5. fejezethez: dolgozatpontok.
#nullable disable
int[] points = [12, 18, 7, 20, 15];

AddBonus(points[2]);
Console.WriteLine($"A 3. dolgozat a pótpontokkal: {points[2]} pont");
Console.WriteLine($"Átlag: {Average(points)} pont");
for (int i = 0; i < points.Length; i++)
{
    Console.WriteLine($"{i + 1}. dolgozat: {points[i]} pont, {Grade(points[i])}");
}

static void AddBonus(int score)
{
    score += 2;
}

static double Average(int[] numbers)
{
    int sum = 0;
    foreach (int n in numbers)
    {
        sum += n;
    }
    return sum / numbers.Length;
}

static string Grade(int score)
{
    string grade;
    if (score >= 18)
    {
        grade = "jeles";
    }
    else if (score >= 15)
    {
        grade = "jó";
    }
    else if (score >= 12)
    {
        grade = "közepes";
    }
    else if (score >= 9)
    {
        grade = "elégséges";
    }
    else
    {
        grade = "elégtelen";
    }
    return grade;
}
```

**Előbb értsd meg:**

1. A 3. dolgozat 7 pontos maradt, pedig a program 2 pótpontot adott rá. Miért? Lépj be az `AddBonus`-ba **F11**-gyel, és figyeld a `score` és a `points[2]` értékét.
2. Az átlag 14, pedig 72 / 5 = 14,4. A metódus `double` értéket ad vissza; hol veszett el a tizedes rész?
3. A `Grade` metódus `if` – `else if` láncában számít a feltételek sorrendje. Milyen jegyet kapna a 20 pontos dolgozat, ha a `score >= 9` vizsgálat állna legelöl? Szólna-e a fordító, mint a 2.1 `switch` kifejezésénél?

**Módosítsd:**

1. Az `AddBonus` adja vissza az új pontszámot, és kapja paraméterként a pótpont mennyiségét is. A pontszám nem lehet több 20-nál (konstans; `Math.Min`). Adj 2 pótpontot a 3. és 6-ot az 5. dolgozatra.
2. Javítsd az átlagot, és írd ki egy tizedesjegyre.
3. Írj `int CountGrade(int[] scores, string grade)` metódust, amely megszámolja, hány dolgozat kapott adott jegyet (a `Grade` metódust használja), és írd ki a jelesek számát.
4. A jeles dolgozatok sora legyen zöld, az elégteleneké piros (`WriteLineColored`, 5.1).

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Az eredeti program | a 3. dolgozat 7 pont, átlag 14 pont |
| A módosított program | a 3. dolgozat 9 pont, az 5. dolgozat 20 pont (nem 21); átlag 15,8 pont; jeles dolgozat: 3 db, a soruk zöld |
| A módosított programban a 3. dolgozat 7 helyett 4 pontos | a pótponttal 6 pont, elégtelen: a sora piros |

## Gyakorló feladatok

1. **Véletlen jelszó.** Írj `char RandomUpper()` metódust, amely az angol ábécé egy véletlen nagybetűjét adja vissza (kódjuk 65–90; `(char)Random.Shared.Next(65, 91)`). Erre építve írj `string Password(int length)` metódust, és írj ki vele egy 6 karakteres jelszót.
2. **Tömbfeltöltés, kiírás, intervallum.** Írj `void Fill(int[] numbers, int max)` metódust, amely a kapott tömböt 1 és `max` közötti véletlen egészekkel tölti fel, és `void Print(int[] numbers)` metódust, amely egy sorba írja az elemeket. Próbáld ki egy 10 és egy 100 elemű tömbbel, különböző `max` értékekkel. Írj harmadik metódust is, amely a tömb legszűkebb intervallumát adja meg, vagyis a legkisebb és a legnagyobb elemét (tuple).
3. **Permutáció.** Írj `int[] Permutation(int n)` metódust, amely az 1, 2, …, *n* számok egy véletlen sorrendjét adja vissza (az 5.5 `Shuffle` mintájára, `int[]` tömbre).
4. **Legnagyobb közös osztó.** Írj `int Gcd(int a, int b)` metódust az euklideszi algoritmussal: amíg `b` nem 0, `(a, b) = (b, a % b)`; az eredmény `a`. Erre építve írj `int Lcm(int a, int b)` metódust a legkisebb közös többszörösre.
5. **Hányszor szerepel?** Írj `int CountOf(int[] numbers, int value)` metódust, amely megszámolja, hányszor szerepel egy érték a tömbben. A főprogram egy 50 elemű, 1–10 közötti véletlen számokkal feltöltött tömbre minden értéket megszámol.
6. **Egyező karakterek.** Írj metódust, amely két szöveget kap, és visszaadja, hány helyen áll bennük ugyanaz a karakter (a rövidebb hosszáig): `sátortábor` és `bátorság` → 5; `ágy` és `vágy` → 0.
7. **Párosak előre.** Írj metódust, amely egy egész elemű tömbből új tömböt készít: elöl a páros elemek, utánuk a páratlanok, mindkét csoport az eredeti sorrendben. Az eredeti tömb ne változzon.
8. **Prím, amely 1-re végződik.** Írj metódust, amely egy *n* pozitív egészhez (1–6) visszaadja az első olyan *n* jegyű prímszámot, amely 1-re végződik (az 5.6 `IsPrime` metódusával; a ciklus álljon meg az első találatnál). Mi legyen az eredmény *n* = 1 esetén?
9. **Refaktorálás.** Vedd elő a 2.8 vagy a 4.1 feladat megoldását, és emeld ki belőle a jól elkülöníthető részeket metódusokba (**Ctrl + .**, *Extract local function*). A színes sorokat a `WriteLineColored` írja. A főprogram végül néhány beszédes nevű hívásból álljon. Ellenőrizd, hogy a kimenet ugyanaz maradt.
10. **Keresd meg!** Nyisd meg a [Math osztály](https://learn.microsoft.com/dotnet/api/system.math) leírását, és keresd meg a metódusok között azt, amelyik egy számot két határ közé szorít (ha a szám kisebb az alsó határnál, az alsót, ha nagyobb a felsőnél, a felsőt adja vissza), és azt, amelyik egyszerre adja meg egy egész osztás hányadosát és maradékát. Az elsővel írd át a kapott program `AddBonus` metódusát úgy, hogy a pontszám 0 és 20 között maradjon, akkor is, ha a „pótpont” negatív (levonás). A másodikkal válts át másodperceket perc:másodperc alakra (200 másodperc → `3:20`). Ennek a metódusnak két változata van: az egyik tuple-t ad vissza, a másik `out` paramétert használ (5.4). Próbáld ki mindkettőt, és megjegyzésben írd a program elejére a két metódus nevét és paramétereit.

> **Vizsgaszemmel.**
>
> - **Ismétlődő bekérés és kiírás metódusba:** a konzolos vizsgafeladat jellemzően sok, egymáshoz hasonló részfeladatból áll (például „írja ki … a képernyőre” minta szerint). Ha ugyanazt a kódot másodszor írnád le, készíts belőle metódust.
> - **A metódus ne írjon ki, hanem adjon vissza:** a számolást végző metódus eredményt adjon vissza, a kiírás a főprogramban legyen. Így a metódust máshol is felhasználhatod, és könnyű ellenőrizni (25. fejezet: tesztelés).
> - **Beszédes név:** a metódus neve igével kezdődik, és megmondja, mit csinál (`CountGrade`, `IsTriangle`). Az értékelésnél a kód olvashatósága is számít.
> - **Egy `return` a metódus végén:** ha az eredmény több ágon dől el, gyűjtsd változóba. A `CS0161` hiba azt jelenti, hogy a metódus végére úgy is el lehet jutni, hogy nem ad vissza értéket.

<!-- pdf-page-break -->

# 06 – Programozási tételek 1.: egy sorozat

| | |
|---|---|
| **Témakör** | ismételhető véletlen (`new Random(mag)`); a programozási tételek ciklussal: összegzés, átlag, megszámlálás; szélsőérték (érték és hely); keresés („van-e, és hol?”), eldöntés („van-e”, „mind”) és kiválasztás megálló ciklussal; kiválogatás és másolás új listába; feltételes szélsőérték; szomszédos elemek; gyakoriság tömbbel és szótárral; beépített rendezés (`Sort`, `Reverse`, `Array.Sort`), medián |
| **Előfeltétel** | 05. fejezet: metódusok, `ReadInt`, `WriteLineColored`, ciklus, amely megáll a találatnál (5.2); 03. fejezet: tömb, lista, szótár, `foreach`; 02. fejezet: ciklusok, bekérés ellenőrzéssel |
| **Törzsfeladatok** | 6.1, 6.2, 6.3, 6.4, 6.5, 6.6, 6.7, 6.9 |
| **Becsült idő** | kb. 11 tanóra |
| **Forrás** | a 6.1–6.6 és a 6.9 feladat, valamint az 1. gyakorló feladat Molnár Judit Zita feladatai alapján készült |

Sok programozási feladat ugyanarra a néhány kérdésre vezethető vissza: mennyi összesen, hány ilyen van, melyik a legnagyobb, van-e ilyen, hol van, melyek azok. Ezekre a kérdésekre bevált megoldási minták vannak: a **programozási tételek** (nevezetes algoritmusok; angolul az egyes algoritmusok nevén: summation, counting, maximum selection, linear search…). Mindegyiknek van egy állandó váza (kezdőérték, ciklus, feltétel, frissítés), és csak a feltétel vagy az adat változik.

Ebben a fejezetben a tételeket ciklussal írod meg, számokon és szavakon, hogy a váz jól látsszon. A 07. fejezet több sorozatra és a rendezésre viszi tovább őket, a 09. fejezet objektumlistán használja, a 12–16. fejezet pedig megmutatja, hogyan írja le ugyanezt egy sorban a LINQ. Mind erre a fejezetre épít.

**Olvasnivaló a fejezethez** (csharptutorial.hu, *Helló C#! Helló Világ!*): [Elemek előfordulásainak megszámolása](https://csharptutorial.hu/docs/hellovilag-hellocsharp/7-algoritmusok/elemek-elofordulasainak-megszamolasa/), [Legkisebb, legnagyobb elem kiválasztása](https://csharptutorial.hu/docs/hellovilag-hellocsharp/7-algoritmusok/legkisebb-legnagyobb-elem-kivalasztasa/), [Lineáris keresés](https://csharptutorial.hu/docs/hellovilag-hellocsharp/7-algoritmusok/linearis-kereses/).

> **Háttér: mi az a „programozási tétel”?**
>
> A „programozási tétel” magyar szakszó: a hazai informatikaoktatásban így hívják a gyakran visszatérő feladattípusok bevált megoldási mintáit. A név az ELTE programozásoktatásából terjedt el, Szlávi Péter és Zsakó László tananyagai nyomán; azóta sok magyar tankönyv és tanár használja.
>
> Miért „tétel”? Mert mindegyik mintáról belátható, hogy a megadott feltételek mellett mindig helyes eredményt ad, ahogy egy matematikai tételről. Angolul nincs rá közös szó: ott az egyes algoritmusokat a saját nevükön emlegetik (summation, counting, linear search).

---

## 6.1 Kétjegyű számok

**Cél:** a program 200 véletlen kétjegyű számot állít elő, kiírja őket egy sorban, szóközzel elválasztva, majd megadja az összegüket és az átlagukat, az átlagnál nagyobb számok darabszámát, és hogy hány 0-ra végződő szám van köztük.

**Minta kimenet** (a számsor rövidítve):

```text
24 35 92 99 92 16 70 86 66 42 91 27 46 55 21 37 55 20 56 81 … 31 16 58 89 63 76

Összeg: 10943, átlag: 54,72
Átlag fölötti: 100 db
0-ra végződő: 14 db
```

> **Új elem: ismételhető véletlen**
>
> ```csharp
> Random random = new(2026);
> int number = random.Next(10, 100);
> ```
>
> A `Random.Shared` minden futáskor más számokat ad. A `new Random(2026)` egy saját véletlenszám-előállító, amelynek a **kezdőértéke** (seed, mag) 2026: ugyanazzal a maggal minden futáskor **ugyanaz** a számsor jön ki. Teszteléshez és ellenőrzéshez ez kell: a fejezet példái a 2026-os magot használják (.NET 10 alatt), így a te programod is pontosan a minta kimenetet adja. Ha a program elkészült, a `new()` (mag nélkül) vagy a `Random.Shared` adja a valódi véletlent.
>
> Bővebben: [Random osztály](https://learn.microsoft.com/dotnet/api/system.random)

> **Új elem: összegzés és megszámlálás**
>
> ```csharp
> int sum = 0;                          // összegzés: gyűjtőváltozó 0-ról
> foreach (int number in numbers)
> {
>     sum += number;
> }
>
> int endsInZero = 0;                   // megszámlálás: számláló 0-ról
> foreach (int number in numbers)
> {
>     if (number % 10 == 0)             // a feltétel: ez az egyetlen egyedi rész
>     {
>         endsInZero++;
>     }
> }
> ```
>
> - **Összegzés:** a gyűjtőváltozó a ciklus előtt 0, a ciklusban minden elemet hozzáadunk. Az **átlag** az összeg osztva a darabszámmal; ügyelj az egész osztásra (`(double)sum / numbers.Length`).
> - **Megszámlálás:** a számláló a ciklus előtt 0, és csak akkor nő, ha az elemre igaz a feltétel.
> - Ugyanabban a ciklusban több tétel is futhat. Az átlag fölötti elemeket viszont csak egy **második** ciklus számolhatja meg: az átlagot az első ciklus végén tudod meg.

**Működés:**

1. Konstans: a számok darabszáma (200). Hozd létre a `Random` objektumot 2026-os maggal.
2. Töltsd fel a tömböt `random.Next(10, 100)` értékekkel, és írd ki egy sorban (`string.Join`).
3. Első ciklus: összegzés. Számold ki és írd ki az átlagot két tizedesre.
4. Második ciklus: két megszámlálás egyszerre (átlag fölötti, 0-ra végződő).

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A 2026-os maggal | összeg 10943, átlag 54,72, átlag fölötti 100, 0-ra végződő 14 |
| Kétszer egymás után futtatod | mindkétszer ugyanaz a számsor |
| `new Random(2026)` helyett `Random.Shared.Next(10, 100)` | minden futáskor más számsor és más eredmény |
| Az átlagnál `sum / numbers.Length` | `átlag: 54,00`: egész osztás |
| `random.Next(10, 99)` | a 99 sosem jön ki: a felső határ nem jár bele |

**Továbbfejlesztési lehetőségek:**

- Számold meg a páros és a páratlan számokat egyetlen ciklusban.
- A számok kiírása 20-asával, soronként történjen (`i % 20 == 19` után sortörés).

> **Háttér: Gauss és az egytől százig összeadott számok**
>
> Az összegzéshez nem mindig kell ciklus. A történet szerint Carl Friedrich Gauss, a későbbi nagy matematikus kisiskolás korában azt a feladatot kapta, hogy adja össze a számokat 1-től 100-ig. Pillanatok alatt kész lett: észrevette, hogy az első és az utolsó szám összege 101, a másodiké és az utolsó előttié is, és ilyen párból éppen 50 van. Az eredmény 50 · 101 = 5050.
>
> A tanulság a programozóknak is szól. A ciklus száz lépésben számol, a képlet (`n * (n + 1) / 2`) egyben. A számítógépnek száz lépés semmi, de százmilliárd már nem az: mielőtt ciklust írsz, érdemes megnézni, nincs-e a feladatnak rövidebb útja.

---

## 6.2 Magasságok

**Cél:** a tornaórán névsor szerint sorba álló 20 diák magassága egy tömbben van (160 és 190 cm közötti véletlen értékek, 2026-os maggal). A program kiírja a legmagasabb és a legalacsonyabb magasságot, és hogy a névsorban hányadik az illető, hányan olyan magasak, mint a legmagasabb, végül azt, hogy melyik diák előtt áll a legtöbb nála magasabb diák.

**Minta kimenet:**

```text
Magasságok névsor szerint: 164 168 188 190 188 162 180 186 179 171 188 166 172 175 163 169 175 163 176 184
Legmagasabb: 190 cm (sorszáma: 4)
Legalacsonyabb: 162 cm (sorszáma: 6)
A legmagasabbal egyforma magas: 1 fő
A legtöbb nála magasabb diák (15 fő) a 18. sorszámú diák előtt áll.
```

> **Új elem: szélsőérték (maximum- és minimumkiválasztás)**
>
> ```csharp
> int maxIndex = 0;                           // az első elem a „legjobb eddig”
> for (int i = 1; i < heights.Length; i++)
> {
>     if (heights[i] > heights[maxIndex])     // jobb az eddigi legjobbnál?
>     {
>         maxIndex = i;
>     }
> }
> // érték: heights[maxIndex], hely: maxIndex (a sorszám maxIndex + 1)
> ```
>
> - A kezdőérték az **első elem**, nem 0 és nem egy „nagyon kicsi” szám: így a tétel negatív számokra is működik (a kapott program erről szól).
> - Érdemes a **helyét** (indexét) megjegyezni, nem az értékét: az index ismeretében az érték is megvan (`heights[maxIndex]`), és a párhuzamos tömbökben (3.6) a hozzá tartozó név is.
> - **Holtverseny** esetén a `>` az **első** legnagyobbat adja, a `>=` az utolsót.
> - A minimum ugyanez `<` jellel. A két tétel egy ciklusban is futhat.
>
> Bővebben: [Legkisebb, legnagyobb elem kiválasztása](https://csharptutorial.hu/docs/hellovilag-hellocsharp/7-algoritmusok/legkisebb-legnagyobb-elem-kivalasztasa/)

**Működés:**

1. Töltsd fel a tömböt (`random.Next(160, 191)`), és írd ki.
2. Egy ciklusban keresd meg a legmagasabb és a legalacsonyabb diák indexét; a kiírásnál a sorszám az index + 1.
3. Megszámlálással számold meg, hányan olyan magasak, mint a legmagasabb.
4. Az utolsó kérdéshez minden diáknál (külső ciklus) számold meg, hányan magasabbak nála az előtte állók közül (belső ciklus `j < i`-ig), és ezekre a darabszámokra futtass maximumkiválasztást.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A 2026-os maggal | 190 cm (4.), 162 cm (6.), 1 fő; a 18. diák előtt 15 magasabb áll |
| A feltöltés után `heights[3] = 188;` | legmagasabb 188 cm, sorszáma 3; egyforma magas: 4 fő |
| Ugyanez, a maximumnál `>=` | sorszáma 11: holtversenyben az utolsó |
| A belső ciklus `j < heights.Length`-ig megy | a kérdés megváltozik: az egész sorban számolja a magasabbakat, az eredmény a legalacsonyabb diák (6. sorszám, 19 fő) |

**Továbbfejlesztési lehetőségek:**

- Írd ki a második legmagasabbat is (aki nem a legmagasabb, azok közül a legmagasabb).
- Számold ki, mennyivel tér el a legmagasabb és a legalacsonyabb az átlagtól.

---

## 6.3 Ranglista

**Cél:** egy internetes játék 100-as ranglistáján a játékosok életkora egy tömbben van (8 és 80 év közötti véletlen értékek, 2026-os maggal). A program kiírja az életkorokat, majd válaszol: van-e köztük 10 éves, és ha igen, hányadik helyen áll; van-e kiskorú (14 év alatti); van-e fiatalkorú (14–17 éves); mindenki elmúlt-e 12 éves; mennyi a nagykorúak átlagéletkora.

**Minta kimenet** (a számsor rövidítve):

<!-- színek: 3:1-27 zöld -->
```text
19 28 74 80 74 13 56 70 53 34 74 22 37 44 17 30 45 16 46 65 … 80 12 22 72 37 31 29

Van 10 éves, helyezése: 53.
Van-e kiskorú (14 év alatti): igen
Van-e fiatalkorú (14–17 éves): igen
Mindenki elmúlt 12 éves: nem
A nagykorúak (84 fő) átlagéletkora: 49,4 év
```

A keresés sora zöld, ha van találat, és piros, ha nincs.

> **Új elem: keresés, eldöntés, kiválasztás**
>
> ```csharp
> int position = 0;                                        // keresés: „van-e, és hol?”
> while (position < ages.Length && ages[position] != 10)   // megáll a találatnál vagy a végén
> {
>     position++;
> }
> bool found = position < ages.Length;                     // eldöntés: a vége előtt állt meg?
> ```
>
> - Ez az 5.2 `MonthNumber` ciklusa, és most nevet kap: **keresés** (lineáris keresés, linear search). A ciklus addig lép, amíg van még elem, **és** a mostani nem az, amit keresünk. Utána a `position < ages.Length` megmondja, volt-e találat; ha volt, a `position` a helye.
> - **Eldöntés** („van-e?”): ugyanez a ciklus, de csak az igen vagy a nem kell belőle: `bool hasChild = child < ages.Length;`.
> - A ciklus feltételében a keresett tulajdonság **tagadása** áll: 14 év alattit keresünk, tehát addig lépünk, amíg `ages[child] >= 14`. Összetett tulajdonságnál a legegyszerűbb az egész elé `!` jelet írni: `!(ages[i] >= 14 && ages[i] < 18)`.
> - **„Mind ilyen?”**: ellenpéldát keresünk. „Mindenki elmúlt 12” = „nincs 12 évesnél fiatalabb”. Ha a keresés a tömb végéig ért (`tooYoung == ages.Length`), nem volt ellenpélda.
> - A találat helyét csak akkor használd, ha volt találat: ezt a ciklus után **meg kell vizsgálni**. Ha a helyet egy metódus adja vissza, a „nincs” jele a −1 (mint az `IndexOf`, 4.3).
> - **Kiválasztás:** ha biztosan tudod, hogy van ilyen elem, a határ vizsgálata elhagyható: `int i = 0; while (ages[i] != 10) { i++; }`. Ha mégsem lenne, a program `IndexOutOfRangeException`-nel leáll.
> - Miért nem megszámlálás? A „hány 14 év alatti van?” is megmondja, van-e ilyen, de mind a 100 elemet végignézi. A keresés az első találatnál megáll.
>
> Bővebben: [Lineáris keresés](https://csharptutorial.hu/docs/hellovilag-hellocsharp/7-algoritmusok/linearis-kereses/)

**Működés:**

1. Töltsd fel és írd ki a tömböt (`random.Next(8, 81)`).
2. Keresés: a 10 éves helyezése zöld sorban, vagy piros sorban az, hogy nincs ilyen (`WriteLineColored`, 5.1).
3. Két eldöntés (kiskorú, fiatalkorú) és egy „mind” (mindenki elmúlt 12). Minden keresőciklus saját, beszédes nevű indexváltozót kap.
4. Feltételes összegzés és megszámlálás egy ciklusban: a 18 évesek és idősebbek életkorának összege és száma, majd az átlaguk.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A 2026-os maggal | a minta kimenet |
| 10 helyett 81 évest keresel | `Nincs 81 éves.` (pirossal) |
| A keresés után kiírod a `position` értékét | 52: a ciklusmag 52-szer futott le, a keresés az 53. elemnél megállt, a hátralevő 47 elemet meg sem nézte |
| 81 évest keresel, és a ciklus feltételéből elhagyod a `position < ages.Length &&` részt | `IndexOutOfRangeException`: ez már kiválasztás, amely csak akkor jó, ha biztosan van találat |
| 81 évest keresel, és a `position < ages.Length` vizsgálat nélkül írod ki a helyezést | `Van 81 éves, helyezése: 101.`: hibás válasz, hibaüzenet nélkül |
| A „mind” kérdésnél `tooYoung == ages.Length` helyett `tooYoung < ages.Length` | a válasz megfordul (`igen`): így azt mondja meg, van-e ellenpélda |

**Továbbfejlesztési lehetőségek:**

- A ranglistán három 8 éves van. Írd ki az utolsó helyezését is: a keresés hátulról indul (`ages.Length - 1`), az index csökken, a határ `index >= 0`. (Az első a 21., az utolsó a 33. helyen áll.)
- Írj `bool Any(int[] numbers, int min, int max)` metódust, amely eldönti, van-e a tömbben `min` és `max` közötti elem, és használd a kiskorú és a fiatalkorú kérdéshez.

---

## 6.4 Hegycsúcsok

**Cél:** egy vonal mentén, egyenlő távolságonként megmérték a terep tengerszint feletti magasságát (méterben); a mérések a programban vannak. Hegycsúcs az a mérés, amely mindkét szomszédjánál magasabb. A program kiírja a csúcsokat, a számukat, és a legalacsonyabb csúcsot. A két szélső mérés nem lehet csúcs, mert csak egy szomszédja van.

**Minta kimenet:**

<!-- színek: 7:1-41 sárga -->
```text
Mérések (m): 120 135 158 142 160 160 155 171 168 170 190 185 140 152 150
  csúcs: 3. mérés, 158 m
  csúcs: 8. mérés, 171 m
  csúcs: 11. mérés, 190 m
  csúcs: 14. mérés, 152 m
Hegycsúcsok száma: 4
A legalacsonyabb csúcs: 152 m (14. mérés)
```

Az utolsó sor sárga.

> **Új elem: szomszédos elemek és feltételes szélsőérték**
>
> ```csharp
> for (int i = 1; i < elevations.Length - 1; i++)       // az első és az utolsó kimarad
> {
>     if (elevations[i - 1] < elevations[i] && elevations[i] > elevations[i + 1])
>     {
>         // csúcs
>     }
> }
> ```
>
> - Ha egy elemet a szomszédaival hasonlítasz össze, a ciklus határait úgy válaszd meg, hogy az `i - 1` és az `i + 1` is létező index legyen.
> - A **legalacsonyabb csúcs** szélsőérték, de csak a csúcsok között. Kezdőértéknek nem jó az első elem, mert az nem csúcs. Ehelyett az index −1-ről indul („még nincs”), és az első csúcs mindenképp bekerül: `if (lowestPeakIndex == -1 || elevations[i] < elevations[lowestPeakIndex])`. Az `||` rövidzárja (2.2) miatt −1 indexnél a jobb oldal ki sem értékelődik.
> - Ha a ciklus után az index még mindig −1, nincs egyetlen csúcs sem: ezt az esetet is kezeld.

**Működés:**

1. A méréseket gyűjteménykifejezéssel add meg (a fenti 15 érték), és írd ki őket.
2. Egy ciklus a második elemtől az utolsó előttiig: ha az elem csúcs, írd ki, számold meg, és végezd el a feltételes minimumkeresést.
3. A ciklus után írd ki a darabszámot és sárgával a legalacsonyabb csúcsot, vagy pirossal azt, hogy nincs csúcs (`WriteLineColored`, 5.1).

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A fenti mérések | 4 csúcs; a legalacsonyabb 152 m (14. mérés); a `160 160` fennsík nem csúcs, mert egyik eleme sem nagyobb mindkét szomszédjánál |
| A ciklus `i = 0`-tól indul | `IndexOutOfRangeException`: az `elevations[i - 1]` a −1. elem |
| A feltételből elhagyod a `lowestPeakIndex == -1 ||` részt | az első csúcsnál `IndexOutOfRangeException` |
| Csupa növekvő mérés (`[100, 110, 120]`) | `Hegycsúcsok száma: 0`, pirossal: `Nincs hegycsúcs a mérésekben.` |

**Továbbfejlesztési lehetőségek:**

- Számold meg a völgyeket is (mindkét szomszédjánál alacsonyabb mérés).
- Hol a legmeredekebb a terep? Keresd meg azt a két szomszédos mérést, amelyek között a legnagyobb a különbség (`Math.Abs`).

---

## 6.5 Szavak

**Cél:** a program legfeljebb 20 szót kér be (üres sorra előbb is abbahagyja), majd kiírja a leghosszabbat és az átlagos szóhosszt, egy új listába kiválogatja az átlagnál hosszabb szavakat, végül egy másik új listába nagybetűsítve átmásolja az összes szót.

**Minta kimenet:**

```text
1. szó (Enter: vége): «alma»
2. szó (Enter: vége): «körte»
3. szó (Enter: vége): «szilva»
4. szó (Enter: vége): «barack»
5. szó (Enter: vége): «meggy»
6. szó (Enter: vége): «narancssárga»
7. szó (Enter: vége): «szőlő»
8. szó (Enter: vége): «»
A leghosszabb szó: narancssárga (12 betű)
Átlagos hossz: 6,14 betű
Átlagnál hosszabb szavak: narancssárga
Nagybetűvel: ALMA KÖRTE SZILVA BARACK MEGGY NARANCSSÁRGA SZŐLŐ
```

> **Új elem: kiválogatás és másolás**
>
> ```csharp
> List<string> longWords = [];               // kiválogatás: üres lista
> foreach (string w in words)
> {
>     if (w.Length > average)                // ami megfelel, bekerül
>     {
>         longWords.Add(w);
>     }
> }
>
> List<string> upperWords = [];              // másolás: minden elem, átalakítva
> foreach (string w in words)
> {
>     upperWords.Add(w.ToUpper());
> }
> ```
>
> - **Kiválogatás:** az eredmény egy új lista; a régi változatlan marad. Ha a feltételnek egyik elem sem felel meg, az új lista üres (`Count == 0`).
> - **Másolás:** az új lista ugyanannyi elemű, mint a régi, de minden elem átalakítva kerül bele. A 14. fejezetben ez lesz a leképezés (`Select`).
> - Szavaknál a szélsőérték a hosszra vonatkozik, de magát a **szót** érdemes megjegyezni: `if (w.Length > longest.Length) { longest = w; }`, kezdőértéknek az első szó.

**Működés:**

1. Bekérés `do`–`while` ciklussal listába (mint a 3.2-ben).
2. Ha nincs szó, írd ki pirossal, és ne számolj tovább. Különben egy ciklusban: a hosszak összegzése és a leghosszabb szó.
3. Kiválogatás az átlagnál hosszabb szavakra, másolás nagybetűsítve; mindkét listát írd ki `string.Join`-nal.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A minta szavai | `narancssárga`, átlag 6,14; az átlagnál hosszabb csak a `narancssárga` |
| `körte`, `szilva`, `barack` | leghosszabb: `szilva` (holtversenyben az első); átlag 5,67; átlagnál hosszabb: `szilva, barack` |
| Elsőre Enter | pirossal: `Nem írtál be szót.` (különben az `words[0]` leállna, az átlagnál pedig 0-val osztanál) |

**Továbbfejlesztési lehetőségek:**

- Válogasd ki egy harmadik listába a magánhangzóval kezdődő szavakat.
- Írd ki a szavakat hosszuk szerint csoportosítva (előbb az 1 betűsek, aztán a 2 betűsek, …).

---

## 6.6 Jegyek gyakorisága

**Cél:** egy 12 fős csoport dolgozatjegyeit rögzítjük. A program jegyeket kér be (0-ra befejezi, legfeljebb 12-t fogad el; érvénytelen számra újra kérdez), majd kiírja a jegyek számát és átlagát, a leggyengébb és a legjobb jegyet, jegyenként a darabszámot csillagokkal, végül a leggyakoribb jegyet.

**Minta kimenet:**

<!-- színek: 4:1-32 piros; 5:1-32 piros; 18:1-22 sárga -->
```text
1. jegy (1–5, 0: vége): «5»
2. jegy (1–5, 0: vége): «4»
3. jegy (1–5, 0: vége): «6»
0 és 5 közötti egész számot írj: «kettő»
0 és 5 közötti egész számot írj: «2»
4. jegy (1–5, 0: vége): «5»
5. jegy (1–5, 0: vége): «3»
6. jegy (1–5, 0: vége): «4»
7. jegy (1–5, 0: vége): «5»
8. jegy (1–5, 0: vége): «0»
Bevitt jegyek: 7 db, átlag: 4,00
Leggyengébb: 2, legjobb: 5
1:  (0)
2: * (1)
3: * (1)
4: ** (2)
5: *** (3)
A leggyakoribb jegy: 5
```

A hibás válasz utáni újrakérdezés piros (a `ReadInt` írja), a leggyakoribb jegy sora sárga.

> **Új elem: gyakoriság tömbbel**
>
> ```csharp
> int[] frequencies = new int[6];          // a 0. elem kimarad: frequencies[jegy]
> foreach (int g in grades)
> {
>     frequencies[g]++;                    // a jegy maga az index
> }
> ```
>
> - Ha az értékek kis egész számok (jegyek, kockadobás), nem kell minden értéknek külön számláló: egy tömb a számlálók sora, és **az érték maga az index**. Öt `if` helyett egyetlen sor.
> - A tömb mérete a legnagyobb érték + 1, ezért az index pontosan a jegy (az 1–5. elem); a 0. elem kimarad.
> - A **leggyakoribb érték** (módusz) a gyakoriságtömb maximumának **indexe**.
> - Ha az értékek nem kis számok (szavak, nevek, dátumok), a gyakoriságot szótárral (`Dictionary`) számoljuk: ez a következő feladat.

**Működés:**

1. Bekérés `do`–`while` ciklussal listába, az 5.1 `ReadInt` metódusával (0 és 5 között). A 0 nem kerül a listába.
2. Ha nincs jegy, írd ki pirossal. Különben egy ciklusban töltsd a gyakoriságtömböt, és összegezz.
3. A leggyengébb jegy az első olyan index 1-től felfelé, ahol a darabszám nem 0 (kiválasztás: biztosan van, mert van legalább egy jegy); a legjobb ugyanez 5-től lefelé.
4. A gyakoriságot csillagokkal írd ki (`new string('*', db)`), és közben keresd meg a módusz indexét.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A minta bemenete | 7 jegy, átlag 4,00; 2 és 5; leggyakoribb: 5 |
| Elsőre `0` | pirossal: `Nem vittél be jegyet.` |
| Tizenkétszer `3` | a 12. után nem kérdez tovább; leggyengébb és legjobb: 3 |
| `new int[6]` helyett `new int[5]` | az első 5-ösnél `IndexOutOfRangeException` |

**Továbbfejlesztési lehetőségek:**

- Ha több jegy is a leggyakoribb, mindegyiket írd ki.
- Írd ki a jegyek mellé a százalékos arányukat is.

---

## 6.7 Szavazás

**Cél:** az osztály arról szavaz, hová menjen kirándulni. A program szavazatokat kér be (egy szavazat egy úti cél neve), üres sorra befejezi. Kiírja, hány szavazat érkezett hány úti célra, úti célonként a szavazatok számát csillagokkal, végül azt, melyik úti cél kapta a legtöbb szavazatot.

**Minta kimenet:**

<!-- színek: 15:1-28 sárga -->
```text
1. szavazat (Enter: vége): «Eger»
2. szavazat (Enter: vége): «Pécs»
3. szavazat (Enter: vége): «Eger»
4. szavazat (Enter: vége): «Szeged»
5. szavazat (Enter: vége): «Pécs»
6. szavazat (Enter: vége): «Eger»
7. szavazat (Enter: vége): «Sopron»
8. szavazat (Enter: vége): «Eger»
9. szavazat (Enter: vége): «»
Szavazatok: 8, úti célok: 4
Eger     **** (4)
Pécs     ** (2)
Szeged   * (1)
Sopron   * (1)
A legtöbb szavazat: Eger (4)
```

Az eredmény sora sárga. Ha senki nem szavazott, az erről szóló sor piros.

> **Új elem: megszámlálás szótárral**
>
> <!-- pdf-breakable -->
>
> A 6.6-ban a jegy maga volt a számláló indexe. Ha az érték szöveg (város, név, műfaj), nincs mit indexnek használni: a számlálók tömbje helyett **szótár** kell (3.7). A kulcs az, amit számolsz, a hozzá tartozó érték a darabszám.
>
> ```csharp
> Dictionary<string, int> votes = [];      // kulcs: az úti cél, érték: a szavazatok száma
> …
> if (votes.ContainsKey(vote))
> {
>     votes[vote]++;                       // volt már ilyen: eggyel több
> }
> else
> {
>     votes[vote] = 1;                     // új úti cél: ez az első szavazata
> }
> ```
>
> - A minta mindig **kétágú**, mert nem létező kulcs értékét nem lehet növelni: a `votes[vote]++` előbb kiolvasná az értéket, és az hiba (3.7).
> - A szótár `Count` tulajdonsága a **különböző** úti célok száma, nem a szavazatoké. A szavazatokat külön számláló számolja.
> - A **legtöbb szavazat** szélsőérték-kiválasztás (6.2), csak most a szótár párjain mész végig: a pár `Value` részét hasonlítod, és a `Key` részét jegyzed meg.
>
> ```csharp
> string winner = "";
> int winnerVotes = 0;                     // a szótárban minden darabszám legalább 1, ezért a 0 jó kezdőérték
> foreach (KeyValuePair<string, int> pair in votes)
> {
>     if (pair.Value > winnerVotes)
>     {
>         winner = pair.Key;
>         winnerVotes = pair.Value;
>     }
> }
> ```

**Működés:**

1. Hozz létre egy `Dictionary<string, int>` szótárat és egy számlálót a szavazatoknak.
2. Bekérés `do`–`while` ciklussal (`Trim`): ha a szavazat nem üres, számold meg a szótárban a kétágú mintával, és növeld a számlálót.
3. Ha nem volt szavazat, írd ki pirossal. Különben írd ki a szavazatok és az úti célok számát.
4. Egy `foreach` ciklusban írd ki az úti célokat csillagokkal (a kulcs 8 karakter szélesen, balra igazítva), és közben keresd meg a legtöbb szavazatot kapott úti célt.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A minta bemenete | 8 szavazat, 4 úti cél; Eger nyer 4 szavazattal |
| Elsőre Enter | pirossal: `Senki nem szavazott.` |
| `Pécs`, `Eger`, `Eger`, `Pécs` | holtverseny 2–2: a bejárásban előbb álló `Pécs` az eredmény (a feltétel `>`) |
| A minta utolsó szavazata `eger` (kisbetűvel) | 5 úti cél: az `Eger` (3) és az `eger` (1) két külön kulcs |
| Az `if` és az `else` ág helyett csak `votes[vote]++;` | az első szavazatnál leáll: `KeyNotFoundException` |

**Továbbfejlesztési lehetőségek:**

- Holtversenynél írd ki az összes legtöbb szavazatot kapott úti célt (előbb a legnagyobb érték, utána kiválogatás).
- A kis- és a nagybetű ne számítson: a szavazatot alakítsd egységes formára, mielőtt a szótárba kerül (például `ToUpper()`), hogy az `Eger` és az `eger` egy kulcs legyen.
- Írd ki az eredményt ábécérendben (a kulcsok listája rendezve, 3.7).
- Írd ki az úti célok mellé a szavazatok százalékos arányát is.

---

## 6.8 Sorba rakva

**Cél:** egy futóverseny nyolc versenyzőjének neve és ideje (másodpercben) két tömbben van. A program kiírja az időket növekvő és csökkenő sorrendben, a dobogósok idejét és a mediánt, végül a teljes eredménylistát névvel, perc:másodperc alakban, a dobogósok sorát kiemelve.

Az adatok:

```csharp
string[] runners = ["Kovács Lili", "Antal Máté", "Bodnár Zsófi", "Erdős Bence",
    "Dénes Panna", "Fekete Ádám", "Gál Rita", "Hegedűs Ákos"];
int[] times = [762, 715, 801, 715, 698, 845, 733, 770];   // másodperc
```

**Minta kimenet:**

<!-- színek: 5:1-14 cián; 6:2-24 sárga; 7:2-24 sárga; 8:2-24 sárga -->
```text
Idők növekvő sorrendben: 698 715 715 733 762 770 801 845
A dobogó idői: 698, 715, 715 mp
Medián: 747,5 mp
Csökkenő sorrendben: 845 801 770 762 733 715 715 698
Eredménylista:
 1. Dénes Panna    11:38
 2. Antal Máté     11:55
 3. Erdős Bence    11:55
 4. Gál Rita       12:13
 5. Kovács Lili    12:42
 6. Hegedűs Ákos   12:50
 7. Bodnár Zsófi   13:21
 8. Fekete Ádám    14:05
```

Az eredménylista címsora cián, a három dobogós sora sárga.

> **Új elem: rendezés**
>
> ```csharp
> List<int> sortedTimes = [.. times];              // másolat: az eredeti sorrend megmarad
> sortedTimes.Sort();                              // növekvő sorrend, helyben
> sortedTimes.Reverse();                           // megfordítva: csökkenő
>
> Array.Sort(resultTimes, resultNames);            // két tömb együtt: az idők szerint
> ```
>
> - Beépített rendezés: `list.Sort()` (lista), `Array.Sort(array)` (tömb), növekvő sorrendbe, helyben. A csökkenő sorrendhez utána `list.Reverse()`.
> - A rendezés az eredeti adatot módosítja. Ha az eredeti sorrend is kell, előbb másolj: `List<int> sorted = [.. times];` (3.5).
> - Két összetartozó tömböt együtt rendez az `Array.Sort(times, runners)` (3.1): az első tömb szerint rendez, és a második elemeit ugyanúgy mozgatja.
> - Rendezés után sok kérdés egyszerű: a legkisebb az első, a legnagyobb az utolsó elem (`sorted[0]`, `sorted[^1]`), a három legjobb az első három. A **medián** a rendezett sor középső eleme; páros elemszámnál a két középső átlaga.
> - Ha csak a szélsőérték kell, ne rendezz: a 6.2 tétele egyetlen bejárással megadja.
> - A beépített rendezés nem ígéri, hogy az egyforma értékek megtartják az eredeti sorrendjüket (holtverseny).
>
> Hogy mi történik egy rendezés belsejében, azt a 7.4 és a 7.5 feladatban saját rendezéssel nézed meg.
>
> Bővebben: [List&lt;T&gt;.Sort](https://learn.microsoft.com/dotnet/api/system.collections.generic.list-1.sort), [Array.Sort](https://learn.microsoft.com/dotnet/api/system.array.sort)

**Működés:**

1. A nevek és az idők két tömbben (a fenti adatok).
2. Másold az időket listába, rendezd, írd ki; a dobogó az első három elem, a medián a 4. és az 5. átlaga.
3. Fordítsd meg a listát, és írd ki újra.
4. Az eredménylistához másold le mindkét tömböt, és rendezd őket együtt: `Array.Sort(resultTimes, resultNames)`.
5. A címsor cián, az első három sor sárga (`WriteLineColored`, 5.1). Az időt perc:másodperc alakban írd ki (`time / 60` és `time % 60`, a másodperc két számjegyen: `:00`).

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A fenti adatok | a minta kimenet |
| A mediánnál `/ 2.0` helyett `/ 2` | `Medián: 747 mp`: egész osztás |
| `Array.Sort(resultTimes, resultNames)` helyett csak `Array.Sort(resultTimes)` | az idők rendezettek, de a nevek az eredeti sorrendben maradnak: az első sorban `Kovács Lili 11:38` áll, pedig az ő ideje 12:42 |
| A rendezés után kiírod az eredeti `times` tömböt | változatlan: a rendezés a másolatokon történt |
| A másolat helyett `int[] resultTimes = times;` | az eredeti `times` is rendezett lesz: a két változó ugyanarra a tömbre mutat (3.5) |

**Továbbfejlesztési lehetőségek:**

- Kérj be egy nevet, és írd ki a versenyző helyezését és idejét (keresés a rendezett névtömbben, 6.3); ha nincs ilyen versenyző, azt írd ki.
- Írd ki mindenki mellé, mennyivel maradt le az elsőtől (`+0:17`).
- Holtversenynél (azonos idő) a versenyzők ugyanazt a helyezést kapják: `2.`, `2.`, `4.`.

---

## 6.9 Kockadobás-statisztika

**Cél:** a program 120 kockadobást szimulál (2026-os maggal), kiírja a dobásokat egy sorban, majd a gyakoriságukat, és válaszol: van-e olyan szám, amely pontosan az összes dobás hatodában jött ki; melyik jött ki a legtöbbször és melyik a legkevesebbszer; minden számot legalább 10-szer dobott-e; volt-e két egymás utáni egyforma dobás, és ha igen, hol először.

**Minta kimenet** (a dobássor rövidítve):

```text
126661564362341241451635245115111514212264241642165612626 … 6546316234133245466

1:  23 db
2:  23 db
3:  12 db
4:  18 db
5:  18 db
6:  26 db
Egyik szám sem jött ki pontosan 20 alkalommal.
Legtöbbször: 6 (26 db), legkevesebbszer: 3 (12 db)
Minden számot legalább 10-szer dobott: igen
Az első ismétlődés: 3–4. dobás (6).
```

Ez a fejezet záró feladata: az eddigi tételek egy adatsoron. Mielőtt kódolsz, írd fel minden kérdés mellé, melyik tétel kell hozzá.

**Működés:**

1. Töltsd fel a dobások tömbjét (`random.Next(1, 7)`), és írd ki elválasztó nélkül (`string.Join("", rolls)`).
2. Írj `int[] Frequencies(int[] rolls)` metódust (6.6), amely a 7 elemű gyakoriságtömböt adja vissza, és írd ki a gyakoriságot.
3. Keresés: van-e olyan szám, amelynek a darabszáma `RollCount / 6`.
4. Maximum és minimum a gyakoriságtömbön (1-től 6-ig).
5. „Mind”: minden darabszám legalább 10.
6. Keresés szomszédokkal: az első `i`, ahol `rolls[i] == rolls[i - 1]`.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A 2026-os maggal | a minta kimenet |
| A gyakoriságok összege | 120 (ha nem, rossz a feltöltés vagy a számlálás) |
| `random.Next(1, 6)` | a 6-os gyakorisága 0: legkevesebbszer a 6 jön ki, és nem mind legalább 10 |
| Más maggal (pl. `new Random(7)`) | más eredmény, de a gyakoriságok összege most is 120 |

**Továbbfejlesztési lehetőségek:**

- Melyik a leghosszabb sorozat, amelyben ugyanaz a szám jött ki egymás után? (Megszámlálás és szélsőérték egyszerre.)
- Szimulálj két kockát, és számold meg az összegek gyakoriságát (2–12).

---

## Összefoglalás

| Tétel | A kérdés | Kezdőérték | A ciklusban | Eredmény |
|---|---|---|---|---|
| összegzés | Mennyi összesen? | `sum = 0` | `sum += x` | `sum`; átlag: `(double)sum / db` |
| megszámlálás | Hány ilyen van? | `count = 0` | ha feltétel: `count++` | `count` |
| szélsőérték | Melyik a legnagyobb? | `maxIndex = 0` | ha `a[i] > a[maxIndex]`: `maxIndex = i` | hely és érték |
| keresés | Van-e, és hol? | `i = 0` | `while (i < n && nem ilyen)`: `i++` | ha `i < n`: a hely `i`; különben nincs |
| eldöntés | Van-e ilyen? | `i = 0` | ugyanaz, mint a keresés | `i < n` |
| „mind” | Mind ilyen? | `i = 0` | `while (i < n && ilyen)`: `i++` | `i == n` |
| kiválasztás | Hol van? (biztosan van) | `i = 0` | `while (nem ilyen)`: `i++` | `i` |
| kiválogatás | Melyek azok? | üres lista | ha feltétel: `Add` | új lista |
| másolás | Mindegyik átalakítva | üres lista | `Add(átalakítás)` | új lista |
| gyakoriság tömbbel | Melyikből hány? (kis egész számok) | `new int[max + 1]` | `freq[x]++` | tömb |
| gyakoriság szótárral | Melyikből hány? (szavak, nevek) | üres szótár | ha van ilyen kulcs: `counts[x]++`, különben `counts[x] = 1` | szótár |

- A tételek **egymásba építhetők**: feltételes összegzés (csak a nagykorúak), feltételes szélsőérték (csak a csúcsok között, −1 = még nincs), szélsőérték a gyakoriságtömbön (módusz).
- **Üres adatsor:** átlag, szélsőérték és kiválasztás előtt nézd meg, van-e egyáltalán elem.
- A keresés, az eldöntés és a „mind” ciklusa megáll, amint megvan a válasz; a ciklus után az index megmondja, miért állt meg.
- Ismételhető véletlen teszteléshez: `new Random(2026)`. Rendezés: `Sort`, `Reverse`, `Array.Sort`.

A fejezet mintái egy programban:

```csharp
#nullable disable
int[] points = [12, 18, 7, 20, 15, 9];

int sum = 0;                                    // összegzés: 0-ról indul
int passed = 0;                                 // megszámlálás: 0-ról indul
int maxIndex = 0;                               // szélsőérték: az első elem
foreach (int p in points)
{
    sum += p;
    if (p >= 10)
    {
        passed++;
    }
}
for (int i = 1; i < points.Length; i++)
{
    if (points[i] > points[maxIndex])
    {
        maxIndex = i;
    }
}
Console.WriteLine($"Összeg: {sum}, megfelelt: {passed}, legjobb: {points[maxIndex]} ({maxIndex + 1}. dolgozat)");

int full = 0;                                   // eldöntés: megáll az első 20 pontosnál vagy a végén
while (full < points.Length && points[full] != 20)
{
    full++;
}
bool hasFull = full < points.Length;            // a vége előtt állt meg?
int firstFail = 0;                              // keresés: megáll az első 10 pont alattinál vagy a végén
while (firstFail < points.Length && points[firstFail] >= 10)
{
    firstFail++;
}
Console.WriteLine($"Van teljes pontszám: {hasFull}; első bukás: {(firstFail == points.Length ? "nincs" : firstFail + 1 + ". dolgozat")}");

List<int> good = [];                            // kiválogatás: üres lista
foreach (int p in points)
{
    if (p >= 15)
    {
        good.Add(p);
    }
}
good.Sort();                                    // rendezés
Console.WriteLine($"Legalább 15 pont, növekvő sorrendben: {string.Join(", ", good)}");

string[] groups = ["A", "B", "A", "C", "A", "B"];
Dictionary<string, int> headcount = [];         // gyakoriság szótárral: kulcs a csoport, érték a létszám
foreach (string g in groups)
{
    if (headcount.ContainsKey(g))
    {
        headcount[g]++;                         // volt már ilyen kulcs
    }
    else
    {
        headcount[g] = 1;                       // új kulcs
    }
}
Console.WriteLine($"Csoportok: {headcount.Count}, az A csoport létszáma: {headcount["A"]}");
```

A program kimenete:

```text
Összeg: 81, megfelelt: 4, legjobb: 20 (4. dolgozat)
Van teljes pontszám: True; első bukás: 3. dolgozat
Legalább 15 pont, növekvő sorrendben: 15, 18, 20
Csoportok: 3, az A csoport létszáma: 3
```

## Mit ír ki?

Előbb gondold végig papíron, utána futtasd le.

**1.**

```csharp
int[] a = [3, 8, 2, 8, 5];
int count = 0;
int sum = 0;
int maxIndex = 0;
for (int i = 0; i < a.Length; i++)
{
    if (a[i] % 2 == 0)
    {
        count++;
    }
    sum += a[i];
    if (a[i] > a[maxIndex])
    {
        maxIndex = i;
    }
}
Console.WriteLine($"A: {count}");
Console.WriteLine($"B: {sum}");
Console.WriteLine($"C: {maxIndex}");
int lastMax = 0;
for (int i = 0; i < a.Length; i++)
{
    if (a[i] >= a[lastMax])
    {
        lastMax = i;
    }
}
Console.WriteLine($"D: {lastMax}");
```

**2.**

```csharp
int[] b = [4, 7, 1, 9, 6];
int odd = 0;
while (odd < b.Length && b[odd] % 2 == 0)
{
    odd++;
}
int over9 = 0;
while (over9 < b.Length && b[over9] <= 9)
{
    over9++;
}
int under1 = 0;
while (under1 < b.Length && b[under1] >= 1)
{
    under1++;
}
int k = 0;
while (b[k] < 5)
{
    k++;
}
Console.WriteLine($"A: {odd < b.Length} {odd}");
Console.WriteLine($"B: {over9 < b.Length} {over9}");
Console.WriteLine($"C: {under1 == b.Length}");
Console.WriteLine($"D: {k}");
```

A 2. blokk négy ciklusa közül melyik keresés, melyik eldöntés, melyik „mind”, és melyik kiválasztás? Mit kérdez mindegyik?

**3.**

```csharp
List<int> c = [5, 12, 7, 3, 10];
List<int> big = [];
foreach (int x in c)
{
    if (x > 6)
    {
        big.Add(x);
    }
}
big.Sort();
big.Reverse();
Console.WriteLine($"A: {string.Join(" ", big)}");
Console.WriteLine($"B: {c[0]} {c.Count}");
int[] f = new int[4];
foreach (int x in c)
{
    f[x % 4]++;
}
Console.WriteLine($"C: {string.Join(" ", f)}");
```

**4.**

```csharp
string[] colors = ["kék", "zöld", "kék", "piros", "kék", "zöld"];
Dictionary<string, int> counts = [];
foreach (string color in colors)
{
    if (counts.ContainsKey(color))
    {
        counts[color]++;
    }
    else
    {
        counts[color] = 1;
    }
}
Console.WriteLine($"A: {counts.Count}");
Console.WriteLine($"B: {counts["kék"]}");
Console.WriteLine($"C: {counts["piros"] + counts["zöld"]}");
Console.WriteLine($"D: {counts.ContainsKey("sárga")}");
```

## Kapott program: téli hőmérsékletek

A `ch06-winter-temperatures.cs` fájl a jegyzet `given-programs` mappájában van. Készíts új projektet, a program szövegét másold a `Program.cs` fájlba, és futtasd le, mielőtt bármit átírsz.

```csharp
// Kapott program a 6. fejezethez: téli hőmérsékletek.
#nullable disable
int[] temperatures = [-3, -7, -1, -12, -5, -2, -8];

int sum = 0;
for (int i = 0; i < temperatures.Length; i++)
{
    sum += temperatures[i];
}
Console.WriteLine($"Átlag: {sum / temperatures.Length} °C");

int max = 0;
int maxDay = 0;
for (int i = 1; i < temperatures.Length; i++)
{
    if (temperatures[i] > max)
    {
        max = temperatures[i];
        maxDay = i;
    }
}
Console.WriteLine($"A legmelegebb nap: {maxDay + 1}. nap, {max} °C");

int day = 0;
while (temperatures[day] > -10)
{
    day++;
}
Console.WriteLine($"-10 °C alatt először: {day + 1}. nap");
```

**Előbb értsd meg:**

1. A program szerint a legmelegebb nap 0 °C volt, pedig ilyen mérés nincs. Melyik kezdőérték a hibás, és miért nem vette észre a program a valódi legmelegebb napot?
2. A ciklus 1-től indul. Ez itt hiba, vagy csak a rossz kezdőérték mellett az? (Gondold végig a jó változatot.)
3. Az átlag `-5 °C`. Mennyi a pontos átlag? Melyik irányba kerekít az egész osztás negatív számnál?
4. Melyik tétel az utolsó ciklus? Mi történik, ha a −12 helyére −9 kerül?

**Módosítsd:**

1. Az átlagot egy tizedesjegyre írd ki.
2. A legmelegebb napot a tétel szerinti kezdőértékkel keresd (az első nap indexe), és csak az indexet tárold.
3. Az utolsó kérdést írd át kereséssé: ha egyik nap sem volt −10 °C alatt, a program ezt írja ki.
4. Számold meg, hány napon volt legalább 5 fokos fagy (−5 °C vagy hidegebb).

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Az eredeti program | `Átlag: -5 °C`, `1. nap, 0 °C`, `4. nap` |
| Az eredeti program, a −12 helyén −9 | a két első sor után `IndexOutOfRangeException` |
| A módosított program | `Átlag: -5,4 °C`, `A legmelegebb nap: 3. nap, -1 °C`, `-10 °C alatt először: 4. nap`, `Legalább 5 fokos fagy: 4 nap` |
| A módosított program, a −12 helyén −9 | `Átlag: -5,0 °C`, `Egyik nap sem volt -10 °C alatt.` |

## Gyakorló feladatok

1. **Kétjegyű számok, folytatás.** A 6.1 számain: mi a legnagyobb szám, és hányszor szerepel? Mi a legkisebb, és hányszor szerepel? Mi a legnagyobb 0-ra végződő szám (feltételes maximum)? Van-e a számok között a 15-nek többszöröse, és ha igen, melyik az első?
2. **Lépésszámláló.** Egy hónap (30 nap) napi lépésszámai egy tömbben vannak: 2000 és 15 000 közötti véletlen számok, 2026-os maggal. Mennyi az összes és az átlagos lépésszám? Hány napon volt meg a 10 000 lépés? Melyik napon volt a legtöbb, és melyiken a legkevesebb? Volt-e olyan nap, amikor 3000 lépés sem jött össze? Hányadik napon érte el először a 12 000-et? Írd minden kérdés fölé megjegyzésben a tétel nevét.
3. **Ingadozás.** Egy hét napi középhőmérséklete a programban van. Melyik két egymást követő nap között volt a legnagyobb a változás, és mennyi (`Math.Abs`)?
4. **Leghosszabb növekvő szakasz.** Egy 20 elemű véletlen számsorban keresd meg a leghosszabb, szigorúan növekvő, egymás utáni elemekből álló szakaszt. Írd ki a kezdetét és a hosszát.
5. **Prímek kiválogatása.** Tölts fel egy 50 elemű tömböt 1 és 200 közötti véletlen számokkal, és válogasd ki a prímeket egy listába az 5.6 `IsPrime` metódusával. Van-e köztük 100-nál nagyobb?
6. **Kiválasztás vagy keresés?** Egy tömbben 20 véletlen szám van 1 és 100 között. Keresd meg az első 7-tel osztható számot (keresés), majd az első olyat, amely nagyobb a tömb legkisebb eleménél (kiválasztás). Miért biztos, hogy a másodiknál van találat? Biztos-e?
7. **Magánhangzóval kezdődik.** Kérj be szavakat üres sorig. Hány szó kezdődik magánhangzóval? Van-e köztük palindrom (4. fejezet, 7. gyakorló feladat)? Válogasd ki a 3 betűnél rövidebb szavakat. Végül számold meg szótárral, melyik szó hányszor szerepelt, és írd ki azokat, amelyeket többször is beírtak.
8. **Betűgyakoriság.** Kérj be egy angol nyelvű mondatot, és számold meg a betűk gyakoriságát egy 26 elemű tömbben (az index: `c - 'a'`, kisbetűsítve; ami nem `a`–`z`, kimarad). Írd ki a leggyakoribb betűt, és az összes előforduló betűt a darabszámával.
9. **Rendezett-e?** Írj `bool IsSorted(int[] numbers)` metódust, amely eldönti, hogy a tömb növekvő sorrendben van-e (a „mind” tétel szomszédos elemekre: nincs olyan hely, ahol egy elem kisebb az előzőnél). Ha a tömb nincs rendezve, a főprogram írja ki az első helyet, ahol a sorrend megtörik. Próbáld ki egy véletlen tömbön rendezés előtt és után, és egy egyelemű tömbön is.
10. **Keresd meg!** A tömbökre is van beépített keresés. Nyisd meg az [Array osztály](https://learn.microsoft.com/dotnet/api/system.array) leírását, és keresd meg azt a metódust, amelyik megadja egy érték **első** előfordulásának indexét egy tömbben, és a párját, amelyik az **utolsóét**. Mit adnak vissza, ha az érték nincs a tömbben? Válaszold meg velük a 6.3 ranglistáján: hányadik helyen áll az első és az utolsó 8 éves, és van-e 81 éves? Vesd össze az eredményt a saját ciklusodéval. Miért nem jók ezek a metódusok a „van-e 14 év alatti” kérdésre?

> **Vizsgaszemmel.**
>
> - **Ismerd fel a tételt:** a konzolos vizsgafeladat kérdései jellemzően egy-egy tételre vezethetők vissza („hány”, „mennyi összesen”, „melyik a legnagyobb”, „volt-e”, „melyik az első”, „írja ki azokat”). Írd a kérdés mellé a tétel nevét, mielőtt kódolsz.
> - **A „nincs ilyen” eset:** ha a feladat azt írja, „ha nincs ilyen, írja ki, hogy …”, az keresés, nem kiválasztás. Ha a ciklus után nem vizsgálod meg, volt-e találat, a program rossz eredményt ad vagy leáll.
> - **Szélsőérték kezdőértéke:** az első elem, nem 0. A 0 negatív adatnál (hőmérséklet, eltérés) hibás eredményt ad.
> - **Holtverseny:** ha a feladat nem mondja meg, melyiket kell kiírni, jellemzően az első is jó; ha azt mondja, „az összeset”, akkor előbb a szélsőérték, utána kiválogatás.
> - A LINQ-os megoldás (12–16. fejezet) ugyanezeket a tételeket írja le rövidebben; a gondolkodás ugyanaz.

<!-- pdf-page-break -->

# 07 – Programozási tételek 2.: több sorozat, rendezés; ugróutasítások

| | |
|---|---|
| **Témakör** | szétválogatás; metszet, unió és különbség ciklussal; összefuttatás (két rendezett sorozatból egy); buborékrendezés korai megállással; minimumkiválasztásos rendezés; összehasonlítások és cserék száma, stabil rendezés; a strukturált programozás tétele (Böhm–Jacopini); ugróutasítások: `break`, `continue`, korai `return`, őrfeltétel, végtelen ciklus kijárattal; a `goto` említése |
| **Előfeltétel** | 06. fejezet: a tételek, megálló ciklus (6.3), szélsőérték (6.2), kiválogatás (6.5), beépített rendezés (6.8); 05. fejezet: metódusok, tuple (5.4), csere és tömb mint paraméter (5.5), lista mint visszatérési érték (5.6); 03. fejezet: lista, `Contains` (3.2), másolat (3.5) |
| **Törzsfeladatok** | 7.1, 7.2, 7.3, 7.4, 7.6, 7.7 |
| **Becsült idő** | kb. 10 tanóra |

A 06. fejezet tételei egyetlen sorozatról szóltak: egy tömbből vagy listából lett egy szám, egy válasz vagy egy új lista. Ebben a fejezetben két dolog jön hozzá. Az első: tételek, amelyek **több sorozattal** dolgoznak. Egy sorozatból kettő lesz (szétválogatás), kettőből egy (metszet, unió, különbség, összefuttatás). A második: a **rendezés** belülről. A 6.8-ban a beépített `Sort` rendezett helyetted; most két rendezést saját kezűleg megírsz, és megszámolod, mennyi munkával járnak.

A fejezet végén, a 7.7 feladatban lezárul egy szakasz. Eddig minden ciklusnak egy kijárata volt (a feltétele), és minden metódusnak egy `return` utasítása (a végén). A 7.7 megmutatja, miért volt ez így, mit mond erről a strukturált programozás tétele, és bemutatja az **ugróutasításokat** (`break`, `continue`, korai `return`), amelyekkel ugyanezek a tételek sokszor rövidebben írhatók le. Onnantól a jegyzet is használja őket.

**Olvasnivaló a fejezethez** (csharptutorial.hu, *Helló C#! Helló Világ!*): [Buborékos rendezés](https://csharptutorial.hu/docs/hellovilag-hellocsharp/7-algoritmusok/buborekos-rendezes/), [Minimum kiválasztásos rendezés](https://csharptutorial.hu/docs/hellovilag-hellocsharp/7-algoritmusok/minimum-kivalasztasos-rendezes/).

---

## 7.1 Ki ír pótdolgozatot?

**Cél:** egy 12 fős csoport dolgozatát 40 pontból pontozták; a nevek és a pontszámok két tömbben vannak. A dolgozat 16 ponttól megfelelt; aki ennél kevesebbet ért el, pótdolgozatot ír. A program két csoportra bontja a névsort, mindkettőt kiírja a pontszámokkal, ellenőrzi, hogy senki sem maradt ki, és megadja a két csoport átlagát.

Az adatok:

```csharp
string[] names = ["Balogh Emma", "Csonka Dávid", "Dudás Lilla", "Farkas Noel", "Gergely Hanna", "Halász Milán",
    "Illés Zoé", "Jakab Botond", "Kardos Luca", "Lakatos Áron", "Major Flóra", "Nyári Zalán"];
int[] points = [31, 12, 27, 16, 38, 9, 22, 15, 40, 19, 7, 25];
```

**Minta kimenet:**

<!-- színek: 1:1-17 zöld; 10:1-24 piros -->
```text
Megfelelt (8 fő):
  Balogh Emma    31
  Dudás Lilla    27
  Farkas Noel    16
  Gergely Hanna  38
  Illés Zoé      22
  Kardos Luca    40
  Lakatos Áron   19
  Nyári Zalán    25
Pótdolgozatot ír (4 fő):
  Csonka Dávid   12
  Halász Milán    9
  Jakab Botond   15
  Major Flóra     7
Ellenőrzés: 8 + 4 = 12
A megfeleltek átlaga: 27,2 pont
A pótdolgozatot írók átlaga: 10,8 pont
```

A „Megfelelt” címsor zöld, a „Pótdolgozatot ír” címsor piros.

> **Új elem: szétválogatás**
>
> ```csharp
> List<int> passed = [];                       // a megfeleltek indexei
> List<int> retake = [];                       // a pótdolgozatot írók indexei
> for (int i = 0; i < points.Length; i++)
> {
>     if (points[i] >= PassLimit)
>     {
>         passed.Add(i);
>     }
>     else
>     {
>         retake.Add(i);
>     }
> }
> ```
>
> - A **szétválogatás** (partition) a kiválogatás (6.5) testvére. A kiválogatás egy listát épít azokból az elemekből, amelyekre igaz a feltétel; a szétválogatás kettőt: az egyikbe az kerül, amire igaz, a másikba az, amire nem.
> - Egy bejárás, egy `if`–`else`: minden elem **pontosan az egyik** listába kerül. Ezért a két lista elemszámának összege mindig az eredeti elemszám. Ez jó ellenőrzés: írd is ki.
> - Miért nem két kiválogatás (előbb a `>= 16`, aztán a `< 16`)? Mert akkor két feltételt kell egyeztetned, és egy elírásnál (`> 16` és `< 16`) valaki kimarad, vagy mindkét listába bekerül. Az `else` ág ezt kizárja.
> - A listákba itt az elemek **indexe** kerül, nem a pontszám: az indexszel a név és a pont is elérhető (`names[i]`, `points[i]`). Ha csak egyetlen adat kell, mehet a listába maga az érték.
> - Kettőnél több csoport: `if`–`else if`–`else` lánc, csoportonként egy lista; az utolsó `else` fogja fel a maradékot.

**Működés:**

1. Konstans: a megfelelés határa (16). A nevek és a pontok két tömbben.
2. Szétválogatás egy ciklusban, két indexlistába.
3. Írd ki a két csoportot: a címsorban a létszám (zöld és piros: `WriteLineColored`, 5.1), alatta a nevek és a pontok (a név 14 karakteren balra, a pont 2 karakteren jobbra igazítva).
4. Ellenőrző sor: a két létszám és az összegük.
5. Írj `void PrintAverage(string label, List<int> indexes, int[] points)` metódust, amely egy csoport átlagát írja ki egy tizedesre; ha a csoport üres, ezt írja ki: `nincs ilyen tanuló`. Hívd meg mindkét csoportra.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A fenti adatok | a minta kimenet: `8 + 4 = 12` |
| A szétválogatás helyett két kiválogatást írsz, `> 16` és `< 16` feltétellel | `7 + 4 = 11`: Farkas Noel (16 pont) egyik listába sem került be. Az ellenőrző sor rögtön megmutatja |
| A határ 5 pont (`PassLimit = 5`) | `Megfelelt (12 fő)`, `Pótdolgozatot ír (0 fő)`, `12 + 0 = 12`; a második átlag helyén: `nincs ilyen tanuló` |
| A határ 5 pont, és a `PrintAverage` metódusból kiveszed az üres csoport vizsgálatát | `A pótdolgozatot írók átlaga: NaN pont`: a 0,0 osztva 0-val nem szám (not a number). Hibaüzenet nincs, ezért kell az üres esetet külön kezelni |

**Továbbfejlesztési lehetőségek:**

- Három csoport: 32 ponttól „kiváló”, 16 ponttól „megfelelt”, alatta „pótdolgozatot ír” (három lista, `if`–`else if`–`else`). Az ellenőrző sor ekkor `2 + 6 + 4 = 12`.
- Mindkét csoportot pontszám szerint növekvő sorrendben írd ki. Ehhez nem kell a csoportokat rendezni: rendezd a két tömböt együtt a szétválogatás **előtt** (`Array.Sort(points, names)`, 6.8). A szétválogatás megtartja az elemek egymás közti sorrendjét, így mindkét csoport rendezett lesz.
- A határt a program kérje be (`ReadInt`, 5.1).

---

## 7.2 Szakkörök

**Cél:** két szakkör névsora két listában van. A program kiírja, kik járnak mindkét szakkörre, kik járnak legalább az egyikre (mindenki egyszer szerepel), kik járnak csak robotikára, és kik csak sakkra. A végén ellenőrzi a létszámokat.

Az adatok:

```csharp
List<string> robotics = ["Anna", "Bence", "Csilla", "Dani", "Emese", "Feri", "Gréta"];
List<string> chess = ["Bence", "Hanna", "Dani", "Imre", "Gréta", "Janka"];
```

**Minta kimenet:**

<!-- színek: 7:1-36 zöld -->
```text
Robotika (7): Anna, Bence, Csilla, Dani, Emese, Feri, Gréta
Sakk (6): Bence, Hanna, Dani, Imre, Gréta, Janka
Mindkettőre jár (3): Bence, Dani, Gréta
Legalább az egyikre jár (10): Anna, Bence, Csilla, Dani, Emese, Feri, Gréta, Hanna, Imre, Janka
Csak robotikára jár (4): Anna, Csilla, Emese, Feri
Csak sakkra jár (3): Hanna, Imre, Janka
Ellenőrzés: 7 + 6 − 3 = 10, rendben.
```

Az ellenőrző sor zöld, ha a létszámok stimmelnek, és piros, ha nem.

> **Új elem: metszet, unió, különbség**
>
> <!-- pdf-breakable -->
> ![A két szakkör névsora két halmaz. A metszet a közös rész, az unió a kettő együtt, a különbség az egyik a másik nélkül.](img/fig-07-sets.svg)
>
> ```csharp
> static List<string> Intersection(List<string> first, List<string> second)
> {
>     List<string> result = [];
>     foreach (string item in first)
>     {
>         if (second.Contains(item))               // eldöntés: benne van a másikban is?
>         {
>             result.Add(item);
>         }
>     }
>     return result;
> }
> ```
>
> - **Metszet** (intersection): ami mindkét sorozatban benne van. Kiválogatás (6.5) az elsőből, a feltétele egy eldöntés (6.3) a másodikon: „benne van-e?”. Az eldöntést itt a lista `Contains` metódusa (3.2) végzi; belül ugyanaz a megálló ciklus fut, amelyet a 6.3-ban megírtál.
> - **Különbség** (difference): ami az elsőben benne van, a másodikban nincs. Ugyanez a ciklus, tagadott feltétellel: `!second.Contains(item)`. Itt számít a sorrend: a „csak robotika” és a „csak sakk” két külön hívás, felcserélt argumentumokkal.
> - **Unió** (union): ami legalább az egyikben benne van, de minden elem csak egyszer. Az eredmény az első lista másolatával indul (`[.. first]`, 3.5), és a másodikból csak az kerül hozzá, ami még nincs benne: `if (!result.Contains(item))`.
> - Ezek a tételek **halmazként** kezelik a sorozatot: azt feltételezik, hogy egy listán belül nincs ismétlődés (lásd az 5. gyakorló feladatot).
> - Ellenőrzés: az unió elemszáma a két lista elemszámának összege, mínusz a metszet elemszáma (az összeg a közös elemeket kétszer számolja).
> - Mennyi munka ez? Minden `Contains` egy keresés a másik listában. Egy 7 és egy 6 elemű listánál ez észrevehetetlen; két 10 000 elemű listánál már akár 100 millió összehasonlítás. Nagy adatra erre külön adatszerkezet való (halmaz, 28. fejezet); a LINQ kész metódusokat is ad ugyanerre (15.1).

**Működés:**

1. A két névsor két listában.
2. Írd meg a három metódust: `Intersection`, `Union`, `Difference`. Mindegyik két listát kap, és új listát ad vissza (5.6). Írd föléjük megjegyzésben, mit adnak vissza (5.7).
3. A főprogram négy hívással állítja elő a négy listát (a különbséget kétszer, felcserélt argumentumokkal), és kiírja őket a létszámmal együtt.
4. Az ellenőrző sor: ha a két létszám összege mínusz a közös létszám megegyezik az unió létszámával, zöld sor `rendben.` végződéssel, különben piros sor `ez hibás!` végződéssel.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A fenti adatok | a minta kimenet: 3 közös név, 10 név összesen, 4 és 3 „csak” |
| A sakk névsorában `"Bence"` helyett `"bence"` | `Mindkettőre jár (2): Dani, Gréta`; az összes név 11, köztük `Bence` és `bence` is: a `Contains` megkülönbözteti a kis- és nagybetűt |
| Az `Union` metódusból kiveszed a `Contains` vizsgálatot | `Legalább az egyikre jár (13)`: Bence, Dani és Gréta kétszer szerepel; az ellenőrző sor piros: `7 + 6 − 3 = 13, ez hibás!` |
| A „csak robotika” hívásában felcseréled a két argumentumot | a „Csak robotikára jár” sorban a csak sakkra járók állnak (3 név): a különbségnél számít a sorrend |
| A sakk névsora üres (`List<string> chess = [];`) | a metszet üres, az unió és a „csak robotika” a teljes robotikanévsor; `7 + 0 − 0 = 7, rendben.` |

**Továbbfejlesztési lehetőségek:**

- Kik járnak **pontosan az egyik** szakkörre? (A két különbség együtt; a létszámuk az unió és a metszet létszámának különbsége.)
- Van egy harmadik szakkör is (rajz). Kik járnak mindháromra? A metszet eredménye is lista, tehát újra átadható: `Intersection(Intersection(robotics, chess), drawing)`.
- Kérj be egy nevet, és írd ki, melyik szakkörre jár: mindkettőre, csak az egyikre (melyikre?), vagy egyikre sem.

---

## 7.3 Közös menetrend

**Cél:** két buszvonal (A és B) ugyanabból a megállóból indul. A reggeli indulásaik időrendben, percben megadva (éjféltől számolva) két tömbben vannak. A program kiírja a két vonal indulásait óra:perc alakban, majd a megálló közös menetrendjét: az összes indulást időrendben, a vonal betűjével. Megadja, hány összehasonlítással készült el a közös lista, és mikor kell a leghosszabb ideig várni a következő buszra.

Az adatok:

```csharp
int[] lineA = [425, 445, 465, 485, 505];               // indulások percben, éjféltől számolva
int[] lineB = [430, 440, 460, 465, 480, 510, 530];
```

**Minta kimenet:**

<!-- színek: 3:1-16 cián; 17:1-44 sárga -->
```text
A vonal: 7:05 7:25 7:45 8:05 8:25
B vonal: 7:10 7:20 7:40 7:45 8:00 8:30 8:50
Közös menetrend:
  7:05 A
  7:10 B
  7:20 B
  7:25 A
  7:40 B
  7:45 A
  7:45 B
  8:00 B
  8:05 A
  8:25 A
  8:30 B
  8:50 B
Összehasonlítások száma: 10
A leghosszabb várakozás: 20 perc (8:05 után)
```

A „Közös menetrend:” címsor cián, az utolsó sor sárga.

> **Új elem: összefuttatás**
>
> <!-- pdf-breakable -->
> ![Összefuttatás menet közben. Mindkét sorozatnak saját indexe van; a két mutatott elem közül a kisebb kerül át a közös listába, és csak annak az indexe lép tovább.](img/fig-07-merge.svg)
>
> ```csharp
> int a = 0;                                             // hol tartok az A vonalban
> int b = 0;                                             // hol tartok a B vonalban
> while (a < lineA.Length && b < lineB.Length)           // amíg mindkét listában van elem
> {
>     if (lineA[a] <= lineB[b])
>     {
>         times.Add(lineA[a]);
>         a++;
>     }
>     else
>     {
>         times.Add(lineB[b]);
>         b++;
>     }
> }
> ```
>
> Amikor az egyik sorozat elfogyott, a másik maradéka következik:
>
> ```csharp
> while (a < lineA.Length)                               // ami az A vonalból maradt
> {
>     times.Add(lineA[a]);
>     a++;
> }
> while (b < lineB.Length)                               // ami a B vonalból maradt
> {
>     times.Add(lineB[b]);
>     b++;
> }
> ```
>
> - **Összefuttatás** (más néven összefésülés, merge): két **rendezett** sorozatból egy rendezett sorozat, egyetlen bejárással. Két index halad, mindkettő csak előre: mindig a két mutatott elem közül a kisebb megy át, és csak az ő indexe lép.
> - Az első ciklus addig megy, amíg **mindkét** sorozatban van még elem. Amikor az egyik elfogy, a másik maradéka már rendezett, és minden eleme legalább akkora, mint az eddigiek: a két maradékmásoló ciklus egyszerűen átteszi. A kettő közül legfeljebb az egyik fut le; a másik feltétele rögtön hamis.
> - Az `<=` dönti el, mi történik egyenlőségnél: itt az A vonal busza kerül előre.
> - Miért nem „összeöntöm a kettőt, és `Sort`”? Úgy is jó az eredmény, de a rendezés nem használja ki, hogy a két rész már rendezett. Az összefuttatás legfeljebb *n* + *m* − 1 összehasonlítással végez (itt 5 + 7 − 1 = 11; a mintában 10 kellett). Ha az adatok eleve rendezve érkeznek (menetrend, eredménylista, naplófájl), ez a természetes megoldás.
> - Ha a két sorozat halmaz, és a közös elem csak egyszer kell (rendezett unió), az egyenlőség külön ágat kap: az elem egyszer kerül át, és mindkét index lép (7. gyakorló feladat).
> - A bemenet rendezettsége **előfeltétel**: ha valamelyik sorozat nincs rendezve, az eredmény sem lesz az, és a program nem szól.

**Működés:**

1. Írj `string Clock(int minutes)` egysoros metódust (5.2), amely a percekből óra:perc szöveget készít (`7:05`; a perc két számjegyen: `:00`), és `string Timetable(int[] departures)` metódust, amely egy vonal indulásait egy sorba fűzi. Írd ki velük a két vonalat.
2. A közös menetrend két párhuzamos listába kerül: `times` (az indulás perce) és `lines` (a vonal betűje, `List<char>`). Amikor egy indulást átteszel, a betűjét is add hozzá a másik listához.
3. Az összefuttatás három ciklusa; az elsőben számold az összehasonlításokat.
4. Írd ki a közös menetrendet (a címsor cián) és az összehasonlítások számát.
5. A leghosszabb várakozás két szomszédos indulás különbségének maximuma (szomszédos elemek: 6.4). Írd ki sárgával, hány perc, és melyik indulás után.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A fenti adatok | a minta kimenet: 12 indulás, 10 összehasonlítás |
| Az `<=` helyett `<` | a két 7:45-ös indulás sorrendje megfordul: előbb a B, utána az A |
| Elhagyod a két maradékmásoló ciklust | a menetrend 10 indulásból áll, a 8:30 és a 8:50 hiányzik: amikor az A vonal elfogyott, a B-ben még két indulás volt |
| Az A vonal első két indulását felcseréled (`[445, 425, …]`) | a közös menetrend nincs időrendben (`7:10 7:20 7:25 7:05 7:40 …`), hibaüzenet nélkül |
| A B vonal üres (`int[] lineB = [];`) | a menetrend az A vonal öt indulása, 0 összehasonlítással: az első ciklus egyszer sem fut le, mindent a maradékmásolás végez el |
| A leghosszabb várakozásnál `>` helyett `>=` | `20 perc (8:30 után)`: két 20 perces szünet van, és így az utolsót kapod, nem az elsőt |

**Továbbfejlesztési lehetőségek:**

- Írd meg az összefuttatást metódusként: `List<int> Merge(List<int> first, List<int> second)`. Ezzel három vonal is összefuttatható: előbb az A és a B, aztán az eredmény és a C.
- Ha két busz ugyanabban a percben indul, a menetrend egy sorba írja őket: `7:45 A, B`.
- Kérj be egy időpontot (óra, perc), és írd ki a következő indulást (keresés a közös menetrendben: az első olyan indulás, amely nem korábbi a megadott időnél). Ha aznap reggel már nincs több busz, azt írd ki.

> **Háttér: összefuttatás lyukkártyákkal és Neumann János rendezése**
>
> Az összefuttatás régebbi, mint a számítógép. A 20. század első felében az adatokat lyukkártyán tárolták; a módszer Herman Hollerith nevéhez fűződik, és az 1890-es amerikai népszámláláshoz készült. Külön gépek szolgáltak arra, hogy két rendezett kártyaköteget egyetlen rendezett köteggé fésüljenek össze. A gép ugyanazt csinálta, amit a 7.3 feladat programja: megnézte a két köteg soron következő lapját, és a kisebbet engedte tovább.
>
> Neumann János 1945-ben erre az ötletre építette az egyik első programot, amelyet tárolt programú számítógépre szántak: egy rendezést. A lényege: ha két rendezett sorozatot gyorsan össze lehet fésülni, akkor egy rendezetlent úgy is rendezhetünk, hogy kettévágjuk, a két felét külön rendezzük, majd összefésüljük. Ez az **összefésülő rendezés** (merge sort).

---

## 7.4 Rendezés közelről

**Cél:** a 6.8 futóversenyének adataiból (nevek és idők két tömbben) a program most saját rendezéssel állítja elő az eredménylistát. A rendezés menetét körönként kiírja, a végén megadja, hány kör, hány összehasonlítás és hány csere kellett.

Az adatok:

```csharp
string[] runners = ["Kovács Lili", "Antal Máté", "Bodnár Zsófi", "Erdős Bence",
    "Dénes Panna", "Fekete Ádám", "Gál Rita", "Hegedűs Ákos"];
int[] times = [762, 715, 801, 715, 698, 845, 733, 770];   // másodperc
```

**Minta kimenet:**

<!-- színek: 7:1-51 sárga; 8:1-14 cián -->
```text
Kiinduló sorrend: 762 715 801 715 698 845 733 770
1. kör: 715 762 715 698 801 733 770 845   (5 csere)
2. kör: 715 715 698 762 733 770 801 845   (4 csere)
3. kör: 715 698 715 733 762 770 801 845   (2 csere)
4. kör: 698 715 715 733 762 770 801 845   (1 csere)
5. kör: 698 715 715 733 762 770 801 845   (0 csere)
Rendezve 5 kör alatt: 25 összehasonlítás, 12 csere.
Eredménylista:
 1. Dénes Panna    11:38
 2. Antal Máté     11:55
 3. Erdős Bence    11:55
 4. Gál Rita       12:13
 5. Kovács Lili    12:42
 6. Hegedűs Ákos   12:50
 7. Bodnár Zsófi   13:21
 8. Fekete Ádám    14:05
```

Az összesítő sor sárga, az „Eredménylista:” címsor cián.

> **Új elem: buborékrendezés**
>
> <!-- pdf-breakable -->
> ![A buborékrendezés első köre öt számon. A szomszédos párok balról jobbra következnek; ha a bal oldali a nagyobb, helyet cserélnek. A kör végére a legnagyobb elem a helyére kerül.](img/fig-07-bubble-pass.svg)
>
> ```csharp
> int end = times.Length - 1;                 // eddig tart a rendezetlen rész
> bool swapped = true;
> while (end > 0 && swapped)                  // megáll, ha egy körben nem volt csere
> {
>     swapped = false;
>     for (int i = 0; i < end; i++)           // egy kör: szomszédos párok
>     {
>         if (times[i] > times[i + 1])
>         {
>             (times[i], times[i + 1]) = (times[i + 1], times[i]);
>             (runners[i], runners[i + 1]) = (runners[i + 1], runners[i]);
>             swapped = true;
>         }
>     }
>     end--;                                  // a kör legnagyobb eleme a helyére került
> }
> ```
>
> - A **buborékrendezés** (bubble sort) szomszédos elemeket hasonlít össze, és megcseréli őket, ha rossz sorrendben állnak (csere: 5.5). Egy **kör** végigmegy a rendezetlen részen; közben a legnagyobb elem lépésről lépésre a végére vándorol, ahogy a buborék száll fel a vízben.
> - Minden kör után eggyel rövidebb a rendezetlen rész (`end--`): a tömb végén már a helyükön állnak a legnagyobb elemek.
> - **Korai megállás:** ha egy körben egyetlen csere sem volt, minden szomszédos pár jó sorrendben áll, vagyis a tömb rendezett (ez a 6. fejezet 9. gyakorló feladatának kérdése). Ezt figyeli a `swapped` változó. A külső ciklus feltétele ezért összetett, mint a megálló keresésé (6.3): van még rendezetlen rész, **és** az előző körben volt csere.
> - Két összetartozó tömbnél ami az egyikben helyet cserél, annak a másikban is cserélnie kell, különben a nevek elválnak az időktől (6.8).
> - A feltétel `>`, nem `>=`: az egyenlő elemek nem cserélnek helyet. Ettől a rendezés **stabil** (stable): az azonos idejű versenyzők az eredeti sorrendjükben maradnak. Antal Máté az eredeti listán Erdős Bence előtt állt, és az eredménylistán is előtte áll.
> - A munka mennyisége az adatok sorrendjétől függ. Rendezett tömbre egy kör elég (*n* − 1 összehasonlítás, csere nélkül). Fordított sorrendű tömbre *n* − 1 kör kell, összesen *n*·(*n* − 1)/2 összehasonlítással és legfeljebb ugyanennyi cserével; 8 elemnél ez 28.
> - A gyakorlatban a beépített `Sort` a jó választás (6.8): gyorsabb, és nem kell megírni. A saját rendezés arra való, hogy lásd, mi történik egy rendezés belsejében. A 27. fejezet megméri a különbséget, és gyorsabb módszereket is mutat.
>
> Bővebben: [Buborékos rendezés](https://csharptutorial.hu/docs/hellovilag-hellocsharp/7-algoritmusok/buborekos-rendezes/)

**Működés:**

1. A két tömb a fenti adatokkal. Írd ki a kiinduló sorrendet.
2. Három számláló: összehasonlítások, cserék, körök. A külső ciklus megálló ciklus, a belső számlálós.
3. Minden kör végén írd ki a tömb állapotát és a kör cseréinek számát.
4. A rendezés után sárgával az összesítés, ciánnal a címsor, majd az eredménylista (helyezés, név, idő perc:másodperc alakban, ahogy a 6.8-ban).

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A fenti adatok | a minta kimenet: 5 kör, 25 összehasonlítás, 12 csere; az eredménylista megegyezik a 6.8 listájával |
| Az 5. kör | 0 csere: ebből tudja a program, hogy kész. A 4. kör után a tömb már rendezett volt, de ezt csak egy csere nélküli kör bizonyítja |
| A `swapped` figyelése nélkül (`while (end > 0)`) | 7 kör, 28 összehasonlítás, 12 csere: az eredmény ugyanaz, a 6. és a 7. kör fölösleges |
| A `>` helyett `>=` | 7 kör, 28 összehasonlítás, 16 csere: a két 715-ös minden körben helyet cserél, ezért a korai megállás sosem következik be |
| A nevek cseréjét elhagyod | az idők rendezettek, a nevek az eredeti sorrendben maradnak: az első sor `Kovács Lili 11:38` |
| Már rendezett idők: `[698, 715, 715, 733, 762, 770, 801, 845]` | 1 kör, 7 összehasonlítás, 0 csere |
| Fordított sorrend: `[845, 801, 770, 762, 733, 715, 715, 698]` | 7 kör, 28 összehasonlítás, 27 csere (a két 715-ös nem cserél helyet) |
| A belső ciklus feltétele `i < end` helyett `i <= end` | az első körben `IndexOutOfRangeException`: a `times[i + 1]` kilóg a tömbből |

**Továbbfejlesztési lehetőségek:**

- Rendezz csökkenő sorrendbe: egyetlen jelet kell megváltoztatnod.
- Rendezd a versenyzőket név szerint. Két szöveget a `CompareTo` hasonlít össze (4. fejezet, „Mit ír ki?”, 3. blokk): `runners[i].CompareTo(runners[i + 1]) > 0`, ha az első az ábécében a második után áll.
- Emeld a rendezést metódusba: `void BubbleSort(int[] times, string[] names)`. A tömb referenciatípus (3.5), ezért a metódus a hívó tömbjeit rendezi; visszaadnia semmit sem kell.

> **Háttér: miért „buborék”?**
>
> A név képet takar: a nagy elemek körről körre a sorozat vége felé vándorolnak, ahogy a buborék száll fel a vízben. A módszert 1956-ban írták le először, akkor még „cserélő rendezés” néven. A buborék szó az 1960-as évek elején jelent meg, és rajta ragadt.
>
> A buborékrendezés a leglassabb nevezetes rendezések közé tartozik, a gyakorlatban szinte soha nem használják. Donald Knuth, a programozás egyik legismertebb tankönyvírója szerint a fülbemászó nevén kívül alig szól mellette valami. Mégis szinte mindenhol tanítják, mert rövid, és jól látszik rajta, mit jelent rendezni: összehasonlítani és cserélni. A beépített `Sort` egészen más, sokkal gyorsabb módszerrel dolgozik.

---

## 7.5 A legkisebb előre

**Cél:** ugyanazokat az időket a program most minimumkiválasztásos rendezéssel rakja sorba, és lépésenként kiírja a tömböt. A végén összeveti a munka mennyiségét a buborékrendezésével.

**Minta kimenet:**

<!-- színek: 10:1-47 sárga; 11:1-48 sárga -->
```text
Kiinduló sorrend: 762 715 801 715 698 845 733 770
1. lépés: 698 715 801 715 762 845 733 770   (a legkisebb helye: 5.)
2. lépés: 698 715 801 715 762 845 733 770   (a legkisebb helye: 2.)
3. lépés: 698 715 715 801 762 845 733 770   (a legkisebb helye: 4.)
4. lépés: 698 715 715 733 762 845 801 770   (a legkisebb helye: 7.)
5. lépés: 698 715 715 733 762 845 801 770   (a legkisebb helye: 5.)
6. lépés: 698 715 715 733 762 770 801 845   (a legkisebb helye: 8.)
7. lépés: 698 715 715 733 762 770 801 845   (a legkisebb helye: 7.)

Minimumkiválasztás: 28 összehasonlítás, 4 csere
Buborékrendezés:    25 összehasonlítás, 12 csere
```

A két összesítő sor sárga.

> **Új elem: minimumkiválasztásos rendezés**
>
> <!-- pdf-breakable -->
> ![Minimumkiválasztásos rendezés öt számon. Minden lépés megkeresi a hátralevő rész legkisebb elemét, és kicseréli a rész első elemével. A halvány elemek már a helyükön állnak.](img/fig-07-selection.svg)
>
> ```csharp
> for (int start = 0; start < times.Length - 1; start++)
> {
>     int minIndex = start;                                 // szélsőérték (6.2) a hátralevő részen
>     for (int i = start + 1; i < times.Length; i++)
>     {
>         if (times[i] < times[minIndex])
>         {
>             minIndex = i;
>         }
>     }
>     if (minIndex != start)                                // ha nincs a helyén: egyetlen csere
>     {
>         (times[start], times[minIndex]) = (times[minIndex], times[start]);
>         (runners[start], runners[minIndex]) = (runners[minIndex], runners[start]);
>     }
> }
> ```
>
> - A **minimumkiválasztásos rendezés** (selection sort) a szélsőérték tételére (6.2) épül: megkeresi a legkisebb elemet, és az első helyre cseréli; aztán a maradék legkisebb elemét a második helyre; és így tovább. Az utolsó elem magától kerül a helyére, ezért a külső ciklus csak `Length - 1`-ig megy.
> - Itt mindkét ciklus számlálós: előre tudni, hányszor futnak le. Korai megállás nincs, mert a legkisebb elemet csak úgy lehet megtalálni, ha a hátralevő rész minden elemét megnézed.
> - Az összehasonlítások száma ezért **mindig** ugyanannyi: (*n* − 1) + (*n* − 2) + … + 1 = *n*·(*n* − 1)/2. Nyolc elemnél 28, akármilyen sorrendben érkeznek az adatok.
> - Cseréből viszont kevés kell: lépésenként legfeljebb egy, összesen legfeljebb *n* − 1. A buborékrendezés ugyanide sok kis cserével jut el. Ha a csere drága (nagy adatokat kell mozgatni), ez számít.
> - Ez a rendezés **nem stabil**: a távoli csere átugorhat egy azonos értékű elemet, és megfordíthatja kettejük sorrendjét (lásd az ellenőrző táblázat utolsó sorát).
>
> Bővebben: [Minimum kiválasztásos rendezés](https://csharptutorial.hu/docs/hellovilag-hellocsharp/7-algoritmusok/minimum-kivalasztasos-rendezes/)

**Működés:**

1. A kiinduló adatok a 7.4 két tömbje. Készíts mindkettőről másolatot (`[.. times]`, 3.5), és a másolatokat rendezd buborékrendezéssel egy metódusban, amely a két számlálóját tuple-ként adja vissza (5.4): `(int Comparisons, int Swaps) BubbleSort(int[] times, string[] names)`. A 7.4 ciklusát emeld át, a kiírások nélkül.
2. A minimumkiválasztás a főprogramban fut az eredeti tömbökön, két számlálóval. Minden lépés után írd ki a tömböt és azt, hányadik helyen volt a legkisebb elem.
3. A végén a két összesítő sor, sárgával.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A fenti adatok | a minta kimenet: 28 összehasonlítás és 4 csere; a buborékrendezésnél 25 és 12 |
| A 2., az 5. és a 7. lépés | a tömb nem változik: a legkisebb elem a helyén volt, csere nem kellett. Ezért lett a 7 lépésből csak 4 csere |
| A `minIndex != start` vizsgálat nélkül | a rendezés ugyanúgy helyes, de 7 cserét számol: három lépés az elemet önmagával cseréli |
| Már rendezett idők | minimumkiválasztás: 28 összehasonlítás, 0 csere; buborékrendezés: 7 és 0 |
| Fordított sorrend: `[845, 801, 770, 762, 733, 715, 715, 698]` | minimumkiválasztás: 28 összehasonlítás, 5 csere; buborékrendezés: 28 és 27 |
| Csak három versenyző: idők `[715, 715, 698]`, nevek `["Antal Máté", "Erdős Bence", "Dénes Panna"]` | minimumkiválasztással a sorrend Dénes, Erdős, Antal; buborékrendezéssel Dénes, Antal, Erdős. A két 715-ös sorrendje a minimumkiválasztásnál megfordult: ez a rendezés nem stabil |

**Továbbfejlesztési lehetőségek:**

- Maximumkiválasztás: a hátralevő rész **legnagyobb** elemét keresd, és a rész végére cseréld.
- Rendezz csökkenő sorrendbe (itt is egyetlen jel változik).
- Emeld metódusba ezt a rendezést is, a buborékrendezés mintájára, és próbáld ki mindkettőt nagyobb adaton (8. gyakorló feladat).

---

## 7.6 Két iskola versenye

**Cél:** két iskola (A és B) közös tanulmányi versenyt rendezett. A versenyzők neve és pontszáma (legfeljebb 100 pont) iskolánként két-két tömbben van. A program közös eredménylistát készít pontszám szerint csökkenő sorrendben, kiemeli a döntősöket (legalább 70 pont), megadja a döntősök és a többiek létszámát, majd a tavalyi döntősök névsorával összevetve kiírja: ki volt tavaly is döntős, ki az új döntős, és ki volt tavaly döntős, de idén nem.

Az adatok:

```csharp
string[] namesA = ["Bíró Kata", "Deák Olivér", "Fodor Nóra", "Győri Máté", "Lengyel Dóra", "Pintér Ákos"];
int[] pointsA = [64, 88, 71, 52, 93, 70];
string[] namesB = ["Barta Vince", "Csernus Lili", "Hajdú Bálint", "Kelemen Sára",
    "Orosz Gergő", "Sipos Janka", "Vörös Tamás"];
int[] pointsB = [77, 45, 93, 68, 81, 59, 74];
List<string> lastYearFinalists = ["Lengyel Dóra", "Hajdú Bálint", "Győri Máté",
    "Sipos Janka", "Deák Olivér"];
```

**Minta kimenet:**

<!-- színek: 1:1-20 cián; 2:2-24 sárga; 3:2-24 sárga; 4:2-24 sárga; 5:2-24 sárga; 6:2-24 sárga; 7:2-24 sárga; 8:2-24 sárga; 9:2-24 sárga -->
```text
Közös eredménylista:
 1. Lengyel Dóra   A  93
 2. Hajdú Bálint   B  93
 3. Deák Olivér    A  88
 4. Orosz Gergő    B  81
 5. Barta Vince    B  77
 6. Vörös Tamás    B  74
 7. Fodor Nóra     A  71
 8. Pintér Ákos    A  70
 9. Kelemen Sára   B  68
10. Bíró Kata      A  64
11. Sipos Janka    B  59
12. Győri Máté     A  52
13. Csernus Lili   B  45
Döntős (legalább 70 pont): 8 fő, nem jutott be: 5 fő
Tavaly is döntős volt: Lengyel Dóra, Hajdú Bálint, Deák Olivér
Új döntős: Orosz Gergő, Barta Vince, Vörös Tamás, Fodor Nóra, Pintér Ákos
Tavaly döntős volt, idén nem: Győri Máté, Sipos Janka
```

A címsor cián, a döntősök sora sárga.

Ez a fejezet záró feladata: új elem nincs benne, a fejezet tételei kapcsolódnak össze. Mielőtt kódolsz, írd fel, melyik lépéshez melyik tétel kell, és melyik lépés eredményére épül a következő.

**Működés:**

1. Írj `void SortDescending(int[] points, string[] names)` metódust: buborékrendezés (7.4) csökkenő sorrendbe, a neveket együtt mozgatva. Rendezd vele mindkét iskola két tömbjét.
2. Futtasd össze a két rendezett listát (7.3) három párhuzamos listába: név, az iskola betűje, pontszám. Csökkenő sorrendnél a **nagyobb** elem megy át előbb; egyenlőségnél az A iskola versenyzője (`>=`).
3. Válogasd szét a közös lista neveit (7.1): döntősök és a többiek.
4. Írd ki az eredménylistát: a címsor cián, a döntősök sora sárga; alatta a két létszám.
5. A tavalyi névsorral: metszet és két különbség (7.2). Az `Intersection` és a `Difference` metódust változtatás nélkül átveheted.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A fenti adatok | a minta kimenet: 13 versenyző, 8 döntős |
| A létszámok | 8 + 5 = 13 = 6 + 7: sem a szétválogatásnál, sem az összefuttatásnál nem veszhet el senki |
| Az 1. és a 2. hely | Lengyel Dóra (A) és Hajdú Bálint (B), mindketten 93 ponttal: egyenlőségnél az A iskola versenyzője áll elöl |
| Az összefuttatásban `>=` helyett `<=` | a lista nincs sorrendben: előbb az A iskola mind a hat versenyzője jön (93, 88, 71, 70, 64, 52 ponttal), utána a B iskoláé. A növekvő sorrend feltétele csökkenő adatokon nem működik |
| A döntő határa 94 pont | `Döntős (legalább 94 pont): 0 fő, nem jutott be: 13 fő`; az első két névsor üres, a harmadik mind az öt tavalyi döntőst felsorolja |

**Továbbfejlesztési lehetőségek:**

- Holtversenynél a versenyzők azonos helyezést kapnak: `1.`, `1.`, `3.`.
- Iskolánként hány döntős van? (Megszámlálás a közös listán; itt 4 és 4.)
- Melyik iskolának jobb az átlaga? És a döntősök átlaga?

---

## 7.7 Ugyanaz, rövidebben

**Cél:** a program öt ismert kérdésre kétféleképpen válaszol: az eddigi, zárt formájú megoldással és annak rövidebb, ugróutasítást használó párjával, és soronként ellenőrzi, hogy a két változat ugyanazt adja-e. Végül egy új formájú bekérő metódussal bekér egy életkort, és megkeresi a 6.3 ranglistáján.

**Minta kimenet:**

<!-- színek: 1:1-62 zöld; 2:1-62 zöld; 3:1-62 zöld; 4:1-62 zöld; 5:1-76 zöld; 7:1-33 piros; 8:1-33 piros; 9:1-27 zöld -->
```text
Az első 10 éves indexe: zártan 52, ugróutasítással 52: egyezik
Az első 81 éves indexe: zártan -1, ugróutasítással -1: egyezik
Van-e 14 év alatti: zártan True, ugróutasítással True: egyezik
Prímek száma 1000-ig: zártan 168, ugróutasítással 168: egyezik
A nagykorúak életkorának összege: zártan 4153, ugróutasítással 4153: egyezik
Melyik életkort keresed (8–80)? «abc»
8 és 80 közötti egész számot írj: «99»
8 és 80 közötti egész számot írj: «15»
Van 15 éves, helyezése: 38.
```

Az egyező sorok zöldek (ha a két változat eltérne, a sor piros lenne). A hibás bemenet utáni újrakérdezés piros; az utolsó sor zöld, ha van találat, és piros, ha nincs.

> **Jó tudni: három építőelem és a zárt forma**
>
> <!-- pdf-breakable -->
> Minden program, amelyet eddig írtál, háromféle építőelemből állt:
>
> - **egymásután** (szekvencia): utasítások sorban, egymás után;
> - **elágazás** (szelekció): `if`–`else`, `switch`;
> - **ciklus** (iteráció): `while`, `do`–`while`, `for`, `foreach`.
>
> ![A három építőelem folyamatábrán, és mellettük egy ciklus break utasítással. Az első háromnak egy bejárata és egy kijárata van; a negyediknek két kijárata.](img/fig-07-structures.svg)
>
> Ez a három elem **elég**: bármilyen algoritmus megírható csak velük (ha kell, néhány segédváltozóval, amilyen a 7.4 `swapped` változója). Ez a **strukturált programozás tétele**, más néven Böhm–Jacopini-tétel.
>
> A három elem közös tulajdonsága, hogy mindegyiknek **egy bejárata és egy kijárata** van. Ezért lehet őket építőkockaként egymás után fűzni és egymásba rakni, és ezért lehet egy programrészről a többi ismerete nélkül gondolkodni. Ha ismered egy ciklus feltételét, tudod, mi igaz utána: a megálló ciklus (6.3) után vagy találat van, vagy elfogytak az elemek, és az index megmondja, melyik.
>
> A jegyzet eddigi programjai szándékosan mind ilyenek voltak: minden ciklusból csak a feltételén át lehetett kijutni, és minden metódus az utolsó sorában adott vissza értéket. Ezt hívjuk itt **zárt formának**.

> **Új elem: ugróutasítások**
>
> <!-- pdf-breakable -->
> | Utasítás | Mit csinál? |
> |---|---|
> | `break;` | azonnal kilép a ciklusból; a program a ciklus utáni első utasítással folytatódik |
> | `continue;` | átugorja a ciklusmag hátralevő részét, és a következő körrel folytatja (`for` ciklusban előbb a léptetés fut le, utána a feltétel vizsgálata) |
> | <code>return&nbsp;érték;</code> | a metódus azonnal véget ér, és visszaadja az értéket. Nem csak a metódus utolsó sorában állhat: ez a **korai `return`**. `void` metódusban érték nélkül áll: `return;` |
>
> - Egymásba ágyazott ciklusokban a `break` és a `continue` mindig arra a **legbelső** ciklusra vonatkozik, amelyikben áll. A `return` az egész metódusból kilép, akárhány ciklus mélyén van.
> - **Őrfeltétel** (guard clause): a metódus elején álló vizsgálat, amely a különleges esetet (hibás paraméter, üres lista) korai `return` utasítással elintézi, hogy utána már csak az általános esettel kelljen foglalkozni.
> - **Végtelen ciklus kijárattal:** `while (true) { … }`. A feltétele sosem hamis, ezért csak a ciklusmagban álló `break` vagy `return` vezet ki belőle. Akkor használják, ha a kilépés a ciklusmag **közepén** dől el (bekérés, ellenőrzés, és csak utána a folytatás).
> - Vigyázz a `continue` utasítással `while` ciklusban: ha a léptetés (`i++`) a ciklusmag végén áll, a `continue` azt is átugorja, és a ciklus végtelenné válik. `for` ciklusban a léptetés a fejben van, az mindig lefut.
> - A `switch` utasítás ágait záró `break` (2.8) más: az csak az ágat zárja le, a `switch` attól még egy bejáratú és egy kijáratú elágazás marad.
> - A `goto` (ugrás egy címkével megjelölt sorra) ma is része a nyelvnek, de a mai C# kódban szinte soha nem fordul elő. Ebben a jegyzetben sem lesz.
> - **Miért „ugró”?** Mert megtöri az „egy bejárat, egy kijárat” rendet. A `break` utasítással a ciklusnak két kijárata lesz (a feltétele és a `break`), a korai `return` utasítással a metódusnak több. A ciklus után már nem elég a feltételét ismerned ahhoz, hogy tudd, miért ért véget.
> - **Miért használja mégis a szakma?** Mert rövid ciklusban és rövid metódusban a kód így gyakran jobban olvasható: nem kell segédváltozó és összetett feltétel, az őrfeltétel után pedig eltűnik egy behúzási szint. A mai C# kódok többségében (a .NET saját forráskódjában is) ezt a formát látod, ezért olvasnod mindenképp tudnod kell.
>
> Bővebben: [Ugróutasítások](https://learn.microsoft.com/dotnet/csharp/language-reference/statements/jump-statements)

**A két forma egymás mellett.** Bal oldalon az eddigi, zárt megoldás áll, jobb oldalon ugyanaz ugróutasítással. Mindegyik pár ugyanazt az eredményt adja; a feladat programja éppen ezt ellenőrzi.

<table class="compare">
<tr><th>Zárt forma</th><th>Ugróutasítással</th></tr>
<tr><td colspan="2"><strong>Keresés</strong> (6.3, 5.2): korai <code>return</code></td></tr>
<tr>
<td valign="top">

```csharp
static int IndexOf(int[] numbers, int value)
{
    int i = 0;
    while (i < numbers.Length
        && numbers[i] != value)
    {
        i++;
    }
    return i < numbers.Length ? i : -1;
}
```

</td>
<td valign="top">

```csharp
static int IndexOf(int[] numbers, int value)
{
    for (int i = 0; i < numbers.Length; i++)
    {
        if (numbers[i] == value)
        {
            return i;        // megvan: kész
        }
    }
    return -1;               // nincs ilyen
}
```

</td>
</tr>
<tr><td colspan="2"><strong>Eldöntés</strong> (6.3): <code>break</code></td></tr>
<tr>
<td valign="top">

```csharp
int i = 0;
while (i < ages.Length && ages[i] >= 14)
{
    i++;
}
bool hasChild = i < ages.Length;
```

</td>
<td valign="top">

```csharp
bool hasChild = false;
foreach (int age in ages)
{
    if (age < 14)
    {
        hasChild = true;
        break;               // ki a ciklusból
    }
}
```

</td>
</tr>
<tr><td colspan="2"><strong>Prímvizsgálat</strong> (5.6): őrfeltétel és korai <code>return</code></td></tr>
<tr>
<td valign="top">

```csharp
static bool IsPrime(int n)
{
    int d = 2;
    while (d * d <= n && n % d != 0)
    {
        d++;
    }
    return n >= 2 && d * d > n;
}
```

</td>
<td valign="top">

```csharp
static bool IsPrime(int n)
{
    if (n < 2)
    {
        return false;        // őrfeltétel
    }
    for (int d = 2; d * d <= n; d++)
    {
        if (n % d == 0)
        {
            return false;    // van osztója
        }
    }
    return true;
}
```

</td>
</tr>
<tr><td colspan="2"><strong>Feltételes összegzés</strong> (6.3): <code>continue</code></td></tr>
<tr>
<td valign="top">

```csharp
int sum = 0;
foreach (int age in ages)
{
    if (age >= 18)
    {
        sum += age;
    }
}
```

</td>
<td valign="top">

```csharp
int sum = 0;
foreach (int age in ages)
{
    if (age < 18)
    {
        continue;            // jön a következő
    }
    sum += age;
}
```

</td>
</tr>
<tr><td colspan="2"><strong>Bekérés ellenőrzéssel</strong> (5.1): végtelen ciklus, a kijárat a <code>return</code></td></tr>
<tr>
<td valign="top">

```csharp
Console.Write(prompt);
int number;
while (!int.TryParse(Console.ReadLine(),
    out number)
    || number < min || number > max)
{
    Console.Write("Újra: ");
}
return number;
```

</td>
<td valign="top">

```csharp
Console.Write(prompt);
while (true)
{
    if (int.TryParse(Console.ReadLine(),
        out int number)
        && number >= min && number <= max)
    {
        return number;       // jó a válasz
    }
    Console.Write("Újra: ");
}
```

</td>
</tr>
</table>

Mit érdemes észrevenni a párokon?

- **Keresés:** a jobb oldali változatban nincs összetett feltétel, és nem kell a ciklus után megvizsgálni, miért ért véget: ha a ciklus végigfutott, nincs találat. Ezért ez a korai `return` leggyakoribb helye.
- **Eldöntés:** a `break` változata hosszabb, és segédváltozó is kell hozzá. Ha ugyanezt metódusba teszed, a `break` helyére `return true;` kerül, a ciklus után pedig `return false;` áll: úgy már rövidebb.
- **Prímvizsgálat:** a zárt változat utolsó sorát végig kell gondolni; a jobb oldali szinte felolvasható: „2-nél kisebb szám nem prím; ha van osztója, nem prím; különben prím”.
- **Feltételes összegzés:** itt a `continue` semmit sem tesz jobbá; az egyszerű `if` a világosabb. A `continue` akkor hasznos, ha a ciklusmag elején több kizáró feltétel áll, és utána hosszú feldolgozás következik.
- **Bekérés:** a zárt változat feltétele azt írja le, mikor **rossz** a válasz (tagadás, „vagy”); a jobb oldali azt, mikor **jó** („és”). Sokan ezt könnyebben olvassák. A `number` változót itt a ciklusmagban, az `out int number` hozza létre.

**Működés:**

1. A ranglista a 6.3 tömbje (100 életkor, 2026-os mag).
2. Írd meg a négy metóduspárt. Hogy a két változat egy programban élhessen, a zárt változat neve `Closed`, az ugróutasításosé `Jump` végződést kap (csak ebben a feladatban): `IndexOfClosed` és `IndexOfJump`; `HasChildClosed` és `HasChildJump`; `IsPrimeClosed` és `IsPrimeJump`; `SumOfAdultsClosed` és `SumOfAdultsJump`. A prímvizsgálathoz írj egy-egy megszámlálót is, amely megadja, hány prím van 1000-ig.
3. Írj `void Check(string label, string closed, string jump)` metódust: kiírja a címkét és a két eredményt; zölddel `egyezik` végződéssel, ha azonosak, pirossal `ELTÉR` végződéssel, ha nem.
4. Írd meg a `ReadIntJump` metódust végtelen ciklussal. A piros újrakérdezés ugyanaz, mint az 5.1 `ReadInt` metódusában.
5. Kérj be vele egy életkort, és keresd meg az `IndexOfJump` metódussal; a −1 azt jelenti, hogy nincs ilyen.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A 2026-os maggal; a bemenet `abc`, 99, majd 15 | a minta kimenet: mind az öt sor egyezik |
| Életkornak 9-et adsz meg | `Nincs 9 éves a ranglistán.` (pirossal) |
| Az `IsPrimeJump` metódusból kiveszed az őrfeltételt | `Prímek száma 1000-ig: zártan 168, ugróutasítással 169: ELTÉR` (pirossal): az 1 is prímnek számít |
| A `SumOfAdultsJump` metódusban `continue` helyett `break` | `zártan 4153, ugróutasítással 275: ELTÉR`: az összegzés az első kiskorúnál (a 6. játékosnál) abbamarad |
| A `HasChildJump` metódusból kiveszed a `break;` sort | az eredmény ugyanaz (`True`), de a ciklus a találat után is végigmegy mind a 100 elemen |
| Az `IndexOfJump` metódus végéről kiveszed a `return -1;` sort | fordítási hiba: `CS0161` (nem minden úton ad vissza értéket) |
| A `return i;` sor alá, ugyanabba a blokkba még egy kiírást teszel | figyelmeztetés: `CS0162: Unreachable code detected`. A sor sosem fut le |
| A `ReadIntJump` metódusból kiveszed a `return number;` sort | a program lefordul, de a bekérésből nincs kiút: bármit írsz, újra kérdez. Shift+F5 állítja le (2.4) |

> **Jó tudni: melyiket mikor?**
>
> - **Őrfeltétel a metódus elején:** jó. A különleges eset rögtön eldől, a metódus többi része egy szinttel kijjebb kerül.
> - **Korai `return` rövid kereső vagy eldöntő metódusban:** jó. „Megvan, kész.”
> - **`break` rövid ciklusban, egyetlen helyen:** rendben van. Ha több kellene, vagy a ciklus hosszú, emeld ki a ciklust metódusba (és a `break` helyére `return` kerül), vagy írd a feltételt a ciklus fejébe.
> - **`continue`:** ritkán kell; egy `if` többnyire ugyanolyan világos.
> - **`while (true)`:** csak akkor, ha a kilépés a ciklusmag közepén dől el, és a kijárat első ránézésre látszik.
> - Ha egy ciklusról vagy metódusról nem tudod gyorsan megmondani, hol érhet véget, túl sok benne az ugrás.

A jegyzet **mostantól** ott használ ugróutasítást, ahol a kód ettől rövidebb vagy világosabb; ahol a zárt forma ugyanolyan jó, az marad. Te is választhatsz: a zárt forma mindig helyes megoldás, és ha bizonytalan vagy, azzal nem tévedsz. Ha egy feladat kifejezetten az egyik formát kéri, azt használd.

**Továbbfejlesztési lehetőségek:**

- Írd át az 5.2 `MonthNumber` metódusát korai `return` utasítással, és vedd fel a párost az ellenőrző sorok közé.
- Írd meg mindkét formában a 6.9 „első ismétlődés” keresését (az első hely, ahol két egymás utáni elem egyforma).
- Írd meg a `HasChildJump` metódust `break` nélkül, két `return` utasítással. Melyik változatot olvasod a legkönnyebben a háromból?

> **Háttér: a strukturált programozás tétele**
>
> A tételt 1966-ban két olasz matematikus, Corrado Böhm és Giuseppe Jacopini bizonyította be. Két évvel később Edsger W. Dijkstra híressé vált levele („Go To Statement Considered Harmful”, 1968) azt mondta ki, ami ebből a gyakorlatban következik: a programban ide-oda ugráló `goto` utasításra nincs szükség, és nélküle a kód követhetőbb. A levél nagy vitát kavart; a mai nyelvekben a `goto` helyét jórészt az a néhány kötöttebb ugróutasítás vette át, amelyet ebben a feladatban megismertél.

---

## Összefoglalás

| Tétel | A kérdés | Miből? | A lényege | Eredmény |
|---|---|---|---|---|
| szétválogatás | Melyik csoportba tartozik? | egy sorozat | egy bejárás, `if`–`else`: az egyik vagy a másik listába `Add` | két lista; az elemszámuk összege az eredeti |
| metszet | Mi van meg mindkettőben? | két sorozat | kiválogatás az elsőből: ami a másodikban is benne van | új lista |
| különbség | Mi van meg csak az elsőben? | két sorozat | kiválogatás az elsőből: ami a másodikban nincs benne | új lista |
| unió | Mi van meg legalább az egyikben? | két sorozat | az első másolata, és a másodikból az, ami még nincs benne | új lista, ismétlődés nélkül |
| összefuttatás | Mi a kettő együtt, sorrendben? | két rendezett sorozat | két index; mindig a kisebb elem megy át; a végén a maradék | rendezett lista |
| buborékrendezés | Mi a sorrend? | egy tömb | szomszédos párok cseréje körönként; megáll, ha egy körben nincs csere | helyben rendez; stabil |
| minimumkiválasztásos rendezés | Mi a sorrend? | egy tömb | a hátralevő rész legkisebb elemét a rész elejére cseréli | helyben rendez; kevés csere; nem stabil |

- A tételek **egymásra épülnek**: a metszet kiválogatás, amelynek a feltétele egy eldöntés; a minimumkiválasztás szélsőérték és csere; a buborékrendezés megállása a „rendezett-e?” kérdés.
- **Ellenőrizd a létszámot:** szétválogatásnál a két rész együtt az egész; összefuttatásnál az eredmény hossza a két hossz összege; az unió elemszáma a két elemszám összege, mínusz a metszeté.
- **A rendezés munkája** *n* elemre: a buborékrendezés rendezett adaton *n* − 1 összehasonlítással végez, a legrosszabb esetben *n*·(*n* − 1)/2 kell; a minimumkiválasztás mindig *n*·(*n* − 1)/2 összehasonlítást és legfeljebb *n* − 1 cserét végez. Valódi programban a beépített `Sort` rendez (6.8).
- **Strukturált programozás:** egymásután, elágazás, ciklus; mindegyiknek egy bejárata és egy kijárata van, és ez a három elég minden algoritmushoz (Böhm–Jacopini-tétel).
- **Ugróutasítások:** `break` (ki a ciklusból), `continue` (a következő körre), korai `return` (ki a metódusból), `while (true)` (a kijárat a ciklusmagban van). Rövid kódban olvashatóbbá tehetik a programot; a zárt forma mindig helyes.

A fejezet mintái egy programban:

```csharp
#nullable disable
int[] morning = [3, 8, 12, 15];                          // két rendezett sorozat
int[] evening = [5, 8, 20];

List<int> even = [];                                     // szétválogatás: egy listából kettő
List<int> odd = [];
foreach (int number in morning)
{
    if (number % 2 == 0)
    {
        even.Add(number);
    }
    else
    {
        odd.Add(number);
    }
}
Console.WriteLine($"Párosak: {string.Join(" ", even)}; páratlanok: {string.Join(" ", odd)}");

List<int> common = [];                                   // metszet: mindkettőben benne van
List<int> eveningList = [.. evening];
foreach (int number in morning)
{
    if (eveningList.Contains(number))
    {
        common.Add(number);
    }
}
Console.WriteLine($"Közös: {string.Join(" ", common)}");

List<int> merged = [];                                   // összefuttatás: két index
int i = 0;
int j = 0;
while (i < morning.Length && j < evening.Length)
{
    if (morning[i] <= evening[j])
    {
        merged.Add(morning[i]);
        i++;
    }
    else
    {
        merged.Add(evening[j]);
        j++;
    }
}
while (i < morning.Length)                               // a maradék
{
    merged.Add(morning[i]);
    i++;
}
while (j < evening.Length)
{
    merged.Add(evening[j]);
    j++;
}
Console.WriteLine($"Összefuttatva: {string.Join(" ", merged)}");

int[] numbers = [9, 4, 7, 1];                            // minimumkiválasztásos rendezés
for (int start = 0; start < numbers.Length - 1; start++)
{
    int minIndex = start;
    for (int k = start + 1; k < numbers.Length; k++)
    {
        if (numbers[k] < numbers[minIndex])
        {
            minIndex = k;
        }
    }
    (numbers[start], numbers[minIndex]) = (numbers[minIndex], numbers[start]);
}
Console.WriteLine($"Rendezve: {string.Join(" ", numbers)}");

int firstBig = -1;                                       // keresés ugróutasítással (7.7)
foreach (int number in merged)
{
    if (number > 10)
    {
        firstBig = number;
        break;
    }
}
Console.WriteLine($"Az első 10-nél nagyobb: {firstBig}");
```

A program kimenete:

```text
Párosak: 8 12; páratlanok: 3 15
Közös: 8
Összefuttatva: 3 5 8 8 12 15 20
Rendezve: 1 4 7 9
Az első 10-nél nagyobb: 12
```

## Mit ír ki?

Előbb gondold végig papíron, utána futtasd le.

**1.**

```csharp
int[] p = [2, 6, 9];
int[] q = [1, 6, 7, 10];
List<int> m = [];
int i = 0;
int j = 0;
int steps = 0;
while (i < p.Length && j < q.Length)
{
    steps++;
    if (p[i] <= q[j])
    {
        m.Add(p[i]);
        i++;
    }
    else
    {
        m.Add(q[j]);
        j++;
    }
}
Console.WriteLine($"A: {string.Join(" ", m)}");
Console.WriteLine($"B: {steps} {i} {j}");
```

**2.**

```csharp
int[] a = [6, 2, 8, 4, 1];
int swaps = 0;
for (int k = 0; k < a.Length - 1; k++)
{
    if (a[k] > a[k + 1])
    {
        (a[k], a[k + 1]) = (a[k + 1], a[k]);
        swaps++;
    }
}
Console.WriteLine($"A: {string.Join(" ", a)}");
Console.WriteLine($"B: {swaps}");
int minIndex = 0;
for (int k = 1; k < a.Length; k++)
{
    if (a[k] < a[minIndex])
    {
        minIndex = k;
    }
}
(a[0], a[minIndex]) = (a[minIndex], a[0]);
Console.WriteLine($"C: {string.Join(" ", a)}");
```

**3.**

```csharp
List<string> x = ["dió", "alma", "füge"];
List<string> y = ["füge", "eper", "dió", "mák"];
List<string> r = [];
foreach (string s in x)
{
    if (!y.Contains(s))
    {
        r.Add(s);
    }
}
foreach (string s in y)
{
    if (!x.Contains(s))
    {
        r.Add(s);
    }
}
Console.WriteLine($"A: {string.Join(" ", r)}");
Console.WriteLine($"B: {x.Count + y.Count - r.Count}");
```

**4.**

```csharp
int sum = 0;
for (int n = 1; n <= 10; n++)
{
    if (n % 3 == 0)
    {
        continue;
    }
    if (n > 7)
    {
        break;
    }
    sum += n;
}
Console.WriteLine($"A: {sum}");
int count = 0;
for (int row = 1; row <= 3; row++)
{
    for (int col = 1; col <= 3; col++)
    {
        if (col == row)
        {
            break;
        }
        count++;
    }
}
Console.WriteLine($"B: {count}");
Console.WriteLine($"C: {Find([4, 9, 2], 9)} {Find([4, 9, 2], 5)}");

static string Find(int[] numbers, int value)
{
    foreach (int number in numbers)
    {
        if (number == value)
        {
            return "van";
        }
    }
    return "nincs";
}
```

Az 1. blokk `A` sorából hiányzik egy szám. Melyik, és mit kellene a ciklus után írni, hogy bekerüljön? A 4. blokk `B` soránál figyeld meg, melyik ciklusból lép ki a `break`.

## Kapott program: két csapat pontjai

A `ch07-team-points.cs` fájl a jegyzet `given-programs` mappájában van. Készíts új projektet, a program szövegét másold a `Program.cs` fájlba, és futtasd le, mielőtt bármit átírsz.

```csharp
// Kapott program a 7. fejezethez: két csapat pontjai.
#nullable disable
int[] teamA = [12, 15, 15, 21, 30];
int[] teamB = [9, 15, 18, 22, 27, 35];

List<int> merged = [];
int i = 0;
int j = 0;
while (true)
{
    if (i == teamA.Length || j == teamB.Length)
    {
        break;
    }
    if (teamA[i] < teamB[j])
    {
        merged.Add(teamA[i]);
        i++;
        continue;
    }
    merged.Add(teamB[j]);
    j++;
}
Console.WriteLine($"Összefuttatva ({merged.Count} db): {string.Join(" ", merged)}");

List<int> common = [];
foreach (int a in teamA)
{
    foreach (int b in teamB)
    {
        if (a == b)
        {
            common.Add(a);
            break;
        }
    }
}
Console.WriteLine($"Közös pontszámok: {string.Join(" ", common)}");
```

**Előbb értsd meg:**

1. A két csapatnak összesen 11 pontszáma van, a program mégis csak 10 számot futtat össze. Melyik hiányzik, és miért?
2. Hány kijárata van az első ciklusnak, és hol? Mit csinál benne a `continue`?
3. A közös pontszámok között a 15 kétszer szerepel. Miért? Melyik ciklusból lép ki a `break`, és melyik megy tovább?
4. Egyenlő pontszámnál melyik csapat eleme kerül előbb az összefuttatott listába?

**Módosítsd:**

1. Írd át az összefuttatást zárt formára (összetett feltételű `while`, benne `if`–`else`), és pótold a maradék átmásolását.
2. A közös pontszámokat a `Contains` segítségével állítsd elő, ismétlődés nélkül, a belső ciklus és a `break` helyett.
3. Írd ki azokat a pontszámokat is, amelyek csak az A csapatnál fordulnak elő (különbség).

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Az eredeti program | `Összefuttatva (10 db): 9 12 15 15 15 18 21 22 27 30`, `Közös pontszámok: 15 15` |
| Az eredeti programból kiveszed a `continue;` sort | 11 szám, de nem sorrendben: `9 12 15 15 18 15 22 21 27 30 35`. A `continue` nélkül egy körben az A és a B csapat eleme is átkerül |
| A módosított program | `Összefuttatva (11 db): 9 12 15 15 15 18 21 22 27 30 35`, `Közös pontszámok: 15`, `Csak az A csapatnál: 12 21 30` |

## Gyakorló feladatok

1. **Párosak és páratlanok.** Tölts fel egy 30 elemű tömböt 1 és 100 közötti véletlen számokkal (2026-os mag), és válogasd szét őket két listába egy bejárással. Írd ki mindkét listát rendezve, az elemszámukkal együtt. (Ellenőrzés: 17 páros és 13 páratlan szám.)
2. **Három korcsoport.** A 6.3 ranglistájának életkorait válogasd szét három listába: gyerek (14 év alatti), fiatalkorú (14–17 éves), felnőtt. Írd ki a három létszámot és csoportonként a legidősebbet. (Ellenőrzés: 9, 7 és 84 fő.)
3. **Közös osztók.** Írj `List<int> Divisors(int n)` metódust, amely egy szám összes osztóját adja vissza növekvő sorrendben (5.6), majd két bekért szám osztólistájából állítsd elő a közös osztókat (metszet). A legnagyobb közös osztó a metszet utolsó eleme. (84 és 126 közös osztói: 1, 2, 3, 6, 7, 14, 21, 42.)
4. **Lottótalálatok.** A nyerőszámok a programban vannak: `[7, 15, 26, 83, 90]`. Kérj be öt különböző tippet 1 és 90 között (`ReadInt`, 5.1; ha egy szám már szerepelt, kérd újra, 3.3). Írd ki a találatokat (metszet) és a számukat, a be nem jött tippeket (különbség), és azokat a nyerőszámokat, amelyeket nem találtál el (a másik különbség).
5. **Ismétlődés nélkül.** Egy rendezvény két napján a belépők neve egy-egy listába került; aki többször ment ki és be, többször szerepel. Írj `List<string> Distinct(List<string> items)` metódust, amely minden névből csak az első előfordulást tartja meg (az unió ötlete: csak az kerül az eredménybe, ami még nincs benne). Hány különböző látogató volt az első napon, a másodikon, és a két napon együtt? Hányan voltak ott mindkét napon?
6. **Két osztály pontjai.** Két osztály dolgozatpontjai növekvő sorrendben, két listában vannak. Írj `List<int> Merge(List<int> first, List<int> second)` metódust, amely összefuttatja őket. Próbáld ki úgy is, hogy az egyik lista üres, és úgy is, hogy az egyik lista minden eleme kisebb a másik minden eleménél. Hány összehasonlítás kell ebben az utóbbi esetben?
7. **Közös elemek két indexszel.** Ha két lista rendezett, és egyikben sincs ismétlődés, a metszetükhöz nem kell `Contains`. Két index halad, ahogy az összefuttatásnál: ha a két mutatott elem egyenlő, az közös elem (bekerül az eredménybe, és mindkét index lép); különben a kisebbik elem indexe lép. Írd meg, és számold az összehasonlításokat. Próbáld ki a 3 és az 5 többszörösein 60-ig (20 és 12 elem): a metszet `15 30 45 60`, 28 összehasonlítással. Legfeljebb hány összehasonlítás kellene a 7.2 módszerével? Írd meg ugyanígy az uniót is: az egyenlő elem csak egyszer kerül át.
8. **Rendezések versenye.** Emeld metódusba a minimumkiválasztásos rendezést is úgy, hogy a számlálóit tuple-ként adja vissza (ahogy a 7.5 `BubbleSort` metódusa). Tölts fel egy 100 elemű tömböt véletlen kétjegyű számokkal (`random.Next(10, 100)`, 2026-os mag), és rendezd egy-egy másolatát a két módszerrel. (Ellenőrzés: buborékrendezés 4884 összehasonlítás és 2312 csere; minimumkiválasztás 4950 összehasonlítás és 95 csere.) Próbáld ki már rendezett és fordított sorrendű tömbön is. Melyik módszer mikor jár jobban?
9. **Oda és vissza.** Az alábbi programrészlet számokat kér be 0 végjelig, és a pozitívakat összegzi. Írd át zárt formára: `break`, `continue` és `while (true)` nélkül (a kérdést a ciklus előtt is fel kell tenni, 2.4). Aztán a másik irány: a 6. fejezet 9. gyakorló feladatának `IsSorted` metódusát írd meg korai `return` utasítással. Mindkét esetben ellenőrizd, hogy a két változat ugyanazt adja.

    ```csharp
    int sum = 0;
    while (true)
    {
        int number = ReadInt("Szám (0: vége): ", -100, 100);
        if (number == 0)
        {
            break;
        }
        if (number < 0)
        {
            continue;
        }
        sum += number;
    }
    Console.WriteLine($"A pozitív számok összege: {sum}");
    ```

10. **Keresd meg!** A 7.3 két maradékmásoló ciklusa egy-egy sorral is kiváltható. Nyisd meg a [List&lt;T&gt; osztály](https://learn.microsoft.com/dotnet/api/system.collections.generic.list-1) leírását, és keresd meg azt a metódust, amely egy lista végére egy másik gyűjtemény **összes** elemét hozzáfűzi, és azt, amelyik a lista egy szakaszát (kezdőindex és darabszám) új listaként adja vissza. Írd át velük a 6. gyakorló feladat `Merge` metódusát. Mit ad vissza a második metódus, ha a kezdőindex éppen a lista elemszáma, a darabszám pedig 0? Mi történik, ha a szakasz kilóg a listából?

> **Vizsgaszemmel.**
>
> - **Két lista összevetése:** a „ki szerepel mindkettőben”, „ki hiányzik”, „ki új” kérdés metszet és különbség. Írd a kérdés mellé a tétel nevét, és a végén ellenőrizd a létszámokat.
> - **Két csoport:** ha a feladat két részre bontja az adatokat, egy bejárás és `if`–`else` kell; a két létszám összege az összes elem.
> - **Rendezés:** a vizsgafeladathoz jellemzően elég a beépített rendezés (`Sort`, `Array.Sort`, később a LINQ `OrderBy` metódusa). Saját rendezést akkor írj, ha a feladat kifejezetten azt kéri.
> - **Ugróutasítás:** a feladat jellemzően az eredményt kéri, nem a formát. Azt a formát használd, amelyikben biztos vagy. A tipikus hibák: a `break` a belső ciklusból lép ki, nem a külsőből; a `continue` átugorja a léptetést; a korai `return` után kimarad egy kiírás, amely a metódus végén állt.
> - **Előfeltétel:** az összefuttatás (és később a bináris keresés) rendezett adatot vár. Ha a feladat nem mondja ki, hogy az adat rendezett, ne építs rá.

<!-- pdf-page-break -->

# 08 – Saját típus: osztály és objektum

| | |
|---|---|
| **Témakör** | saját osztály (`class`) külön fájlban, a `Program.cs` és az osztályfájlok; tulajdonság (`{ get; set; }`), csak olvasható tulajdonság (`{ get; }`); példányosítás (`new`), objektuminicializáló; konstruktor, alapértelmezett konstruktor; a `ToString` felüldefiniálása (`override`); metódus az osztályban, `this`; dokumentációs megjegyzés (`///`); objektumlista és a programozási tételek; a változó hivatkozást tárol; `null`, `NullReferenceException`; `int?` |
| **Előfeltétel** | 06. fejezet: programozási tételek; 05. fejezet: metódusok; 03. fejezet: lista, érték- és referenciatípus (3.5), párhuzamos listák (3.6) |
| **Törzsfeladatok** | 8.1, 8.2, 8.3, 8.4, 8.5, 8.6 |
| **Becsült idő** | kb. 9 tanóra |
| **Forrás** | a 8.1, 8.2, 8.3 és 8.5 feladat, valamint az 1. gyakorló feladat Molnár Judit Zita feladatai alapján készült |

A 3.6-ban egy autó rendszáma és sebessége két külön listában volt, és könnyű volt összekeverni őket. Ebben a fejezetben saját **típust** készítesz: egy **osztályt** (class), amely egy dolog összes adatát egyben tartja. Egy termék neve, ára és készlete egy **objektumban** (object) van, és a program objektumok listájával dolgozik. Ez a fejezet az osztályt „adattartó dobozként” használja; a 18. fejezetben az objektum maga is vigyáz az adataira.

**Olvasnivaló a fejezethez** (csharptutorial.hu, *Helló C#! Helló Világ!*): [Osztály létrehozása](https://csharptutorial.hu/docs/hellovilag-hellocsharp/5-osztalyok-objektumok/osztaly-letrehozasa/), [Tulajdonságok](https://csharptutorial.hu/docs/hellovilag-hellocsharp/5-osztalyok-objektumok/tulajdonsagok/), [Konstruktor, példányosítás](https://csharptutorial.hu/docs/hellovilag-hellocsharp/5-osztalyok-objektumok/metodusok-konstruktor-peldanyositas/), [Az object osztály három felüldefiniálható metódusa](https://csharptutorial.hu/docs/hellovilag-hellocsharp/5-osztalyok-objektumok/az-object-osztaly-harom-feluldefinialhato-metodusa/).

---

## 8.1 Két termék

**Cél:** egy raktárprogram két termék adatait kéri be: név, egységár, készlet, szállító. Utána kiírja, melyik a drágább és mennyivel, melyikből kell rendelni (amelyikből 5-nél kevesebb van), és hogy ugyanaz-e a két termék szállítója (kis- és nagybetűtől függetlenül).

**Minta kimenet:**

<!-- színek: 13:1-36 sárga -->
```text
1. termék
  Név: «füzet»
  Egységár (Ft): «450»
  Készlet (db): «3»
  Szállító: «Bendegúz Bt.»
2. termék
  Név: «radír»
  Egységár (Ft): «180»
  Készlet (db): «12»
  Szállító: «bendegúz bt.»

A drágább: füzet, 270 Ft-tal.
Rendelni kell: füzet (készlet: 3 db)
Ugyanaz a szállító: igen
```

> **Új elem: osztály és tulajdonság**
>
> <!-- pdf-breakable -->
>
> ```csharp
> #nullable disable
> class Product
> {
>     public string Name { get; set; }
>     public int UnitPrice { get; set; }
>     public int Stock { get; set; }
>     public string Supplier { get; set; }
> }
> ```
>
> - Az **osztály** (class) egy saját típus terve: megmondja, milyen adatai vannak egy terméknek. A neve főnév, PascalCase, egyes számban (`Product`, nem `Products`).
> - Az adatok a **tulajdonságok** (property). A `{ get; set; }` azt jelenti: kiolvasható és átírható. A `public` szó miatt a `Program.cs` is eléri őket.
> - Az osztályból **objektumot** (példányt, instance) készítesz a `new` kulcsszóval. Egy osztályból tetszőleges számú objektum lehet; mindegyiknek saját adatai vannak.
>
> ```csharp
> Product pen = new()
> {
>     Name = "toll",
>     UnitPrice = 300,
>     Stock = 10,
>     Supplier = "Koma Kft.",
> };
> Console.WriteLine(pen.Name);    // a tulajdonság: objektum.Tulajdonság
> pen.Stock = 8;                  // átírható
> ```
>
> - A kapcsos zárójeles rész az **objektuminicializáló** (object initializer): létrehozáskor értéket ad a felsorolt tulajdonságoknak. Amit kihagysz, az a típus alapértékét kapja (szám: 0, szöveg: `null`).
> - A `new()` jelentése: a változó típusából (`Product`) tudja a fordító, mit kell létrehozni. Kiírva: `new Product { … }`; ez kell akkor is, ha az objektum egyből egy metódus `return` utasításába vagy egy listába kerül.
>
> Bővebben: [Osztályok](https://learn.microsoft.com/dotnet/csharp/fundamentals/types/classes), [Tulajdonságok](https://learn.microsoft.com/dotnet/csharp/programming-guide/classes-and-structs/properties), [Objektuminicializálók](https://learn.microsoft.com/dotnet/csharp/programming-guide/classes-and-structs/object-and-collection-initializers)

<!-- revízió: készül (képernyőkép: Add New Item ablak) -->

> **Új elem: egy osztály, egy fájl**
>
> Minden osztály a saját fájljába kerül, a fájl neve az osztály neve (`Product.cs`). Visual Studióban: *Solution Explorer → jobb klikk a projekten → Add → Class…*, a név `Product`.
>
> ![Helykitöltő: ide képernyőkép kerül az Add New Item ablakról (a Class sablon kijelölve, a név Product.cs).](img/placeholder-08-add-class.svg)
>
> - A fájl első sora itt is `#nullable disable`. Nélküle minden szöveges tulajdonságra figyelmeztetést kapsz: `CS8618: Non-nullable property 'Name' must contain a non-null value when exiting constructor.`
> - A Visual Studio a fájlba jellemzően egy `namespace ProjektNeve` sort (névteret) és az osztály elé `internal` szót is ír. A jegyzet mintái névtér nélkül készülnek: töröld a `namespace` sort (és ha kapcsos zárójeles, a hozzá tartozó zárójeleket). Ha meghagyod, a `Program.cs` elejére (a `#nullable disable` után) kell egy `using ProjektNeve;` sor, különben a `Product` nevet a fordító nem találja: `CS0246: The type or namespace name 'Product' could not be found`.
> - Az `internal` maradhat: a projekten belül ugyanúgy elérhető.

> **Jó tudni: a `Program.cs` és az osztályfájlok**
>
> - A fordító a projekt **összes** `.cs` fájljából egyetlen programot készít. Mindegy, melyik fájlban van egy osztály: a `Program.cs` külön hivatkozás nélkül látja a `Product.cs` osztályát.
> - A program a `Program.cs` első utasításánál indul. Osztályon kívül álló utasítás (legfelső szintű utasítás, 1.1) csak **egy** fájlban lehet. Ha a `Product.cs` fájlba az osztály elé egy `Console.WriteLine` sort írsz, a fordító szól: `CS8802: Only one compilation unit can have top-level statements.`
> - Osztályt a `Program.cs` végére is írhatsz, de csak az utasítások és a saját metódusaid **után**. A jegyzet „Mit ír ki?” kérdései és a kapott programok így férnek el egy fájlban. Ha az osztály kerül előre: `CS8803: Top-level statements must precede namespace and type declarations.`
> - Régebbi programokban és más sablonokban a fő program így néz ki: `class Program { static void Main(string[] args) { … } }`. Ez ugyanaz a program más formában: a `Program.cs` utasításaiból a fordító a háttérben éppen ilyen `Main` metódust készít. Innen van a hibakereső *Locals* ablakában látott `args` sor is (2.7).
>
> Bővebben: [Legfelső szintű utasítások](https://learn.microsoft.com/dotnet/csharp/fundamentals/program-structure/top-level-statements)

**Működés:**

1. Készítsd el a `Product` osztályt a fenti négy tulajdonsággal, külön fájlban.
2. A `Program.cs`-ben írj `Product ReadProduct(int number)` metódust: bekéri egy termék adatait (az árat és a készletet a `ReadInt` metódussal, 5.1), és egy új `Product` objektumot ad vissza (`return new Product { … };`).
3. Hívd meg kétszer, és az objektumok tulajdonságaival válaszolj a kérdésekre. Ha az árak egyformák, azt írd ki. A rendelési sor sárga (`WriteLineColored`, 5.1).
4. A rendelési határ (5) legyen konstans.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A minta kimenet bemenetei | a füzet 270 Ft-tal drágább; a füzetből kell rendelni; ugyanaz a szállító |
| `toll`, 300, 10, `Koma Kft.`; `ceruza`, 300, 8, `Tollhegy Bt.` | `A két termék egyforma árú.`, `Egyikből sem kell rendelni.`, `nem` |
| A `Product.cs` első sora nélkül | `CS8618` figyelmeztetések (a program lefut) |
| A szállítók összehasonlításánál nincs `ToLower` | a minta adataira `nem`: a `B` és a `b` különbözik |

**Továbbfejlesztési lehetőségek:**

- Írd ki a két termék készletének értékét (egységár × készlet), és hogy melyiké nagyobb.
- Írd ki a két terméket ár szerint növekvő sorrendben. Ha a második az olcsóbb, cseréld meg a két változót: `(first, second) = (second, first);` (5.4). Mit cserél meg ez a sor: a termékek adatait, vagy azt, hogy melyik változó melyik objektumra mutat? (A választ a 8.4 adja meg.)

---

## 8.2 Égitestek

**Cél:** a Naprendszer néhány égitestjének adatai (név, ami körül kering, keringési távolság km-ben, átmérő km-ben) a programban vannak. A program kiírja az égitestek számát és átlagos átmérőjét, a legnagyobb égitestet minden adatával, a bolygókat (a Nap körül keringőket), végül bekéri egy égitest nevét, és megszámolja, hány égitest kering körülötte a listában.

**Minta kimenet:**

<!-- színek: 3:1-80 sárga -->
```text
Égitestek száma: 17
Átlagos átmérő: 24 763 km
A legnagyobb: Jupiter (átmérő: 139 820 km, kering: Nap körül, 778 479 000 km-re)
A Nap körül keringők (bolygók):
  Merkúr
  Vénusz
  Föld
  Mars
  Jupiter
  Szaturnusz
  Uránusz
  Neptunusz
Melyik égitest holdjait számoljam? «Jupiter»
A listában 4 égitest kering körülötte.
```

Az adatok (név, ami körül kering, távolság km-ben, átmérő km-ben; kerekített értékek):

```text
Merkúr      Nap          57 909 000     4 879      Jupiter     Nap         778 479 000   139 820
Vénusz      Nap         108 209 000    12 104      Io          Jupiter         421 700     3 643
Föld        Nap         149 598 000    12 742      Európé      Jupiter         671 034     3 122
Hold        Föld            384 400     3 474      Ganümédész  Jupiter       1 070 412     5 268
Mars        Nap         227 939 000     6 779      Kallisztó   Jupiter       1 882 709     4 821
Phobosz     Mars              9 376        22      Szaturnusz  Nap       1 432 041 000   116 460
Deimosz     Mars             23 463        12      Titán       Szaturnusz    1 221 870     5 150
Uránusz     Nap       2 867 043 000    50 724      Neptunusz   Nap       4 514 953 000    49 244
Triton      Neptunusz       354 759     2 707
```

> **Új elem: konstruktor**
>
> ```csharp
> public CelestialBody(string name, string orbits, long distance, int diameter)
> {
>     Name = name;
>     Orbits = orbits;
>     Distance = distance;
>     Diameter = diameter;
> }
> ```
>
> - A **konstruktor** (constructor) az osztály különleges metódusa: a `new` hívja meg, és az új objektum adatait állítja be. A neve az osztály neve, visszatérési típusa nincs (`void` sem).
> - A paraméterek kisbetűsek (`name`), a tulajdonságok nagybetűsek (`Name`): `Name = name;` a paraméter értékét a tulajdonságba írja.
> - Használata: `new CelestialBody("Hold", "Föld", 384400, 3474)`. Az argumentumok sorrendje a paraméterek sorrendje. Rövidebb, mint az inicializáló, és nem lehet egy adatot kifelejteni: a hiányzó argumentum fordítási hiba (`CS7036`).
> - Ha egy osztályba nem írsz konstruktort, a fordító ad neki egy paraméter nélkülit: ez az **alapértelmezett konstruktor** (default constructor). A 8.1-ben ezt hívta a `new()`. Amint írsz egy sajátot, az alapértelmezett megszűnik: a `new CelestialBody { … }` ezután fordítási hiba (szintén `CS7036`). Válassz: konstruktor vagy inicializáló. A 09. fejezetben mindkettőt látod; azt, hogy egy osztálynak több konstruktora is lehet, a 19. fejezet mutatja meg.
> - A **távolság** `long`: a Neptunusz 4,5 milliárd km-re van, ez nem fér el `int`-ben (legfeljebb kb. 2,1 milliárd).
>
> Bővebben: [Konstruktorok](https://learn.microsoft.com/dotnet/csharp/programming-guide/classes-and-structs/constructors)

> **Jó tudni: csak olvasható tulajdonság.** Egy égitest neve a program futása alatt nem változik. Ha a tulajdonságból elhagyod a `set;` részt, **csak olvasható** lesz (read-only property):
>
> ```csharp
> public string Name { get; }
> ```
>
> Értéket ilyenkor egyedül a konstruktor adhat neki. Minden más értékadás fordítási hiba, az osztály saját metódusában is: `CS0200: Property or indexer 'CelestialBody.Name' cannot be assigned to -- it is read only`. Inicializálóval sem állítható be, ezért a csak olvasható tulajdonság és a konstruktor együtt jár. Amit a program később átír (készlet, kor, pontszám), az marad `{ get; set; }`. A jegyzet feladatai a 18. fejezetig többnyire `{ get; set; }` tulajdonságot írnak, mert az egyszerűbb; ott lesz szó arról, hogyan vigyáz egy objektum az adataira.

> **Új elem: a `ToString` felüldefiniálása**
>
> ```csharp
> public override string ToString()
> {
>     return $"{Name} (átmérő: {Diameter:N0} km, kering: {Orbits} körül, {Distance:N0} km-re)";
> }
> ```
>
> - Minden objektumnak van `ToString()` metódusa; ezt hívja a `Console.WriteLine(body)` és a string interpoláció (`$"{body}"`). Alapból csak a típus nevét adja: `CelestialBody`.
> - Az `override` (felüldefiniálás) azt jelenti: a saját változatod lép a helyébe. Így az objektum egyetlen szóval kiírható, minden adatával.
>
> Bővebben: [Object.ToString](https://learn.microsoft.com/dotnet/api/system.object.tostring)

**Működés:**

1. Készítsd el a `CelestialBody` osztályt a négy tulajdonsággal, a konstruktorral és a `ToString` felüldefiniálásával.
2. A `Program.cs`-ben hozd létre a listát gyűjteménykifejezéssel, minden elemet `new CelestialBody(…)` hívással.
3. Egy ciklusban: az átmérők összegzése és a legnagyobb átmérőjű **objektum** (6.5: a szélsőérték maga az objektum, kezdőértéke az első). A legnagyobb égitest sora sárga.
4. Kiválogatással írd ki a bolygók nevét, végül a bekért névre végezz megszámlálást (kisbetűsítve).

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A fenti adatok, `Jupiter` | 17 égitest, átlag 24 763 km; 8 bolygó; 4 hold |
| `Vénusz` | `A listában 0 égitest kering körülötte.` |
| A `ToString` nélkül | `A legnagyobb: CelestialBody` |
| `new CelestialBody("Merkúr", "Nap")` | fordítási hiba: `CS7036: There is no argument given that corresponds to the required parameter 'distance'…` |
| A `Name` tulajdonság `{ get; }`, és a `Program.cs` végére: `bodies[0].Name = "Ceres";` | fordítási hiba: `CS0200` (csak olvasható); a konstruktor továbbra is beállítja a nevet |
| A távolság `int` | fordítási hiba a Szaturnusznál, az Uránusznál és a Neptunusznál: a szám nem fér el `int`-ben |

**Továbbfejlesztési lehetőségek:**

- Írd ki a Jupiter holdjait távolság szerint növekvő sorrendben (a 7.4 buborékrendezése objektumlistán: a `Distance` alapján hasonlíts, és az objektumokat cseréld).
- Melyik hold kering a bolygójához a legközelebb?

> **Háttér: a teve és Pascal**
>
> A `CelestialBody` és a `Name` minden szava nagybetűvel kezdődik, a `name` paraméter kisbetűvel. A két írásmódnak neve is van. A **camelCase** (tevebetűs írás) a szó belsejében kiemelkedő nagybetűkről kapta a nevét: olyanok, mint a teve púpjai (`unitPrice`). A **PascalCase** a Pascal programozási nyelvre utal, amelynek programozói minden szót nagybetűvel kezdtek (`UnitPrice`).
>
> A PascalCase nevet a .NET tervezői adták. A 2000-es évek elején hosszan vitatkoztak arról, hogyan nevezzék el a keretrendszer sok ezer osztályát és metódusát, és a vitához nevet kellett adniuk az írásmódoknak. A csapat egyik kulcsembere Anders Hejlsberg volt, a C# tervezője, aki korábban a Turbo Pascalt készítette (1.2). A szabály, amelyet akkor rögzítettek, ma is él: típus, metódus és tulajdonság neve PascalCase, változóé és paraméteré camelCase.

---

## 8.3 Iskolai pályázat

**Cél:** egy városi pályázaton iskolák versenyeznek. Az iskolák pontszáma: létszám / 100 + tanulmányi átlag + 2 × matematikaátlag + 3 × informatikaátlag. A program kiírja az iskolák pontszámát táblázatosan, majd a nyertest. Ha holtverseny van, minden nyertest kiír, és azt is, mennyit kap egy iskola, ha az 1 000 000 Ft-os díjon egyenlően osztoznak.

**Minta kimenet:**

<!-- színek: 1:1-31 cián; 8:1-44 sárga -->
```text
Iskola                 Pontszám
Tölgyfa Gimnázium         30,50
Napfény Technikum         28,50
Platán Gimnázium          30,50
Szélmalom Technikum       29,75
Kékmadár Iskola           27,00
A legmagasabb pontszám: 30,50
Nyertes: Tölgyfa Gimnázium, Platán Gimnázium
Holtverseny: a díjon 2 iskola osztozik, iskolánként 500 000 Ft.
```

| Iskola | Létszám | Átlag | Matematika | Informatika |
|---|---|---|---|---|
| Tölgyfa Gimnázium | 600 | 4,0 | 3,5 | 4,5 |
| Napfény Technikum | 400 | 4,5 | 4,0 | 4,0 |
| Platán Gimnázium | 500 | 4,0 | 4,0 | 4,5 |
| Szélmalom Technikum | 750 | 3,75 | 3,25 | 4,0 |
| Kékmadár Iskola | 300 | 4,25 | 4,25 | 3,75 |

> **Új elem: metódus az osztályban**
>
> ```csharp
> public double Score()
> {
>     return Students / 100.0 + Average + 2 * MathAverage + 3 * ItAverage;
> }
> ```
>
> - Az osztály metódusa az objektum **saját** adataival dolgozik: a `Students`, az `Average` és a többi annak az iskolának a tulajdonsága, amelyikre meghívod: `school.Score()`.
> - Paramétert nem kell kapnia: amit tudnia kell, az az objektumban van. Ez a különbség az 5. fejezet metódusaihoz képest, amelyek mindent paraméterként kaptak.
> - Itt nincs `static`: a metódus egy-egy objektumhoz tartozik.
> - Azt az objektumot, amelyiken a metódus éppen dolgozik, a metóduson belül `this` néven is eléred: `this.Students` ugyanaz, mint a `Students`. Kiírni akkor kell, ha a metódus egy paramétere vagy változója ugyanazt a nevet viseli, mint az objektum adata. A jegyzet névadásával (`Name` a tulajdonság, `name` a paraméter) ilyen nem fordul elő, ezért a mintákban nem szerepel; mások kódjában gyakran látod.
> - A számolás egy helyen van; ha a képlet változik, csak itt kell átírni.

> **Jó tudni: számított tulajdonság.** Ha a metódus csak egy értéket számol a tulajdonságokból, tulajdonságként is leírhatod, `=>` jellel:
>
> ```csharp
> public double Score => Students / 100.0 + Average + 2 * MathAverage + 3 * ItAverage;
> ```
>
> Ilyenkor zárójel nélkül használod, mint bármelyik tulajdonságot: `school.Score`. Ha mégis zárójelet írsz (`school.Score()`), a fordító `CS1955` hibát ad (*Non-invocable member 'School.Score' cannot be used like a method*). A két alak ugyanazt az eredményt adja; a 09. fejezettől a számított tulajdonság a gyakoribb.

> **Jó tudni: dokumentációs megjegyzés (`///`)**
>
> Ha egy osztály vagy az osztály egy metódusa fölé három perjelet írsz, a Visual Studio kitölti a megjegyzés vázát:
>
> ```csharp
> /// <summary>
> /// A pályázati pontszám: létszám / 100 + átlag + 2 × matematika + 3 × informatika.
> /// </summary>
> /// <returns>A pontszám.</returns>
> public double Score()
> ```
>
> - A `<summary>` egy-két mondatban megmondja, **mit** ad a metódus (nem azt, hogyan számol). A paramétereket egy-egy `<param name="…">` sor, a visszatérési értéket a `<returns>` sor írja le.
> - Ez több, mint egy sima megjegyzés: a Visual Studio megmutatja a szövegét a kódkiegészítés listájában (1.2), és akkor is, ha az egeret a metódus neve fölé viszed. A beépített metódusok leírása, amelyet eddig olvastál, ugyanígy készült.
> - Osztályra és az osztály tagjaira való. A `Program.cs` végén álló metódusoknál (5. fejezet) nem működik; oda sima `//` megjegyzést írj (5.7).
> - Nem kell mindenhova: a `Name` tulajdonság vagy a `ToString` magától érthető. Oda írd, ahol a név nem mond el mindent: képlet, mértékegység, különleges eset.
>
> Bővebben: [Dokumentációs megjegyzések](https://learn.microsoft.com/dotnet/csharp/language-reference/xmldoc/), [A `this` kulcsszó](https://learn.microsoft.com/dotnet/csharp/language-reference/keywords/this)

**Működés:**

1. Készítsd el a `School` osztályt (név, létszám, három átlag) és a `Score()` metódust, fölötte dokumentációs megjegyzéssel.
2. Hozd létre a listát objektuminicializálókkal (a fenti táblázat).
3. Egy ciklusban írd ki a táblázatot, és keresd meg a legnagyobb pontszámot.
4. Kiválogatással gyűjtsd ki a legnagyobb pontszámú iskolák nevét, és írd ki őket. Holtversenynél a díj megosztását is. A fejléc cián, a nyertesek sora sárga.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A fenti adatok | két nyertes, 30,50 ponttal; 500 000 Ft iskolánként |
| A Platán informatikaátlaga 4,25 | egy nyertes (Tölgyfa Gimnázium), nincs holtverseny-sor |
| A képletben `Students / 100` | egész osztás: a Szélmalom 29,25 pontot kap a 29,75 helyett |
| A `Program.cs`-ben vidd az egeret a `Score` szó fölé | megjelenik a `<summary>` szövege |

A valós számok `==` összehasonlítása kockázatos (5.3). Itt működik, mert az adatok negyedekre végződnek, és ezeket a `double` pontosan ábrázolja. Általános esetben az eltérés abszolút értékét hasonlítsd egy kis számhoz.

**Továbbfejlesztési lehetőségek:**

- Írd ki az iskolákat pontszám szerint csökkenő sorrendben (2. gyakorló feladat).
- Az önkormányzat a matematika súlyát is változtatni akarja: a `Score` kapja meg paraméterként a két súlyt.

---

## 8.4 Ugyanaz vagy másik?

**Cél:** a 3.5 feladat folytatása saját osztállyal. Az alábbi program kiírja nyolc kérdés válaszát. Futtatás **előtt** írd le mindegyikre a tippedet, és indokold meg egy mondatban.

```csharp
#nullable disable
Product pen = new() { Name = "toll", UnitPrice = 300, Stock = 10 };
Product same = pen;
same.Stock = 0;
Console.WriteLine($"1. {pen.Stock}");

Product other = new() { Name = "toll", UnitPrice = 300, Stock = 0 };
Console.WriteLine($"2. {pen == same} {pen == other}");

List<Product> shelf = [pen];
shelf[0].UnitPrice = 350;
Console.WriteLine($"3. {pen.UnitPrice}");

Restock(pen, 20);
Console.WriteLine($"4. {pen.Stock}");

Replace(pen);
Console.WriteLine($"5. {pen.Name}");

Product nothing = null;
Console.WriteLine($"6. {nothing == null}");

int? weight = null;
Console.WriteLine($"7. {weight.HasValue}");
weight = 70;
Console.WriteLine($"8. {weight.HasValue} {weight}");
```

A program két metódusa a `Program.cs` végén áll; a `Product` osztály (`Name`, `UnitPrice`, `Stock`) külön fájlban van, mint a 8.1-ben.

```csharp
static void Restock(Product product, int amount)
{
    product.Stock += amount;
}

static void Replace(Product product)
{
    product = new Product { Name = "ceruza", UnitPrice = 120, Stock = 50 };
}
```

> **Új elem: a változó hivatkozást tárol; `null`**
>
> <!-- pdf-breakable -->
>
> - Az osztály **referenciatípus** (3.5): a `Product same = pen;` nem másol objektumot, hanem a második változó is ugyanarra az objektumra mutat. Amit az egyiken át módosítasz, a másikon át is látszik. Ugyanez igaz a listában tárolt objektumra: a lista hivatkozásokat tárol, nem másolatokat.
> - A metódus a hivatkozás **másolatát** kapja (5.5). A kapott objektumot módosíthatja, és ezt a hívó is látja (4. kérdés). Ha viszont a paraméterének új objektumot ad értékül (5. kérdés), azzal csak a saját másolatát állítja át: a hívó változója a régi objektumra mutat tovább.
> - Két objektum `==` összehasonlítása azt nézi, **ugyanaz** az objektum-e, nem azt, hogy egyformák-e az adataik.
> - A `null` azt jelenti: a változó nem mutat semmilyen objektumra. Osztály típusú változó lehet `null`; ha ilyenkor egy tulajdonságát kérdezed (`nothing.Name`), a program leáll: `NullReferenceException: Object reference not set to an instance of an object.`
> - Értéktípus (`int`, `double`, `bool`) nem lehet `null`: az `int n = null;` fordítási hiba (`CS0037`). Ha mégis jelezni kell, hogy „nincs érték” (a súlyt még nem mérték meg), a típus után `?` kerül: `int? weight = null;`. A `HasValue` megmondja, van-e értéke, a `Value` megadja (`weight.Value`).
>
> ![A program változói a futás végén: a pen és a same változó, valamint a shelf lista 0. eleme ugyanarra az objektumra hivatkozik; az other egy másik, ugyanolyan nevű objektumra; a nothing semmire.](img/fig-08-references.svg)
>
> Saját típus is lehet értéktípus: ez a struktúra (`struct`), a 11. fejezet témája.
>
> Bővebben: [Null értékű értéktípusok](https://learn.microsoft.com/dotnet/csharp/language-reference/builtin-types/nullable-value-types), [Null típus](https://csharptutorial.hu/docs/hellovilag-hellocsharp/5-osztalyok-objektumok/null-tipus/)

**Működés:**

1. Írd le a nyolc tippedet indoklással.
2. Készítsd el a projektet (`Product.cs`, `Program.cs`), és futtasd. Ahol tévedtél, keresd meg az ábrán, melyik változó melyik objektumra mutat.
3. Írd a `Console.WriteLine($"6. …")` sor után: `Console.WriteLine(nothing.Name);`. Mi történik?

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A program | `1. 0`, `2. True False`, `3. 350`, `4. 20`, `5. toll`, `6. True`, `7. False`, `8. True 70` |
| `nothing.Name` kiírása | `NullReferenceException` |
| `int n = null;` | fordítási hiba: `CS0037: Cannot convert null to 'int' because it is a non-nullable value type` |
| A `Replace` metódusban az értékadás helyett `product.Name = "ceruza";` | `5. ceruza`: most a kapott objektumot módosítja, nem a saját hivatkozását |

**Továbbfejlesztési lehetőségek:**

- Írj `Product Copy(Product original)` metódust, amely új objektumot ad vissza ugyanazokkal az adatokkal. Ellenőrizd, hogy a másolat módosítása nem hat az eredetire.
- Írj `bool SameData(Product a, Product b)` metódust, amely az adatokat hasonlítja össze.

> **Háttér: a „milliárd dolláros tévedés”**
>
> A `null` hivatkozást Tony Hoare brit informatikus vezette be 1965-ben, az ALGOL W nyelv tervezésekor. Egyszerűnek tűnt: ha egy hivatkozás éppen nem mutat semmire, legyen erre egy külön érték. Több mint negyven évvel később, egy 2009-es előadásán Hoare ezt a „milliárd dolláros tévedésének” nevezte: úgy becsülte, hogy a `null` miatt leálló programok azóta legalább ennyi kárt okoztak. (Hoare nevéhez fűződik a gyorsrendezés is; azzal a 27. fejezetben találkozol.)
>
> A hiba ma is gyakori, a C#-ban `NullReferenceException` a neve. A nyelv tervezői ezért 2019-ben (C# 8) beépítettek egy ellenőrzést: a fordító figyelmeztet, ha egy hivatkozás `null` lehet ott, ahol nem számítasz rá. Ezt az ellenőrzést kapcsolja ki a jegyzet programjainak első sora, a `#nullable disable`, hogy kezdőként ne kelljen minden figyelmeztetéssel foglalkoznod. A 8.1 `CS8618` figyelmeztetése is ebből az ellenőrzésből jön.

---

## 8.5 Árukészlet

**Cél:** egy papírbolt tíz termékének neve a programban van; az egységár (200–2000 Ft), a készlet (0–50 db) és a szállító (négy cég közül) véletlen, 2033-as maggal. A program kiírja a termékeket, a legolcsóbbat, az átlagárat, bekér egy szállítót, és megmondja, hány termék származik tőle. Végül kilistázza, miből kell rendelni (5 db alatti készlet), mennyit (a készlet 15 db-ra egészüljön ki), és kitől.

**Minta kimenet:**

<!-- színek: 16:1-14 cián; 17:3-43 sárga; 18:3-45 sárga; 19:3-38 sárga -->
```text
füzet           1671 Ft   17 db  Tollhegy Bt.
golyóstoll      1078 Ft    3 db  Bendegúz Bt.
radír           1650 Ft   18 db  Koma Kft.
vonalzó         1901 Ft    3 db  Papírsárkány Kft.
körző            597 Ft    7 db  Bendegúz Bt.
ceruza          1427 Ft   23 db  Koma Kft.
mappa           1481 Ft   25 db  Tollhegy Bt.
tűzőgép         1312 Ft   29 db  Koma Kft.
olló            1902 Ft    5 db  Tollhegy Bt.
ragasztó         831 Ft    4 db  Koma Kft.

A legolcsóbb: körző, 597 Ft
Átlagár: 1385 Ft
Szállító neve: «koma kft.»
Tőle származó termékek: 4 db
Rendelni kell:
  golyóstoll: 12 db, szállító: Bendegúz Bt.
  vonalzó: 12 db, szállító: Papírsárkány Kft.
  ragasztó: 11 db, szállító: Koma Kft.
```

> **Új elem: a tételek objektumlistán; konstans az osztályban**
>
> ```csharp
> Product cheapest = products[0];
> foreach (Product product in products)
> {
>     if (product.UnitPrice < cheapest.UnitPrice)
>     {
>         cheapest = product;
>     }
> }
> ```
>
> - A 06. fejezet tételei objektumlistán ugyanúgy működnek; a feltételben és az összegben a **tulajdonság** szerepel (`product.UnitPrice`). A szélsőértéknél magát az objektumot jegyezzük meg: utána minden adata elérhető.
> - Ami a termékre vonatkozó szabály, az az osztályba kerül: `public bool NeedsOrder()` és `public int OrderAmount()` metódus, a határok konstansként (`public const int MinStock = 5;`). Az osztályon kívül így éred el: `Product.MinStock`.
> - Az osztály metódusa hívhatja a saját másik metódusát: az `OrderAmount` a `NeedsOrder` eredményét használja.

**Működés:**

1. A `Product` osztály: a négy tulajdonság, a két konstans, a két metódus és a `ToString` (a név 14 karakteren balra, az ár és a készlet jobbra igazítva).
2. A `Program.cs`-ben a nevek és a szállítók tömbje; `foreach` ciklussal hozz létre minden névhez egy objektumot, és add a listához.
3. Írd ki a listát (`Console.WriteLine(product)`), majd: legolcsóbb, átlagár, megszámlálás a bekért szállítóra, végül kiválogatás a `NeedsOrder` alapján. A „Rendelni kell:” sor cián, a rendelendő tételek sárgák.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A 2033-as maggal, `koma kft.` | a minta kimenet |
| `Tollhegy Bt.` | `Tőle származó termékek: 3 db` |
| Az olló készlete 5 db | nem kell rendelni: a feltétel `Stock < MinStock` |
| A `NeedsOrder`-ben `<=` | az olló is felkerül a rendelési listára, 10 db-bal |

**Továbbfejlesztési lehetőségek:**

- Számold ki szállítónként a rendelés értékét (egységár × rendelt mennyiség).
- Írd ki a legnagyobb készletértékű terméket (4. gyakorló feladat).

---

## 8.6 Könyvtár

**Cél:** egy iskolai könyvtár kis programja. A könyvek (cím, szerző, kiadás éve) a programban vannak. Menüből választható: a könyvek listája sorszámmal és állapottal; kölcsönzés sorszám alapján; visszahozás; statisztika (hány könyv van kint és bent, melyiket kölcsönözték a legtöbbször); kilépés. Kikölcsönzött könyvet nem lehet újra kikölcsönözni, és csak kikölcsönzött könyvet lehet visszahozni.

**Minta kimenet** (részlet):

<!-- színek: 1:1-72 cián; 4:1-29 zöld; 6:1-72 cián; 9:1-34 piros; 11:1-72 cián; 14:1-31 piros; 24:1-72 cián -->
```text
1 – lista, 2 – kölcsönzés, 3 – visszahozás, 4 – statisztika, 0 – kilépés
Választás: «2»
Sorszám (1–6): «2»
Kikölcsönözve: Egri csillagok

1 – lista, 2 – kölcsönzés, 3 – visszahozás, 4 – statisztika, 0 – kilépés
Választás: «2»
Sorszám (1–6): «2»
Ez a könyv már ki van kölcsönözve.

1 – lista, 2 – kölcsönzés, 3 – visszahozás, 4 – statisztika, 0 – kilépés
Választás: «3»
Sorszám (1–6): «5»
Ez a könyv nincs kikölcsönözve.
…
Választás: «1»
1. Molnár Ferenc: A Pál utcai fiúk (1907) – kölcsönözve
2. Gárdonyi Géza: Egri csillagok (1899) – kölcsönözve
3. Madách Imre: Az ember tragédiája (1861)
4. Móricz Zsigmond: Légy jó mindhalálig (1920)
5. Jókai Mór: A kőszívű ember fiai (1869) – kölcsönözve
6. Fekete István: Tüskevár (1957)

1 – lista, 2 – kölcsönzés, 3 – visszahozás, 4 – statisztika, 0 – kilépés
Választás: «4»
Kint van: 3 könyv, bent: 3
Legtöbbször kölcsönözték: A Pál utcai fiúk (1 alkalommal)
```

Ez a fejezet záró feladata: osztály konstruktorral, `ToString`-gel és állapotot módosító metódusokkal, objektumlista, menü (2.8) és tételek.

**Működés:**

1. A `Book` osztály: `Title`, `Author`, `Year`, `IsBorrowed`, `BorrowCount`; konstruktor a címmel, a szerzővel és az évvel; `ToString` (kölcsönzött könyvnél ` – kölcsönözve` a végén).
2. `bool Borrow()`: ha a könyv kint van, `false`; különben kikölcsönzöttre állítja, növeli a számlálót, és `true`. `bool Return()` hasonlóan.
3. A `Program.cs`-ben a lista és a menü: `do`–`while` ciklus, benne `switch` utasítás. A sorszámot a `ReadInt` kéri be (1-től a könyvek számáig), a könyv a `books[sorszám - 1]`. A menü sora cián, a sikeres művelet üzenete zöld, az elutasításé piros.
4. A statisztika egy ciklusban: megszámlálás (kint lévők) és szélsőérték (legtöbbször kölcsönzött). Ha még senki nem kölcsönzött, azt írd ki.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Kölcsönzés: 2, 2; visszahozás: 5; kölcsönzés: 5, 1; lista; statisztika | a fenti kimenet |
| Elsőre a statisztika | `Kint van: 0 könyv, bent: 6`, `Még senki nem kölcsönzött.` |
| A `Borrow`-ban nincs `if (IsBorrowed)` vizsgálat | ugyanaz a könyv többször is „kikölcsönözhető”, a számláló minden alkalommal nő |
| Sorszám: `7` vagy `0` | a `ReadInt` újra kér |

**Továbbfejlesztési lehetőségek:**

- Új menüpont: keresés a szerző nevének részletére (`Contains`), a találatok sorszámmal (9. gyakorló feladat).
- A könyvtár tárolja, ki kölcsönözte a könyvet (`Reader` tulajdonság), és egy olvasó legfeljebb két könyvet vihet el egyszerre.

---

## Összefoglalás

- Osztály: saját típus, külön fájlban, első sora `#nullable disable`. Tulajdonság: `public string Name { get; set; }`; csak olvasható: `{ get; }` (értéket a konstruktor ad neki).
- A program a `Program.cs` utasításaival indul; osztály a projekt bármelyik fájljában lehet.
- Objektum: `new`. Inicializálóval: `new() { Name = "toll", Stock = 10 }`; konstruktorral: `new Book("Tüskevár", "Fekete István", 1957)`.
- Konstruktor: az osztály nevét viseli, nincs visszatérési típusa, a paramétereit a tulajdonságokba írja. Ha nem írsz konstruktort, a fordító ad egy paraméter nélkülit.
- `public override string ToString()`: az objektum szöveges alakja; a `Console.WriteLine(obj)` ezt hívja.
- Az osztály metódusa (nem `static`) az objektum saját adataival dolgozik: `school.Score()`, `book.Borrow()`. A `this` az az objektum, amelyiken a metódus éppen dolgozik.
- Dokumentációs megjegyzés: `/// <summary>…</summary>` az osztály vagy a metódus fölött; a Visual Studio megmutatja a szövegét.
- Objektumlista: `List<Product>`, és rajta a 06. fejezet minden tétele; szélsőértéknél az objektumot jegyezd meg.
- Az objektumváltozó hivatkozás: az értékadás nem másol, a `==` azt nézi, ugyanaz-e az objektum. A metódus a hivatkozás másolatát kapja: az objektumot módosíthatja, a hívó változóját nem állíthatja át.
- `null`: nincs objektum; tagjának elérése `NullReferenceException`. Értéktípusnál `int?` jelzi, hogy hiányozhat az érték.

A fejezet mintái egy programban (a `Pet` osztály a `Pet.cs` fájlban):

```csharp
#nullable disable
class Pet                                              // osztály: saját típus
{
    public string Name { get; }                        // csak olvasható tulajdonság
    public int Age { get; set; }                       // átírható tulajdonság

    public Pet(string name, int age)                   // konstruktor
    {
        Name = name;
        Age = age;
    }

    /// <summary>Kétévesnél fiatalabb-e az állat.</summary>
    public bool IsYoung() => Age < 2;                  // metódus az osztályban

    public override string ToString() => $"{Name} ({Age} éves)";   // szöveges alak
}
```

```csharp
#nullable disable
List<Pet> pets =
[
    new Pet("Bodri", 3),                               // példányosítás
    new Pet("Cirmi", 1),
    new Pet("Morzsa", 7),
];

Pet oldest = pets[0];                                  // szélsőérték objektumlistán
int young = 0;
foreach (Pet pet in pets)
{
    if (pet.Age > oldest.Age)
    {
        oldest = pet;
    }
    if (pet.IsYoung())
    {
        young++;
    }
}
Console.WriteLine($"Legidősebb: {oldest}");            // ToString hívódik
Console.WriteLine($"Fiatal: {young}");

Pet same = pets[1];                                    // referencia: ugyanaz az objektum
same.Age++;
Console.WriteLine($"{pets[1].Name} most {pets[1].Age} éves");
```

A program kimenete: `Legidősebb: Morzsa (7 éves)`, `Fiatal: 1`, `Cirmi most 2 éves`.

## Mit ír ki?

Előbb gondold végig papíron, utána futtasd le. A blokkok osztályai (`Counter`, `Pet`, `Ticket`) a kód alatt állnak; a `Program.cs` végén is lehetnek, az utasítások és a metódusok után.

**1.**

```csharp
Counter a = new() { Value = 1 };
Counter b = a;
b.Add(5);
Console.WriteLine($"A: {a.Value}");
Counter c = new() { Value = a.Value };
c.Add(1);
Console.WriteLine($"B: {a.Value} {c.Value}");
Console.WriteLine($"C: {a == b} {a == c}");
Console.WriteLine($"D: {c}");

class Counter
{
    public int Value { get; set; }
    public void Add(int amount)
    {
        Value += amount;
    }
}
```

**2.**

```csharp
List<Pet> pets = [new Pet("Bodri", 3), new Pet("Cirmi", 5), new Pet("Morzsa", 2)];
int oldest = 0;
for (int i = 1; i < pets.Count; i++)
{
    if (pets[i].Age > pets[oldest].Age)
    {
        oldest = i;
    }
}
Console.WriteLine($"A: {pets[oldest]}");
pets[2].Age++;
Console.WriteLine($"B: {pets[2].Age}");
Pet first = pets[0];
pets.RemoveAt(0);
Console.WriteLine($"C: {first} {pets.Count}");
```

A `Pet` osztály ugyanaz, mint az összefoglalásban, `IsYoung` nélkül.

**3.**

```csharp
Pet p = new("Bodri", 3);
Pet q = p;
q = new Pet("Cirmi", 1);
Console.WriteLine($"A: {p.Name} {q.Name}");
Grow(p);
Replace(p);
Console.WriteLine($"B: {p.Name} {p.Age}");
Pet t = null;
Console.WriteLine($"C: {t == null} {p == q}");
int? missing = null;
Console.WriteLine($"D: {missing.HasValue} {missing == null}");
missing = 0;
Console.WriteLine($"E: {missing.HasValue} {missing + 1}");

static void Grow(Pet pet)
{
    pet.Age++;
}

static void Replace(Pet pet)
{
    pet = new Pet("Morzsa", 7);
}
```

**4.**

```csharp
Ticket adult = new("felnőtt", 2400);
Ticket student = new("diák", 1200);
Console.WriteLine($"A: {adult}");
Console.WriteLine($"B: {adult.PriceFor(2) + student.PriceFor(3)}");
Console.WriteLine($"C: {student.PriceFor(Ticket.GroupSize)}");
student.Price = 1000;
Console.WriteLine($"D: {student} {student.PriceFor(1)}");
Ticket[] tickets = [adult, student, adult];
tickets[2].Price += 100;
Console.WriteLine($"E: {tickets[0].Price} {tickets[0] == tickets[2]}");

class Ticket
{
    public const int GroupSize = 10;

    public string Kind { get; }
    public int Price { get; set; }

    public Ticket(string kind, int price)
    {
        Kind = kind;
        Price = price;
    }

    public bool IsGroup(int count) => count >= GroupSize;

    public int PriceFor(int count)
    {
        int total = Price * count;
        if (IsGroup(count))
        {
            total = total * 90 / 100;
        }
        return total;
    }

    public override string ToString() => $"{Kind} jegy: {Price} Ft";
}
```

## Kapott program: bevásárlókosár

A `ch08-shopping-cart.cs` fájl a jegyzet `given-programs` mappájában van. Készíts új projektet, a program szövegét másold a `Program.cs` fájlba, és futtasd le, mielőtt bármit átírsz. Itt az osztály kivételesen a `Program.cs` végén áll, hogy a program egy fájlban legyen.

```csharp
// Kapott program a 8. fejezethez: bevásárlókosár.
// Az osztály itt a Program.cs végén áll, hogy egy fájlban legyen; a saját programodban tedd külön fájlba.
#nullable disable
List<CartItem> cart = [];
cart.Add(new CartItem { Name = "tej", Price = 459, Quantity = 2 });
CartItem bread = new() { Name = "kenyér", Price = 899, Quantity = 1 };
cart.Add(bread);
cart.Add(bread);
bread.Quantity = 2;

int total = 0;
foreach (CartItem item in cart)
{
    total += item.Price;
}
Console.WriteLine($"Tételek: {cart.Count}, fizetendő: {total} Ft");
Console.WriteLine($"Első tétel: {cart[0]}");
foreach (CartItem item in cart)
{
    Console.WriteLine($"{item.Name}: {item.Quantity} db");
}

class CartItem
{
    public string Name { get; set; }
    public int Price { get; set; }
    public int Quantity { get; set; }
}
```

**Előbb értsd meg:**

1. Miért `CartItem` az első tétel kiírása?
2. A kenyér kétszer szerepel, és mindkétszer 2 darabbal, pedig a `Quantity = 2` csak egyszer szerepel a programban, egyetlen változón. Hány `CartItem` objektum van valójában a kosárban? Rajzold le.
3. Mennyit kellene fizetni, ha a kosár azt tartalmazná, amit a vásárló gondol (2 tej, 2 kenyér)? Mi hiányzik az összegzésből?

**Módosítsd:**

1. Írd felül a `ToString`-et: `tej: 2 db × 459 Ft = 918 Ft`.
2. Írj `int Total()` metódust az osztályba (ár × mennyiség), és az összegzés ezt használja.
3. Írj `void AddToCart(List<CartItem> cart, string name, int price, int quantity)` metódust a `Program.cs`-be: ha a termék már a kosárban van (keresés név alapján), a mennyiségét növeli; ha nincs, új objektumot tesz a kosárba. A kosarat ezzel töltsd fel: tej 2, kenyér 1, kenyér 1, alma 3 (649 Ft).
4. A végén minden tételt a `ToString` alakjában írj ki.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Az eredeti program | `Tételek: 3, fizetendő: 2257 Ft`, `Első tétel: CartItem`, kétszer `kenyér: 2 db` |
| A módosított program | `Tételek: 3, fizetendő: 4663 Ft`; `kenyér: 2 db × 899 Ft = 1798 Ft` egyszer szerepel |

## Gyakorló feladatok

1. **Téglalapok.** Készíts `Rectangle` osztályt (`Width`, `Height`, `Left`, `Top`) `Area()` és `Perimeter()` metódussal. Hozz létre 5 véletlen méretű téglalapot (szélesség 1–40, magasság 1–20), írd ki az adataikat, és add meg a legnagyobb kerületűt és a legnagyobb területűt.
2. **Pályázat sorrendben.** A 8.3 iskoláit írd ki pontszám szerint csökkenő sorrendben (buborékrendezés az objektumlistán, 7.4).
3. **Holdak sorrendben.** A 8.2 égitestjei közül válogasd ki a Jupiter holdjait egy új listába, rendezd távolság szerint, és írd ki őket.
4. **Készletérték.** A 8.5 termékeihez írj `int StockValue()` metódust (egységár × készlet). Melyik termék készlete ér a legtöbbet? Szállítónként mennyi a készlet értéke? (Szállítónként: a szállítók tömbjén menj végig, és mindegyikre összegezz.)
5. **Diákok jegyei.** Készíts `Student` osztályt névvel és a jegyek listájával (`List<int> Grades { get; set; } = [];`), és `double Average()` metódussal. Hozz létre négy diákot jegyekkel, és írd ki a legjobb átlagút. Mi történik, ha egy diáknak nincs jegye?
6. **Dobókocka.** Készíts `Die` osztályt: `Sides` tulajdonság (alapból 6), `int Roll()` metódus, amely dob és meg is jegyzi a dobást (`LastRoll`), és `int RollCount` számláló. Dobj egy 6 és egy 20 oldalú kockával 10-10-szer.
7. **Hőmérők.** Készíts `Sensor` osztályt: a `Place` (hol van a hőmérő) csak olvasható, a konstruktor állítja be; a `Temperature` típusa `double?`, és `null`, amíg nem mértek. A `ToString` mért értéknél `Udvar: 21,5 °C`, hiányzó értéknél `Pince: nincs adat` alakot adjon. Hozz létre négy hőmérőt, kettőnek adj értéket, írd ki mindet, végül a mért értékek átlagát (csak azokét, amelyeknek van értéke).
8. **Névjegyek.** Készíts `Contact` osztályt (név, telefon, e-mail). A program kérjen be egy névrészletet, és írja ki az összes olyan névjegyet, amelynek nevében ez szerepel (kis- és nagybetűtől függetlenül); ha nincs találat, azt.
9. **Könyvtár, folytatás.** A 8.6 programját egészítsd ki keresés menüponttal (szerző nevének részlete), és a lista mutassa, hányszor kölcsönözték az egyes könyveket.
10. **Keresd meg!** Egy szöveg háromféleképpen lehet „üres”: `null`, nulla hosszú (`""`), vagy csak szóközökből áll. Nyisd meg a [String osztály](https://learn.microsoft.com/dotnet/api/system.string) leírását, és keresd meg azt a metódust, amelyik mindhárom esetre igazat ad, és a párját, amelyik a csupa szóköz szövegre hamisat. Próbáld ki mindkettőt a három esetre és egy valódi névre (nyolc kiírás). Utána írd át a 8. gyakorló feladat (Névjegyek) bekérését úgy, hogy üres névrészletre újra kérjen. Megjegyzésben írd a program elejére: miért nem jó ilyen ellenőrzésre a `text.Length == 0` feltétel, ha a `text` értéke `null`?

> **Vizsgaszemmel.**
>
> - **Egy sor = egy objektum:** a konzolos vizsgafeladat jellemzően egy adatfájl soraiból készít objektumlistát (09. fejezet). Az osztály tulajdonságai a fájl oszlopai, megfelelő típussal (szám `int` vagy `double`, igen/nem `bool`).
> - **Beszédes nevek:** az osztály neve egyes számú főnév (`Book`), a lista neve többes számú (`books`), a ciklusváltozó egyes számú (`book`).
> - **`ToString` már az elején:** ha megvan, egyetlen sorral kiírhatsz egy objektumot, és hibakereséskor is látod az adatait.
> - **Szélsőértéknél az objektum:** a legnagyobb értéket adó objektumot jegyezd meg, ne csak az értéket; a feladat jellemzően a hozzá tartozó többi adatot is kéri.

<!-- pdf-page-break -->

# 09 – Fájlkezelés: adatok beolvasása és mentése

| | |
|---|---|
| **Témakör** | szövegfájl beolvasása (`StreamReader`, `File.ReadAllLines`); a `data` mappa és a relatív útvonal; sor darabolása (`Split`) és átalakítása; objektumlista fájlból; tizedesjel és területi beállítás; dátum és idő (`DateTime`, `TimeSpan`); fájlba írás és hozzáfűzés (`StreamWriter`); karakterkódolás; kitekintő: mentés JSON-fájlba (`JsonSerializer`) |
| **Előfeltétel** | 08. fejezet: saját osztály, tulajdonság, konstruktor, számított tulajdonság, objektumlista; 06. fejezet: programozási tételek ciklussal, megszámlálás szótárral; 05. fejezet: `WriteLineColored`; 04. fejezet: `Split`, `Trim`; 03. fejezet: `List<T>` |
| **Törzsfeladatok** | 9.1, 9.2, 9.3, 9.5, 9.6 |
| **Becsült idő** | kb. 11 tanóra |
| **Forrás** | a 9.8 feladat Molnár Judit Zita feladata alapján készült |

Eddig minden adatot a billentyűzetről kértél be, vagy beírtál a programba. Egy valódi program adatai fájlban vannak: a program elindul, beolvassa őket, dolgozik velük, és az eredményt gyakran fájlba is menti. Ebben a fejezetben ezt a három lépést tanulod meg. A vizsgafeladatok konzolos része jellemzően ezzel kezdődik: ha a beolvasás nem megy, a többi részfeladathoz hozzá sem tudsz kezdeni.

A fejezet feladataiban a kérdésekre még **ciklussal** válaszolsz (összegzés, megszámlálás, szélsőérték: 06. fejezet). A 12. fejezettől ugyanezeket a kérdéseket LINQ-val egy sorban írod majd le; ahhoz viszont már biztos kézzel kell beolvasnod. Ha a fájl hiányzik vagy hibás, a program egyelőre leáll: a 10. fejezetben megtanulod, hogyan kezeld ezt.

**Olvasnivaló a fejezethez** (csharptutorial.hu, *Helló C#! Helló Világ!*): [Fájlkezelés bevezető](https://csharptutorial.hu/docs/hellovilag-hellocsharp/9-fajl-es-konyvtar-kezeles/fajlkezeles-bevezeto/), [Szöveges fájlkezelés](https://csharptutorial.hu/docs/hellovilag-hellocsharp/9-fajl-es-konyvtar-kezeles/szoveges-fajlkezeles-textreader-es-writer-segitsegevel/), [Fájlok kezelése](https://csharptutorial.hu/docs/hellovilag-hellocsharp/9-fajl-es-konyvtar-kezeles/fajlok-kezelese/), [Encoding](https://csharptutorial.hu/docs/hellovilag-hellocsharp/9-fajl-es-konyvtar-kezeles/encoding/), [Dátumok kezelése, formázása](https://csharptutorial.hu/docs/hellovilag-hellocsharp/3-alkalmazaskeszites-alapjai/datumok-kezelese-formazasa/), [Globalizáció](https://csharptutorial.hu/docs/hellovilag-hellocsharp/3-alkalmazaskeszites-alapjai/globalizacio/).

**A minta kimenetekről.** A keretes blokk azt mutatja, ami a konzolon megjelenik. «Így» jelöljük, amit **te** gépelsz be. A kiírásnak nem kell betűre egyeznie, de a számoknak és a neveknek igen.

**Az adatfájlok.** A fejezet minden fájlja a jegyzet `data` mappájában van. A nevek kitaláltak, az adatok véletlenszerűek; néhány sort szándékosan úgy állítottunk be, hogy a tipikus hibák kiderüljenek (a `data\README.md` felsorolja, melyik sor mit tesztel).

---

## 9.1 Kórustagok

**Cél:** az iskolai kórus névsora a `choir.txt` fájlban van, soronként egy névvel. A program beolvassa a neveket egy listába, kiírja, hányan vannak, és sorszámozva felsorolja őket.

**Minta kimenet:**

<!-- színek: 1:1-24 cián -->
```text
A kórusnak 12 tagja van.
 1. Antal Boróka
 2. Bartos Levente
 3. Csernus Hanga
 ...
11. Kádár Lilla
12. Lantos Vince
```

> **Új elem: a `data` mappa és az útvonal**
>
> 1. A Solution Explorerben kattints jobb gombbal a projektre: *Add → New Folder*, a neve `data`.
> 2. Másold bele a `choir.txt` fájlt (Fájlkezelőből áthúzhatod a mappára).
> 3. A fájl helyét a `Program.cs` elején, **egyetlen helyen** add meg, konstansban:
>
> ```csharp
> const string FilePath = "..\\..\\..\\data\\choir.txt";
> ```
>
> A program nem a projekt mappájából fut, hanem a `bin\Debug\net10.0` mappából. A `..` azt jelenti: egy mappával feljebb. Háromszor feljebb lépve a projekt mappájába jutsz, ott van a `data`. Ez a **relatív útvonal** (relative path): ott is működik, ahová a projektet később másolod. Az `C:\Users\…` kezdetű **abszolút útvonal** (absolute path) csak a te gépeden jó, ezért soha ne használd.
>
> A `\` jel a szövegben különleges, ezért duplán kell írni (`\\`). Ugyanez rövidebben, `@` jellel: `@"..\..\..\data\choir.txt"`. A kettő ugyanazt jelenti; a jegyzet az elsőt használja.
>
> **Jó tudni:** ez az útvonal akkor jó, ha a programot Visual Studióból indítod. Ha parancssorból, a projekt mappájában a `dotnet run` paranccsal futtatod, a program a projekt mappájából fut, és onnan az útvonal egyszerűen `data\\choir.txt`.

> **Új elem: beolvasás soronként (`StreamReader`)**
>
> ```csharp
> #nullable disable
> const string FilePath = "..\\..\\..\\data\\choir.txt";
>
> List<string> names = [];
> using StreamReader reader = new(FilePath);
> while (!reader.EndOfStream)
> {
>     names.Add(reader.ReadLine());
> }
> ```
>
> - A `StreamReader` megnyitja a fájlt olvasásra. A `using` gondoskodik róla, hogy a végén a fájl be is záródjon, akkor is, ha közben hiba történik.
> - A `ReadLine()` mindig a **következő** sort adja vissza, a sorvége jel nélkül.
> - Az `EndOfStream` akkor igaz, ha a fájl elfogyott. A ciklus addig megy, amíg van még sor.
> - A `#nullable disable` sor kikapcsolja a fordító `null`-figyelmeztetéseit ebben a fájlban. A `ReadLine()` elvileg „semmit” (`null`) is visszaadhatna, ha a fájl végén túl olvasnál; ezt az `EndOfStream` vizsgálat zárja ki.
>
> Bővebben: [StreamReader](https://learn.microsoft.com/dotnet/api/system.io.streamreader), [using deklaráció](https://learn.microsoft.com/dotnet/csharp/language-reference/statements/using), [Szöveges fájlkezelés](https://csharptutorial.hu/docs/hellovilag-hellocsharp/9-fajl-es-konyvtar-kezeles/szoveges-fajlkezeles-textreader-es-writer-segitsegevel/)

**Működés:**

1. Hozd létre a `data` mappát, és másold bele a `choir.txt` fájlt. Nyisd meg Visual Studióban, és nézd meg, mi van benne.
2. Olvasd be a neveket egy `List<string>` listába a fenti minta szerint.
3. Írd ki, hány tagja van a kórusnak (a lista `Count` tulajdonsága). A sor cián (`WriteLineColored`, 5.1).
4. Írd ki a neveket sorszámozva. A sorszám két karakter széles legyen, jobbra igazítva: `{i + 1,2}`.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Futtatás | 12 tag, az első Antal Boróka, az utolsó Lantos Vince |
| A fájlnevet átírod `chor.txt`-re | a program leáll: `FileNotFoundException`, az üzenetben ott a teljes útvonal, ahol a fájlt kereste |
| A `data` helyett `adat` mappát írsz | `DirectoryNotFoundException`: nem a fájl, hanem a mappa hiányzik |
| Az útvonalból kihagysz egy `..\\` részt | `DirectoryNotFoundException`: a program a `bin` mappában keresi a `data` mappát |
| A `choir.txt` közepére beszúrsz egy üres sort, és mentesz | 13 „tag”: az üres sor is sor |

**Továbbfejlesztési lehetőségek:**

- A program az üres sorokat hagyja ki (`if (line != "")`).
- Kérj be egy nevet, és írd ki, tagja-e a kórusnak, és ha igen, hányadik a névsorban.
- Írd ki a leghosszabb nevet és azt, hány tagnak kezdődik a vezetékneve ugyanazzal a betűvel, mint a tiéd.

> **Háttér: miért fordított a perjel?**
>
> A webcímekben és a Unix-rendszereken (Linux, macOS) a mappákat sima perjel választja el: `data/choir.txt`. A Windows fordított perjele történeti örökség. Az MS-DOS első változata (1981) még nem ismert mappákat, a `/` jellel pedig a parancsok kapcsolóit jelölte (`DIR /W`). Amikor a 2.0-s változat 1983-ban bevezette a mappákat, a `/` már foglalt volt, ezért az elválasztó a hozzá leginkább hasonlító jel lett: a `\`. A Windows ezt örökölte.
>
> Elválasztóként a Windows a `/` jelet is elfogadja: a `"../../../data/choir.txt"` útvonal ugyanúgy működik, és ugyanez az alak Linuxon és macOS-en is jó. A Windows és a Visual Studio viszont mindenhol `\` jelet mutat, ezért a jegyzet is ezt használja.

---

## 9.2 Vízhőmérséklet

**Cél:** a strand úszómestere július első három hetében minden reggel megmérte a tó vizének hőmérsékletét. A `pool-temperatures.txt` első sora egy cím, utána soronként egy mérés áll, tizedes**ponttal**. A program kiírja a címet, a mérések számát, az átlagot, a legalább 24 fokos reggelek számát és a legmelegebb reggelt.

**Minta kimenet:**

<!-- színek: 1:1-70 cián; 5:1-42 sárga -->
```text
Tóparti strand, a víz hőmérséklete reggel 8 órakor, 2026. július 1–21.
Mérések száma: 21
Átlag: 24,2 °C
Legalább 24 fokos reggelek: 12
A legmelegebb reggel: július 10. (26,3 °C)
```

> **Új elem: minden sor egyszerre (`File.ReadAllLines`)**
>
> ```csharp
> string[] lines = File.ReadAllLines(FilePath);
> ```
>
> Egyetlen utasítás megnyitja a fájlt, minden sorát beolvassa egy `string[]` tömbbe, és be is zárja. A `lines[0]` az első sor, a `lines.Length` a sorok száma. Kis fájlnál ez a legrövidebb megoldás; a `StreamReader` akkor jobb, ha a sorokat egyenként, eltérő módon kell feldolgozni.
>
> Bővebben: [File.ReadAllLines](https://learn.microsoft.com/dotnet/api/system.io.file.readalllines)

> **Új elem: tizedespont a fájlban, tizedesvessző a gépen**
>
> A fájlban `22.5` áll. A magyar beállítású Windowson a tizedesjel a vessző, ezért a `double.Parse("22.5")` hibával leáll (`FormatException`). Mondd meg a programnak, hogy a szöveg **nem** a gép beállítása szerint íródott:
>
> ```csharp
> using System.Globalization;
>
> double value = double.Parse(line, CultureInfo.InvariantCulture);
> ```
>
> Az `InvariantCulture` a „semleges” beállítás: a tizedesjel a pont. Így a program bármilyen nyelvű gépen ugyanazt olvassa ki a fájlból. A kiírásnál nincs teendőd: a konzolra a gép beállítása szerint, vesszővel kerül a szám, ahogy magyarul megszoktuk.
>
> Sok helyen ezt látod helyette: `double.Parse(line.Replace('.', ','))`. Magyar gépen működik, máshol hibás eredményt ad, ezért a jegyzet az `InvariantCulture` megoldást használja.
>
> Bővebben: [CultureInfo.InvariantCulture](https://learn.microsoft.com/dotnet/api/system.globalization.cultureinfo.invariantculture), [Globalizáció](https://csharptutorial.hu/docs/hellovilag-hellocsharp/3-alkalmazaskeszites-alapjai/globalizacio/)

**Működés:**

1. Olvasd be a fájlt `File.ReadAllLines` segítségével. Az első sor a cím: tedd el egy változóba.
2. A többi sort alakítsd `double` értékké, és gyűjtsd egy `List<double>` listába. A ciklus az 1 indextől indul.
3. Számold ki ciklussal az átlagot, a legalább 24 fokos reggelek számát és a legmelegebb reggel **indexét**. A határ legyen konstans: `const double WarmLimit = 24;`.
4. A legmelegebb reggel napja az index plusz 1. Ha két reggel egyformán meleg volt, az elsőt írd ki.
5. Az átlagot és a hőmérsékletet egy tizedesjegyre írd ki: `{average:F1}`. A cím cián, a legmelegebb reggel sora sárga (`WriteLineColored`, 5.1).

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Futtatás | 21 mérés (nem 22: a cím nem mérés), átlag 24,2 °C |
| Legalább 24 fokos reggelek | 12; a 6. napon pontosan 24,0 fok volt, az is beleszámít (`>=`) |
| A legmelegebb reggel | július 10. (26,3 °C); 11-én ugyanennyi volt, de az első a 10. |
| Az `InvariantCulture` paramétert kitörlöd | `FormatException` az első mérésnél (magyar beállítású gépen) |
| A ciklust a 0 indextől indítod | `FormatException`: a cím nem szám |

**Továbbfejlesztési lehetőségek:**

- Írd ki a leghidegebb reggelt is, és a két szélsőérték különbségét.
- Hány olyan reggel volt, amikor melegebb volt a víz, mint előző nap? (Szomszédos elemek összehasonlítása: a ciklus az 1 indextől indul.)
- Írd ki hetenként (1–7., 8–14., 15–21. nap) az átlagot.

---

## 9.3 Társasjátékok

**Cél:** a társasjátékklub nyilvántartása a `boardgames.csv` fájlban van. Egy sor egy játék: cím, legkevesebb és legtöbb játékos, játékidő percben, ár forintban, értékelés. A program a sorokból **objektumokat** készít, és öt kérdésre válaszol.

A fájl eleje:

```text
Cim,MinFo,MaxFo,Perc,Ar_Ft,Ertekeles
Kincses Sziget,2,4,45,8990,7.8
Várépítők,2,5,90,14990,8.4
```

**Minta kimenet:**

```text
1. Játékok száma: 16
2. A legdrágább: Űrkikötő (1–4 fő, 120 perc, 21 990 Ft, 8,9)
3. Ketten is játszható: 12 játék
4. Átlagos értékelés: 7,46
5. Legfeljebb egyórás játékok:
   Kincses Sziget (45 perc)
   Sárkányvadászok (60 perc)
   Betűvihar (20 perc)
   ...
   Mesterdetektív (60 perc)
```

> **Új elem: CSV-fájl, egy sorból egy objektum**
>
> A **CSV** (comma-separated values) olyan szövegfájl, amelyben egy sor egy rekord, a mezőket pedig elválasztójel (itt vessző) választja el. Az első sor többnyire **fejléc**: a mezők nevét tartalmazza, adatot nem.
>
> A beolvasás mindig ugyanaz a négy lépés:
>
> ```csharp
> List<Game> games = [];
> using StreamReader reader = new(FilePath);
> reader.ReadLine();                                   // 1. a fejléc átugrása
> while (!reader.EndOfStream)                          // 2. amíg van sor
> {
>     string[] parts = reader.ReadLine().Split(',');   // 3. darabolás
>     games.Add(new Game                               // 4. objektum a darabokból
>     {
>         Title = parts[0],
>         MinPlayers = int.Parse(parts[1]),
>         MaxPlayers = int.Parse(parts[2]),
>         Minutes = int.Parse(parts[3]),
>         Price = int.Parse(parts[4]),
>         Rating = double.Parse(parts[5], CultureInfo.InvariantCulture),
>     });
> }
> ```
>
> A kapcsos zárójeles rész az **objektuminicializáló** (object initializer, 8.1): a `new` után rögtön értéket ad a felsorolt tulajdonságoknak. A `parts` tömb elemei szövegek; ami szám, azt át kell alakítani (`int.Parse`, `double.Parse`).
>
> Ezt a mintát tanuld meg kívülről. A vizsgafeladatok jellemzően ezzel kezdődnek, csak az osztály és a mezők mások.
>
> Bővebben: [objektuminicializáló](https://learn.microsoft.com/dotnet/csharp/programming-guide/classes-and-structs/object-and-collection-initializers), [Object initializer](https://csharptutorial.hu/docs/hellovilag-hellocsharp/5-osztalyok-objektumok/object-initializer/)

**Működés:**

1. Készíts `Game` osztályt külön fájlban, hat tulajdonsággal: `Title`, `MinPlayers`, `MaxPlayers`, `Minutes`, `Price`, `Rating`. A fájl fejléce magyar, a tulajdonságok neve angol.
2. Írd felül a `ToString()` metódust, hogy a minta 2. sorában látható alakot adja. Az ár ezres tagolással: `{Price:N0}`.
3. Olvasd be a fájlt egy `List<Game>` listába a fenti minta szerint.
4. Válaszolj ciklussal az öt kérdésre:
   - hány játék van a nyilvántartásban;
   - melyik a legdrágább (holtversenynél az első);
   - hány játék játszható ketten (a 2 a legkevesebb és a legtöbb játékos közé esik, a határokat is beleértve);
   - mennyi az értékelések átlaga két tizedesjegyre;
   - melyek a legfeljebb 60 perces játékok.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Játékok száma | 16 (17, ha a fejlécet is beolvastad volna, de akkor a program már az `int.Parse("MinFo")` hívásnál leáll) |
| A legdrágább | Űrkikötő, 21 990 Ft; a Szüret ugyanennyibe kerül, de később áll a fájlban |
| Ketten is játszható | 12 játék; a Lovagi Torna (2–2 fő) is közte van |
| Legfeljebb egyórás | 11 játék; a pontosan 60 perces Sárkányvadászok és Mesterdetektív is |
| A `Split(',')` helyett `Split(';')` | `IndexOutOfRangeException`: a sor egyetlen darab maradt, `parts[1]` nincs |
| A `reader.ReadLine();` fejlécsort kitörlöd | `FormatException`: a `MinFo` nem szám |

**Továbbfejlesztési lehetőségek:**

- Kérd be a játékosok számát, és sorold fel, mely játékok játszhatók ennyien.
- Írd ki a legjobb értékelésű játékot, amely legfeljebb 10 000 Ft-ba kerül.
- Írd ki, mennyibe kerülne az összes játék együtt, és mennyi az átlagár.

---

## 9.4 Piaci árak

**Cél:** a termelői piac árlistáját kézzel gépelték, ezért a `market-prices.csv` fájl „piszkos”: nincs fejléce, az elválasztó pontosvessző, az ár tizedes**vesszővel** áll, néhol fölösleges szóközök vannak, és üres sor is akad benne. A program ennek ellenére hibátlanul beolvassa, táblázatosan kiírja, és három kérdésre válaszol.

A fájl egy részlete:

```text
paprika;kg;1190;nem
újhagyma ; csomó ; 349,9 ; igen
tojás;db;89,5;igen
alma;kg;549;igen

burgonya;kg;399,9;nem
```

**Minta kimenet:**

```text
Termékek száma: 11
paradicsom      899,50 Ft/kg
paprika       1 190,00 Ft/kg
újhagyma        349,90 Ft/csomó bio
tojás            89,50 Ft/db    bio
...
Bio termékek száma: 6
A kilóra mért termékek átlagára: 1 568,34 Ft/kg
A legolcsóbb kilós termék: burgonya (399,90 Ft/kg)
```

> **Új elem: a fájl nem mindig szabályos**
>
> Mielőtt beolvasol egy fájlt, **nyisd meg, és nézd meg**. Négy dolgot ellenőrizz:
>
> | Mit nézel? | Mit teszel? |
> |---|---|
> | Van-e fejléc? | Ha van, egy `ReadLine()` átugorja; ha nincs, az a sor már adat. |
> | Mi az elválasztó? | Azt kapja a `Split`: `','`, `';'`, `'\t'` (tabulátor) vagy `' '`. |
> | Mi a tizedesjel? | Pont: `CultureInfo.InvariantCulture`. Vessző: `new CultureInfo("hu-HU")`. |
> | Vannak-e üres sorok, fölösleges szóközök? | Az üres sort kihagyod, a darabokra `Trim()` kerül. |
>
> A `Trim()` levágja a szöveg elejéről és végéről a szóközöket. Számnál a `Parse` enélkül is boldogul (`int.Parse(" 12 ")` jó), szövegnél viszont nem mindegy: `" igen" == "igen"` hamis.
>
> Ha a tizedesvesszős számot a gép beállítására bízod (`decimal.Parse("899,5")`), magyar gépen működik, angol beállításún viszont 8995 lesz belőle, mert ott a vessző ezres tagoló. A `new CultureInfo("hu-HU")` mindenhol ugyanazt adja.
>
> Bővebben: [String.Trim](https://learn.microsoft.com/dotnet/api/system.string.trim), [CultureInfo](https://learn.microsoft.com/dotnet/api/system.globalization.cultureinfo)

> **Új elem: konstruktor, amely egy sort kap**
>
> A darabolás az osztályba is kerülhet: a konstruktor (8.2) megkapja a fájl egy sorát, és maga szedi szét.
>
> ```csharp
> public MarketItem(string line)
> {
>     string[] parts = line.Split(';');
>     Name = parts[0].Trim();
>     Unit = parts[1].Trim();
>     Price = decimal.Parse(parts[2].Trim(), new CultureInfo("hu-HU"));
>     IsOrganic = parts[3].Trim() == "igen";
> }
> ```
>
> A főprogramban a beolvasás így egy sor: `items.Add(new MarketItem(line));`. Mindkét megoldás jó: az objektuminicializálónál a főprogram tudja, hogyan néz ki a fájl, itt az osztály. Egy programon belül válaszd az egyiket, és maradj annál.
>
> Ha minden adatot a konstruktor állít be, a tulajdonságok lehetnek csak olvashatók (`public string Name { get; }`, 8.2): a beolvasott adatot így később semmi nem írhatja át.
>
> A pénzösszegeket **`decimal`** típusban tároljuk: a `double` a tizedes törteket csak közelítőleg ábrázolja, a `decimal` pontosan. A `decimal` literál végére `m` betű kerül: `899.5m`.
>
> Bővebben: [decimal típus](https://learn.microsoft.com/dotnet/csharp/language-reference/builtin-types/floating-point-numeric-types), [konstruktor](https://learn.microsoft.com/dotnet/csharp/programming-guide/classes-and-structs/constructors)

**Működés:**

1. Készíts `MarketItem` osztályt: `Name`, `Unit` (mértékegység), `Price` (`decimal`), `IsOrganic` (`bool`: a negyedik mező `igen` vagy `nem`). A konstruktor egy sort kap, a tulajdonságok csak olvashatók.
2. A főprogram olvassa be a fájlt. Az üres sorokat hagyja ki: `if (line.Trim() != "")`.
3. Írd ki a termékek számát, majd táblázatosan a termékeket: a név 12 karakteren balra (`{item.Name,-12}`), az ár 10 karakteren jobbra, két tizedesjeggyel és ezres tagolással (`{item.Price,10:N2}`), a bio termékek sora végén `bio` felirat.
4. Egyetlen ciklussal számold ki: hány bio termék van; mennyi a **kilóra mért** termékek átlagára; melyik a legolcsóbb kilós termék.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Termékek száma | 11 (a fájlnak 12 sora van, egy üres) |
| Az `újhagyma` sora | a név után nincs fölösleges szóköz, a mértékegység `csomó`, a sor végén `bio` |
| Bio termékek | 6 |
| A kilós termékek átlagára | 1 568,34 Ft/kg (hat termék átlaga, nem mind a tizenegyé) |
| A legolcsóbb kilós termék | burgonya (399,90 Ft/kg); a tojás olcsóbb, de darabra megy |
| Az üres sor kihagyását kitörlöd | `IndexOutOfRangeException`: az üres sorban nincs `parts[1]` |
| A `Trim()` hívásokat kitörlöd | a bio termékek száma 6 helyett 4: az újhagyma és a méz sorában `" igen"` áll, az pedig nem egyenlő az `"igen"` szöveggel. Hibaüzenet nincs, csak rossz eredmény |

**Továbbfejlesztési lehetőségek:**

- A felhasználó megadja, mennyi pénze van; a program felsorolja, mely kilós termékekből tud legalább egy kilót venni.
- Írd ki a bio és a nem bio kilós termékek átlagárát külön.
- Számold meg, és írd ki, hány üres sort hagyott ki a program.

> **Háttér: vessző helyett pontosvessző**
>
> A CSV neve szerint vesszővel tagolt fájl (comma-separated values), mégis sok magyar CSV-fájlban pontosvessző áll. Az ok a tizedesvessző: ha a `899,5` számban vessző van, a vessző nem lehet egyúttal a mezők határa is. A magyar beállítású Windowsban ezért a listaelválasztó jel a pontosvessző, és az Excel ezzel menti a CSV-fájlt. Ugyanaz a táblázat egy angol beállítású gépről vesszővel és tizedesponttal kerül a fájlba.
>
> A formátum régebbi a személyi számítógépeknél, kötelező szabványa mégsincs: az RFC 4180 jelű leírás (2005) csak a leggyakoribb szokásokat foglalja össze. Ezért kell minden CSV-fájlt megnézni, mielőtt beolvasod.

---

## 9.5 Szerszámkölcsönző

**Cél:** a szerszámkölcsönző őszi forgalma a `rentals.csv` fájlban van: azonosító, eszköz, a kiadás és a visszahozás napja, napidíj. A kölcsönzés díját **megkezdett naponként** számolják: aki hétfőn viszi el és szerdán hozza vissza, három napot fizet; aki még aznap visszahozza, egyet.

A fájl eleje:

```text
Azonosito,Eszkoz,Kiadas,Visszahozas,NapiDij_Ft
K101,ütvefúró,2026-09-03,2026-09-03,3500
```

**Minta kimenet:**

```text
1. Kölcsönzések száma: 20
2. Összes bevétel: 351 000 Ft
3. A leghosszabb kölcsönzés: K111, parkettacsiszoló, 8 nap (2026. 10. 12. – 2026. 10. 19.)
4. Októberben kiadott eszközök: 8
5. Hétvégén visszahozott eszközök:
   K103 utánfutó (09. 13., vasárnap)
   K106 magasnyomású mosó (09. 26., szombat)
   ...
6. Melyik napot nézzük (éééé-hh-nn)? «2026-10-01»
   K107 láncfűrész
   K108 csempevágó
```

> **Új elem: dátum (`DateTime`) és időtartam (`TimeSpan`)**
>
> A dátumot ne szövegként és ne három külön számként tárold: a `DateTime` típus ismeri a naptárat (hány napos a hónap, mi a szökőév, milyen napra esik egy dátum).
>
> ```csharp
> DateTime pickedUp = DateTime.Parse("2026-10-12");
> DateTime returned = new(2026, 10, 19);         // számokból: év, hónap, nap
>
> TimeSpan difference = returned - pickedUp;     // két dátum különbsége: időtartam
> int days = difference.Days;                     // 7
> ```
>
> | Mit szeretnél? | Hogyan? |
> |---|---|
> | szövegből dátum | `DateTime.Parse(text)`; az `2026-10-12` és a `2026.10.12.` alakot is érti |
> | a dátum részei | `date.Year`, `date.Month`, `date.Day` |
> | a hét napja | `date.DayOfWeek == DayOfWeek.Saturday` |
> | összehasonlítás | `<`, `<=`, `==`, `>` ugyanúgy, mint a számoknál |
> | napok hozzáadása | `date.AddDays(7)` (új dátumot ad vissza, az eredetit nem módosítja) |
> | a mai nap | `DateTime.Today` |
> | kiírás | `{date:yyyy. MM. dd.}`, `{date:MM. dd., dddd}` (a `dddd` a nap neve: `hétfő`) |
>
> A formátumban a nagy `MM` a hónap, a kis `mm` a perc. Ha összekevered, a program nem áll le, csak rossz számot ír ki.
>
> Bővebben: [DateTime](https://learn.microsoft.com/dotnet/api/system.datetime), [egyéni dátumformátumok](https://learn.microsoft.com/dotnet/standard/base-types/custom-date-and-time-format-strings), [Dátumok kezelése, formázása](https://csharptutorial.hu/docs/hellovilag-hellocsharp/3-alkalmazaskeszites-alapjai/datumok-kezelese-formazasa/)

**Működés:**

1. Készíts `Rental` osztályt: `Id`, `Tool`, `PickedUp`, `Returned` (mindkettő `DateTime`), `DailyFee`.
2. Az osztály két **számított tulajdonságot** is kap (08. fejezet): `Days` (a megkezdett napok száma) és `Fee` (a fizetendő díj). Gondold végig: ha valaki még aznap visszahozza az eszközt, a két dátum különbsége 0 nap, pedig egy napot fizet.
3. Olvasd be a fájlt egy `List<Rental>` listába.
4. Válaszolj az 1–5. kérdésre: a kölcsönzések száma; az összes bevétel; a leghosszabb kölcsönzés (holtversenynél az első); hány eszközt adtak ki októberben; mely eszközöket hozták vissza szombaton vagy vasárnap.
5. A 6. kérdésnél a felhasználó megad egy napot; a program felsorolja, mely eszközök voltak aznap kölcsönben (a kiadás és a visszahozás napját is beleértve). Ha egy sem: `Ezen a napon minden eszköz bent volt.` A bemenetet `DateTime.TryParse` ellenőrizze; ha nem dátum, piros sorban: `Ez nem dátum.` (`WriteLineColored`, 5.1)

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Összes bevétel | 351 000 Ft |
| A leghosszabb kölcsönzés | K111, 8 nap (10. 12. – 10. 19.); a K113 is 8 napos, de később áll |
| A `Days` képletéből kihagyod a `+ 1`-et | a bevétel kevesebb lesz, a leghosszabb kölcsönzés 7 napos, az aznap visszahozott eszköz díja 0 Ft |
| Hétvégi visszahozás | nyolc eszköz: K103, K106, K110, K112, K114, K116, K117, K119 |
| `2026-10-01` | K107 láncfűrész és K108 csempevágó |
| `2026-10-19` | a K111 parkettacsiszoló köztük van: a visszahozás napja még beleszámít (`<=`) |
| `2026-09-04` | `Ezen a napon minden eszköz bent volt.` |
| `holnap` | `Ez nem dátum.` |

**Továbbfejlesztési lehetőségek:**

- Írd ki, melyik eszközfajta hozta a legtöbb bevételt. (A bevételt eszközönként szótár gyűjtheti: a kulcs az eszköz neve, az érték az összeg; 6.7.)
- Írd ki, a hét melyik napján adták ki a legtöbb eszközt (egy hételemű tömb számlálónak; az index: `(int)date.DayOfWeek`).
- Hány napig állt a raktárban a láncfűrész két kölcsönzés között?

> **Háttér: a kétjegyű évszám ára**
>
> A múlt század programjai az évszámnak sokszor csak az utolsó két számjegyét tárolták: a tárhely drága volt, és a `74` egyértelműen 1974-et jelentett. A kilencvenes években derült ki, mekkora gond ez. A `00` évet a programok 1900-nak értették volna: egy 1999-ben kiadott és 2000-ben visszahozott eszköz kölcsönzése mínusz 99 évig tartott volna. A hiba „a 2000. év problémája” (Y2K) néven vált ismertté, és a világ cégei, hivatalai éveken át javították a programjaikat, hogy az ezredforduló baj nélkül teljen el.
>
> A tanulság ma is áll: a dátum ne szöveg és ne néhány számjegy legyen, hanem dátum típusú adat. A `DateTime` az 1. év első napjától a 9999. év utolsó napjáig minden napot ismer.

---

## 9.6 Mentés fájlba

**Cél:** a klub pénztárosa a 9.3 feladat nyilvántartásából külön fájlt kér a legfeljebb 8000 Ft-os játékokról, ugyanabban a formában, mint az eredeti. A program minden futásáról egy sort jegyez a `log.txt` naplóba is.

**Minta kimenet:**

<!-- színek: 2:1-37 zöld -->
```text
Beolvasva: 16 játék
Mentve: 7 játék ide: budget-games.csv
```

A létrejövő `budget-games.csv` eleje:

```text
Cim,MinFo,MaxFo,Perc,Ar_Ft,Ertekeles
Betűvihar,2,8,20,4990,6.5
Piaci Nap,2,4,30,6490,7.0
```

> **Új elem: írás fájlba (`StreamWriter`)**
>
> ```csharp
> using StreamWriter writer = new(TargetFile);
> writer.WriteLine(header);
> foreach (Game game in games)
> {
>     writer.WriteLine($"{game.Title},{game.Price}");
> }
> ```
>
> - A `StreamWriter` ugyanúgy ír a fájlba, ahogy a `Console` a képernyőre: `WriteLine` és `Write`.
> - Ha a fájl még nincs meg, létrejön. Ha megvan, **kérdés nélkül felülíródik**.
> - Hozzáfűzéshez (a régi tartalom megmarad, az új sor a végére kerül): `new(LogFile, append: true)`.
> - A `using` itt is ugyanaz, mint a 9.1 feladatban: gondoskodik a fájl bezárásáról. Íráskor ez nem kényelmi kérdés. A `StreamWriter` előbb a memóriában gyűjti a sorokat, és csak bezáráskor írja ki mindet. `using` nélkül a fájl üres maradhat (próbáld ki!).
> - Ez a `using` a program végén zárja be a fájlt. Ha egy fájlt még futás közben újra meg akarsz nyitni (például visszaolvasnád, amit mentettél), a `using` után **blokk** kell, és a fájl a blokk záró kapcsos zárójelénél bezáródik:
>
> ```csharp
> using (StreamWriter writer = new(TargetFile))
> {
>     …
> }
> ```
>
> A fájl a `data` mappába kerül, mert az útvonal oda mutat. A Solution Explorerben a `data` mappán jobb klikk → *Open Folder in File Explorer*, ott megtalálod.
>
> Bővebben: [StreamWriter](https://learn.microsoft.com/dotnet/api/system.io.streamwriter), [using utasítás](https://learn.microsoft.com/dotnet/csharp/language-reference/statements/using)

> **Új elem: tizedesjel íráskor**
>
> Beolvasáskor megmondtad, hogy a fájlban pont a tizedesjel. Íráskor ugyanez kell, különben a magyar gép vesszőt ír:
>
> ```csharp
> string rating = game.Rating.ToString("F1", CultureInfo.InvariantCulture);   // "6.5"
> ```
>
> Enélkül a sor így nézne ki: `Betűvihar,2,8,20,4990,6,5`. Ez hét mező hat helyett, a fájlt a saját programod sem tudná visszaolvasni.

> **Új elem: karakterkódolás**
>
> A fájl bájtokból áll; a **karakterkódolás** (encoding) mondja meg, melyik bájt melyik betű. A .NET alapértelmezése az UTF-8: ebben minden magyar ékezetes betű elfér, és a `StreamReader`, a `StreamWriter` is ezt használja. Ezért új fájlnál nincs teendőd.
>
> Régi magyar fájlok gyakran Windows-1250 kódolásúak. Ha ilyet olvasol UTF-8-ként, az ékezetes betűk helyén `�` jelenik meg (`Bor�ka`). Ilyenkor a kódolást meg kell adni:
>
> ```csharp
> using System.Text;
>
> Encoding.RegisterProvider(CodePagesEncodingProvider.Instance);   // a program elején, egyszer
> using StreamReader reader = new(FilePath, Encoding.GetEncoding(1250));
> ```
>
> Az első sor nélkül a .NET nem ismeri az 1250-es kódlapot (`NotSupportedException`). A jegyzet minden adatfájlja UTF-8, ezekhez ez nem kell.
>
> Bővebben: [Encoding](https://learn.microsoft.com/dotnet/api/system.text.encoding), [Encoding](https://csharptutorial.hu/docs/hellovilag-hellocsharp/9-fajl-es-konyvtar-kezeles/encoding/)

**Működés:**

1. Új projektet készíts; a `Game` osztályt és a beolvasást a 9.3 feladatból vedd át. A fejlécsort most ne dobd el, hanem tedd el egy változóba.
2. A három fájl útvonala és az árhatár legyen konstans. A mappa külön konstans, a fájlnevek hozzáfűzve: `const string DataFolder = "..\\..\\..\\data\\";`.
3. Írd a `budget-games.csv` fájlba a fejlécet, majd a legfeljebb 8000 Ft-os játékokat, ugyanolyan sorrendben és formában, mint az eredeti fájlban. Közben számold, hány játékot mentettél.
4. A `log.txt` fájl végére fűzz egy sort: a futás időpontja (`DateTime.Now`), az árhatár és a mentett játékok száma.
5. Írd ki a konzolra, hány játékot olvastál be, és hányat mentettél. A mentésről szóló sor zöld (`WriteLineColored`, 5.1).

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Futtatás | 16 beolvasva, 7 mentve |
| A `budget-games.csv` megnyitva | fejléc és 7 sor; az Erdei Ösvény (pontosan 8000 Ft) benne van, a Gyémántbánya (8001 Ft) nincs |
| Az értékelés a fájlban | `6.5`, ponttal; minden sorban 6 mező |
| A programot háromszor futtatod | a `budget-games.csv` ugyanaz marad (felülírás), a `log.txt` három soros (hozzáfűzés) |
| A `budget-games.csv` fájlt adod meg a 9.3 programjának | hibátlanul beolvassa: 7 játék |
| Az `append: true` paramétert kitörlöd | a `log.txt` mindig egysoros |
| A mentésnél elhagyod a `using` szót (`StreamWriter writer = new(TargetFile);`) | a fájl létrejön, de üres maradhat |

**Továbbfejlesztési lehetőségek:**

- Az árhatárt a felhasználó adja meg; a fájl neve tartalmazza a határt (`games-under-8000.csv`).
- A mentett fájl új, hetedik oszlopot kap: az egy játékosra jutó ár a legnagyobb létszámnál, egész forintra kerekítve.
- A program a végén olvassa vissza a mentett fájlt, és írja ki, hány sora van (`File.ReadAllLines`).

> **Háttér: kocsi vissza, soremelés**
>
> A `WriteLine` a sor végére láthatatlan sorvégjelet ír. Windowson ez két karakter, és mindkettő az írógépek korából maradt ránk: a *kocsi vissza* (carriage return, CR, a 13-as kód) a sor elejére vitte vissza az írófejet, a *soremelés* (line feed, LF, a 10-es kód) egy sorral továbbította a papírt. A távgépíróknak mindkét parancs kellett, és az MS-DOS, majd a Windows megtartotta a párost (C#-szövegben `\r\n`). A Unix egyszerűsített: ott a sor végén egyedül az LF áll (`\n`), és így van ez ma Linuxon és macOS-en is.
>
> A `ReadLine` és a `File.ReadAllLines` mindkét változatot érti, ezért a programodnak mindegy, milyen gépen készült a fájl. A Windows Jegyzettömbje viszont csak 2018 óta jeleníti meg helyesen a Unix-sorvégű fájlokat: korábban az egész fájl egyetlen hosszú sornak látszott benne.

---

## 9.7 Mentés JSON-ba (kitekintő)

**Cél:** kitekintés. A klub honlapját készítő csapat a játékok adatait nem CSV-, hanem **JSON**-fájlban kéri, mert a weboldalak ezt a formátumot értik. A program a 9.3 feladat nyilvántartását a `games.json` fájlba menti, majd ellenőrzésül vissza is olvassa.

**Minta kimenet:**

<!-- színek: 2:1-18 zöld -->
```text
Beolvasva a CSV-fájlból: 16 játék
Mentve: games.json
Visszaolvasva a JSON-fájlból: 16 játék
Az első: Kincses Sziget (2–4 fő, 45 perc, 8 990 Ft, 7,8)
Az utolsó: Szüret (1–5 fő, 90 perc, 21 990 Ft, 8,6)
```

A létrejövő `games.json` eleje:

```json
[
  {
    "Title": "Kincses Sziget",
    "MinPlayers": 2,
    "MaxPlayers": 4,
    "Minutes": 45,
    "Price": 8990,
    "Rating": 7.8
  },
  {
    "Title": "Várépítők",
```

> **Új elem: a JSON formátum**
>
> A **JSON** ugyanúgy szövegfájl, mint a CSV, de minden adat mellett ott áll a **neve** is, a szerkezetet pedig zárójelek mutatják:
>
> | Jel | Jelentése |
> |---|---|
> | `{ … }` | egy objektum: `"név": érték` párok, vesszővel elválasztva |
> | `[ … ]` | lista: értékek (itt objektumok), vesszővel elválasztva |
> | `"Kincses Sziget"` | szöveg, mindig idézőjelben; a nevek is idézőjelben állnak |
> | `8990`, `7.8` | szám, idézőjel nélkül; a tizedesjel **mindig** pont |
> | `true`, `false`, `null` | logikai érték, illetve „nincs érték” |
>
> A sortörés és a behúzás csak az olvasót segíti, a programnak nem számít. Fejléc nincs, mert minden objektum megnevezi a saját adatait. Ezért a JSON-fájl hosszabb, mint a CSV; cserébe a mezők sorrendje nem számít, és egy adat értéke újabb objektum vagy lista is lehet.

> **Új elem: sorosítás (`JsonSerializer`)**
>
> <!-- pdf-breakable -->
>
> Objektumokból szöveget készíteni: ez a **sorosítás** (serialization). A szövegből újra objektumokat: ez a visszaalakítás (deserialization). A CSV-nél mindkettőt te írtad meg (`Split`, `Parse`, a sor összefűzése); a JSON-hoz a .NET kész eszközt ad.
>
> ```csharp
> using System.Text.Json;
>
> string json = JsonSerializer.Serialize(games);                        // a listából szöveg
> File.WriteAllText(JsonFile, json);                                    // a szöveg a fájlba
>
> string text = File.ReadAllText(JsonFile);                             // a fájl egyetlen szövegként
> List<Game> loaded = JsonSerializer.Deserialize<List<Game>>(text);     // a szövegből lista
> ```
>
> - A `JsonSerializer` az osztály **nyilvános tulajdonságaival** dolgozik: a fájlba a nevük kerül, visszaolvasáskor pedig a név alapján jut minden érték a helyére. Nincs `Split`, nincs `Parse`, és a tizedesjellel sem kell törődnöd.
> - A `Deserialize` után csúcsos zárójelben adod meg, milyen típust kérsz vissza: itt játékok listáját.
> - A `File.WriteAllText` egy szöveget ír a fájlba (ha a fájl megvan, felülírja), a `File.ReadAllText` a teljes fájlt egyetlen szövegként adja vissza. A `File.ReadAllLines` (9.2) rokonai: a fájlt maguk nyitják meg és zárják be, ezért nem kell hozzájuk `using`. Sorok tömbjét ugyanígy a `File.WriteAllLines` írja ki.
> - A visszaolvasáshoz az osztálynak olyannak kell lennie, mint a `Game`: a tulajdonságai beállíthatók (`set`), és paraméter nélkül is létrehozható (8.2).
>
> Beállítás nélkül az egész lista egyetlen hosszú sor, az ékezetes betűk helyén pedig a kódjuk áll (az `á` helyett `\u00E1`). Ez is szabályos JSON, visszaolvasva ugyanazt adja, de ember nehezen olvassa. Két beállítás segít:
>
> ```csharp
> using System.Text.Encodings.Web;
> using System.Text.Unicode;
>
> JsonSerializerOptions options = new()
> {
>     WriteIndented = true,                                       // sortörések és behúzás
>     Encoder = JavaScriptEncoder.Create(UnicodeRanges.All),      // az ékezetes betűk betűként
> };
> string json = JsonSerializer.Serialize(games, options);
> ```
>
> Bővebben: [JSON sorosítás C#-ban](https://learn.microsoft.com/dotnet/standard/serialization/system-text-json/how-to), [JsonSerializer](https://learn.microsoft.com/dotnet/api/system.text.json.jsonserializer), [a JSON leírása (angolul)](https://www.json.org/json-en.html)

**Működés:**

1. Új projektet készíts; a `Game` osztályt és a CSV beolvasását a 9.3 feladatból vedd át. Az útvonalak konstansok, a mappa külön konstans (9.6).
2. Írd ki, hány játékot olvastál be.
3. Sorosítsd a listát a két beállítással, és írd a szöveget a `games.json` fájlba. A mentésről szóló sor zöld (`WriteLineColored`, 5.1).
4. Nyisd meg a `games.json` fájlt Visual Studióban, és vesd össze a `boardgames.csv` fájllal.
5. Olvasd vissza a fájlt egy **másik** listába, és írd ki az elemszámát, az első és az utolsó elemét. Ha a két lista elemszáma egyezik, és a két játék adatai is stimmelnek, a mentés jó.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Futtatás | 16 játék beolvasva, 16 visszaolvasva; az első a Kincses Sziget, az utolsó a Szüret |
| A `games.json` megnyitva | 130 sor: játékonként nyolc, az elején és a végén egy-egy szögletes zárójel |
| A Piaci Nap értékelése a fájlban | `7`, nem `7.0` és nem `7,0`: a szám a legrövidebb alakjában, tizedesponttal kerül a fájlba. Visszaolvasva a program ugyanúgy `7,0`-t ír ki |
| A `Serialize` hívásból kihagyod az `options` paramétert | a fájl egyetlen sor, a `Várépítők` helyén `V\u00E1r\u00E9p\u00EDt\u0151k` áll; a program kimenete mégis ugyanaz |
| A mentés két sorát megjegyzésbe teszed, a fájlban az első `"Title"` nevet átírod `"Titel"`-re, és újra futtatsz | nincs hibaüzenet, de az első játék címe üres: az `Az első:` felirat után rögtön a zárójel következik. A program nem talált `Title` nevű adatot, az ismeretlen `Titel` adatot pedig szó nélkül kihagyta |
| A fájlban kitörölsz egy sor végi vesszőt | `JsonException`. Az üzenet végén a `LineNumber` azt a sort adja meg, ahol az olvasás elakadt (a hiányzó vessző utáni sort), és 0-tól számoz |
| A `Game` osztályból kitörlöd a `ToString()` metódust | a fájl ugyanaz marad: a metódus nem adat, nem kerül a fájlba (a konzolon viszont a két játék helyén csak a típus neve áll: `Game`) |

**Továbbfejlesztési lehetőségek:**

- Ha a `games.json` már létezik (`File.Exists(JsonFile)`), a program ne a CSV-fájlból, hanem abból dolgozzon.
- Mentsd JSON-fájlba a 9.5 feladat kölcsönzéseit is. Nézd meg a fájlban, milyen alakban áll a dátum, és azt, hogy a számított `Days` és `Fee` tulajdonság is belekerült.
- Mentsd JSON-fájlba a 9.4 feladat termékeit, majd próbáld visszaolvasni őket. Miért nem sikerül?

> **Háttér: a felfedezett formátum**
>
> A JSON neve a *JavaScript Object Notation* rövidítése: a jelölés a JavaScript nyelvből való, ahol az objektumokat a programban is így írják le. Douglas Crockford amerikai programozó a 2000-es évek elején ismerte fel, hogy ugyanez a jelölés adatok küldésére is kiváló; nevet adott neki, és leírta a szabályait. Saját szavai szerint a formátumot nem feltalálta, hanem felfedezte, hiszen már létezett. A teljes leírás elfér egyetlen weboldalon.
>
> A JSON néhány év alatt háttérbe szorította a nála bonyolultabb XML-t a weboldalak és a kiszolgálók közötti adatcserében. Ma szinte minden webes szolgáltatás ezen a nyelven „beszél”, és a programok beállításait is gyakran JSON-fájl tárolja.

---

## 9.8 Hívásnapló

*(a 2006-os emelt szintű informatikaérettségi „Telefonszámla” feladata alapján, új történettel és adatokkal)*

**Cél:** záró feladat. Egy kisvállalkozás szeptemberi kimenő hívásai a `calls.csv` fájlban vannak: a hívott szám, a hívás kezdete és vége. A program kiszámolja a havi telefonszámlát, és részletes számlát ment fájlba.

A fájl eleje:

```text
Hivott,Kezdet,Veg
06 20 000 0101,2026-09-01 06:59:59,2026-09-01 07:00:59
```

A díjszabás:

- A szolgáltató **megkezdett perceket** számol: a 61 másodperces hívás 2 perc, az 59 másodperces 1 perc.
- **Csúcsidő** a 7:00:00 és 17:59:59 között **kezdett** hívás; a hívás vége nem számít.
- **Mobilszám**, ami `06 20`, `06 30` vagy `06 70` előtaggal kezdődik; minden más vezetékes. A `06 1` előtagú vezetékes szám budapesti, a többi vidéki.

| Percdíj | csúcsidőben | csúcsidőn kívül |
|---|---|---|
| mobil | 35,50 Ft | 12,35 Ft |
| vezetékes | 17,25 Ft | 5,00 Ft |

**Minta kimenet:**

```text
1. feladat: 40 hívás
2. feladat: mobil: 27, budapesti vezetékes: 7, vidéki vezetékes: 6
3. feladat: összesen 5:13:21 (óra:perc:másodperc)
4. feladat: a leghosszabb hívás: 06 20 000 0404, 09. 14. 09:15:00, 1:00:00
5. feladat: csúcsidőben 20, csúcsidőn kívül 20 hívás indult
6. feladat: a fizetendő díj 7 120,85 Ft, kerekítve 7 121 Ft
7. feladat: a részletes számla elkészült: bill.txt
```

A `bill.txt` eleje és vége:

```text
2026-09-01 06:59:59;06 20 000 0101;mobil;1;12,35
2026-09-01 16:48:45;06 62 000 111;vidéki;1;17,25
...
Összesen;7120,85
```

> **Új elem: időpont és időtartam másodpercre**
>
> A `DateTime` az időpontot is tárolja: a `DateTime.Parse("2026-09-01 06:59:59")` érték `Hour`, `Minute` és `Second` része is lekérdezhető.
>
> Két időpont különbsége `TimeSpan`. Kétféle adata van, és könnyű összekeverni őket:
>
> | Egy 26 óra 5 perc 7 másodperces időtartamra | Érték |
> |---|---|
> | `span.Days`, `span.Hours`, `span.Minutes`, `span.Seconds` | 1, 2, 5, 7: az időtartam **részei** |
> | `span.TotalHours`, `span.TotalMinutes`, `span.TotalSeconds` | 26,085…, 1565,116…, 93 907: az **egész** időtartam egyetlen mértékegységben |
>
> A megkezdett percek száma: az összes másodperc osztva 60-nal, **felfelé** kerekítve.
>
> ```csharp
> int billedMinutes = (int)Math.Ceiling(duration.TotalSeconds / 60);
> ```
>
> A `TotalSeconds` `double`, ezért az osztás valós. Egész osztással (`61 / 60`) az eredmény 1 lenne, és a kerekítésnek már nem volna mit felfelé kerekítenie.
>
> Az időtartamok össze is adhatók: `total += call.Duration;` (a kezdőérték `TimeSpan.Zero`). A kiírásnál a `{span:h\\:mm\\:ss}` formátum a napokat elhagyja, ezért 24 óránál hosszabb összegnél az órákat magad számold: `(int)total.TotalHours`. Időtartam (`TimeSpan`) formátumában a kettőspont elé `\\` kell; időpontnál (`DateTime`, `TimeOnly`) nem: ott `{start:HH:mm}` is jó.
>
> Bővebben: [TimeSpan](https://learn.microsoft.com/dotnet/api/system.timespan), [Math.Ceiling](https://learn.microsoft.com/dotnet/api/system.math.ceiling)

> **Jó tudni: számított tulajdonság több utasítással.** A `=>` jel után egyetlen kifejezés állhat (8.3). Ha a számításhoz elágazás kell, a tulajdonság törzset kap: a `get` blokkja olyan, mint egy paraméter nélküli metódus törzse, az értéket `return` adja vissza. A használata nem változik: `call.Type`, zárójel nélkül.
>
> ```csharp
> public string Type
> {
>     get
>     {
>         string type = "vidéki";
>         if (Number.StartsWith("06 20 ") || …)
>         {
>             type = "mobil";
>         }
>         // a budapesti számokhoz még egy ág kell
>         return type;
>     }
> }
> ```

**Működés:**

1. Készíts `Call` osztályt: `Number`, `Start`, `End`. A számolást számított tulajdonságok végzik: `Duration` (időtartam), `BilledMinutes` (megkezdett percek), `IsPeak` (csúcsidős-e), `Type` (`mobil`, `budapesti` vagy `vidéki`), `MinuteRate` (percdíj), `Fee` (a hívás díja). A `Type` és a `MinuteRate` kiszámításához elágazás kell (lásd a fenti „Jó tudni” dobozt). A díjak `decimal` típusúak.
2. Olvasd be a fájlt, és írd ki a hívások számát.
3. Egyetlen ciklussal számold ki a 2–6. feladat adatait: a hívások száma típusonként; a hívások teljes időtartama; a leghosszabb hívás; a csúcsidőben és azon kívül indított hívások száma; a fizetendő díj fillérre és egész forintra kerekítve.
4. A 7. feladatban írd a `bill.txt` fájlba hívásonként: a kezdés időpontja, a hívott szám, a típus, a számlázott percek és a díj két tizedesjegyre, pontosvesszővel elválasztva. Az utolsó sor az összesítés.
5. Az előtag vizsgálatánál a szóközt is írd ki: `Number.StartsWith("06 1 ")`. Enélkül a `06 10 …` kezdetű vidéki szám is budapestinek számítana.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A hívások típusa | mobil 27, budapesti 7, vidéki 6 (összesen 40) |
| Az első hívás (06:59:59-kor kezdődött, 07:00:59-kor ért véget) | csúcsidőn kívüli, mert a kezdés számít; pontosan 60 másodperc, ez 1 perc (nem 2): 12,35 Ft |
| A 07:00:00-kor kezdett, 61 másodperces hívás | csúcsidős, 2 perc |
| A 17:59:59-kor és a 18:00:00-kor kezdett hívás | az első csúcsidős, a második nem; a 18:00:00-s 59 másodperces, 1 perc |
| Az éjfélen átnyúló hívás | az időtartama helyes: a `DateTime` a napot is tárolja |
| A pontosan egyórás hívás | 60 perc, nem 61 |
| Csúcsidőben és azon kívül | 20 és 20 |
| A fizetendő díj | 7 120,85 Ft, kerekítve 7 121 Ft |
| A `Math.Ceiling` helyett egész osztás | a díj kisebb lesz: az 1 másodperces hívás 0 percnek számít |
| A `bill.txt` | 41 sor: 40 hívás és az összesítés |

**Továbbfejlesztési lehetőségek:**

- A felhasználó megad egy napot; a program kiírja az aznapi hívásokat és a napi díjat.
- Melyik számot hívták a legtöbbször? (Szótárral számold meg, melyik számot hányszor hívták: 6.7.)
- Mennyit takarított volna meg a cég, ha minden mobilhívást csúcsidőn kívül indítanak?

---

## Összefoglalás

- Az adatfájl a projekt `data` mappájában van; az útvonal relatív, és egyetlen konstansban áll: `"..\\..\\..\\data\\fajl.csv"`.
- Olvasás soronként: `using StreamReader reader = new(FilePath);`, a ciklus feltétele `!reader.EndOfStream`, a sor `reader.ReadLine()`. Mindent egyszerre: `File.ReadAllLines(FilePath)`.
- CSV-ből objektumlista: fejléc átugrása, `Split`, átalakítás (`int.Parse`, `double.Parse`, `DateTime.Parse`), objektum a listába.
- Mielőtt beolvasol, nézd meg a fájlt: fejléc, elválasztó, tizedesjel, üres sorok, szóközök.
- Tizedespont: `CultureInfo.InvariantCulture`; tizedesvessző: `new CultureInfo("hu-HU")`. Íráskor ugyanaz kell, mint olvasáskor.
- Dátum: `DateTime`; két dátum különbsége `TimeSpan`. A `Days`, `Hours` a részeket, a `TotalHours`, `TotalSeconds` az egészet adja.
- Írás: `using StreamWriter writer = new(…);`; a `using` sosem maradhat el. Ha ugyanazt a fájlt a programban újra megnyitod, `using` blokk kell. Alapból felülír; hozzáfűzés: `append: true`.
- Ami a fájlból kiszámítható (napok száma, díj), azt nem tároljuk külön, hanem számított tulajdonság adja. Ha a számításhoz elágazás kell, a tulajdonság törzset kap: `get { … return …; }`.
- Kitekintő: a JSON-fájlban minden adat mellett ott a neve. Mentés: `File.WriteAllText(fájl, JsonSerializer.Serialize(lista, options))`; visszaolvasás: `JsonSerializer.Deserialize<List<Game>>(File.ReadAllText(fájl))`.

A fejezet mintái egy programban (a `quiz-scores.csv` fejléce `Nev,Pont`):

```csharp
#nullable disable
const string DataFolder = "..\\..\\..\\data\\";
const int Limit = 25;

List<Score> scores = [];
using StreamReader reader = new(DataFolder + "quiz-scores.csv");      // olvasás
reader.ReadLine();                                                    // fejléc
while (!reader.EndOfStream)                                           // soronként
{
    string[] parts = reader.ReadLine().Split(',');                    // darabolás
    scores.Add(new Score { Name = parts[0], Points = int.Parse(parts[1]) });
}
Console.WriteLine($"Beolvasott sorok: {scores.Count}");

int passed = 0;
using StreamWriter writer = new(DataFolder + "passed.csv");           // írás: felülír
writer.WriteLine("Nev,Pont");
foreach (Score score in scores)
{
    if (score.Points >= Limit)
    {
        writer.WriteLine($"{score.Name},{score.Points}");
        passed++;
    }
}
Console.WriteLine($"Legalább {Limit} pontos: {passed}");

using StreamWriter log = new(DataFolder + "log.txt", append: true);   // hozzáfűzés
log.WriteLine($"{DateTime.Now:yyyy-MM-dd HH:mm} határ: {Limit} pont, megfelelt: {passed}");

class Score            // a rövidség kedvéért itt egy fájlban; a saját projektedben külön fájlba kerül
{
    public string Name { get; set; }
    public int Points { get; set; }
}
```

A program kimenete: `Beolvasott sorok: 8`, `Legalább 25 pontos: 5`.

## Mit ír ki?

Előbb gondold végig papíron, utána futtasd le.

**1.** A `lines` tömbben egy fájl sorai vannak, ahogy a `File.ReadAllLines` beolvasta őket (magyar beállítású gépen futtatva):

```csharp
string[] lines = ["Nev;Pont", "Anna;12", "Bence;7,5", "Csilla;20"];
Console.WriteLine($"A: {lines.Length}");
Console.WriteLine($"B: {lines[1].Split(';')[0].Length}");

string[] parts = lines[2].Split(';');
Console.WriteLine($"C: {parts[1] + 1}");
Console.WriteLine($"D: {double.Parse(parts[1]) + 1}");

double sum = 0;
for (int i = 1; i < lines.Length; i++)
{
    sum += double.Parse(lines[i].Split(';')[1]);
}
Console.WriteLine($"E: {sum}");
Console.WriteLine($"F: {lines[2].Split(',').Length}");
```

**2.**

```csharp
DateTime a = DateTime.Parse("2026-12-24");
DateTime b = DateTime.Parse("2027-01-02");
Console.WriteLine($"A: {(b - a).Days}");
Console.WriteLine($"B: {a.AddDays(8).Month}");
Console.WriteLine($"C: {a.Month == 12 && a.Day > 24}");
Console.WriteLine($"D: {a <= DateTime.Parse("2026.12.24.")}");
Console.WriteLine($"E: {(DateTime.Parse("2026-12-24 18:30:00") - a).TotalHours}");
```

**3.** Az `out.txt` kezdetben nem létezik (útvonal nélkül a program mellett, a `bin\Debug\net10.0` mappában jön létre). Hány sora lesz, és mi áll bennük, ha a programot **kétszer** futtatod egymás után?

```csharp
using (StreamWriter first = new("out.txt"))
{
    first.WriteLine("alma");
    first.Write("körte");
}
using (StreamWriter second = new("out.txt", append: true))
{
    second.WriteLine("szilva");
}
```

**4.**

```csharp
DateTime start = DateTime.Parse("2026-09-01 23:40:00");
DateTime end = DateTime.Parse("2026-09-02 01:10:30");
TimeSpan span = end - start;
Console.WriteLine($"A: {span.Days}");
Console.WriteLine($"B: {span.Hours}");
Console.WriteLine($"C: {span.Minutes}");
Console.WriteLine($"D: {span.TotalMinutes}");
Console.WriteLine($"E: {(int)span.TotalSeconds / 60}");
Console.WriteLine($"F: {(int)Math.Ceiling(span.TotalSeconds / 60)}");
Console.WriteLine($"G: {end.Day - start.Day}");
```

## Kapott program: túranapló

A `ch09-hikes.cs` fájl a jegyzet `given-programs` mappájában van, a hozzá tartozó `hikes.txt` a `data` mappában. Készíts új projektet, a program szövegét másold a `Program.cs` fájlba, és futtasd le, mielőtt bármit átírsz.

```csharp
// Kapott program a 09. fejezethez: túranapló. Egy túra adatai három sorban állnak.
#nullable disable
using System.Globalization;

const string FilePath = "..\\..\\..\\data\\hikes.txt";

using StreamReader reader = new(FilePath);
int count = 0;
while (!reader.EndOfStream)
{
    string name = reader.ReadLine();
    DateTime date = DateTime.Parse(reader.ReadLine());
    double km = double.Parse(reader.ReadLine(), CultureInfo.InvariantCulture);
    count++;
    Console.WriteLine($"{count}. {name}: {date:yyyy. MM. dd.}, {km:F1} km");
}
Console.WriteLine($"Túrák száma: {count}");
```

**Előbb értsd meg:**

1. Nyisd meg a `hikes.txt` fájlt. Hány sora van, és hány túra adata van benne? Miért nincs a programban `Split`?
2. A ciklusmag egy lefutása alatt hányszor hívja meg a program a `ReadLine()` metódust? Mi történne, ha a fájl utolsó sora (az utolsó túra hossza) hiányozna?
3. Miért nem tudod a program végén kiírni a leghosszabb túra nevét anélkül, hogy a programot átírnád?

**Módosítsd:**

1. Készíts `Hike` osztályt (`Name`, `Date`, `Km`), és a program a túrákat egy `List<Hike>` listába olvassa be. A kiírás maradjon ugyanaz, de már a listából, sorszám nélkül.
2. Írd ki az összes megtett kilométert és a leghosszabb túrát (holtversenynél az elsőt).
3. Írd ki, hány nap telt el az első és az utolsó túra között.
4. Írd ki, hány túra volt legalább 15 km-es. A határ konstans.
5. Mentsd a túrákat a `hikes.csv` fájlba, egy túra egy sor, fejléccel: `Nev,Datum,Km`. A dátum `éééé-hh-nn` alakú, a távolság tizedesponttal álljon.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Az eredeti program | 6 túra, az első a Sas-hegyi körtúra (12,5 km), az utolsó a Barlang-kör (21,3 km) |
| Összes kilométer | 86,1 km |
| A leghosszabb túra | Kilátó-ösvény (21,3 km); a Barlang-kör ugyanilyen hosszú, de későbbi |
| Az első és az utolsó túra között | 77 nap |
| Legalább 15 km-es túrák | 3 |
| A `hikes.csv` | 7 sor; a második: `Sas-hegyi körtúra,2026-04-11,12.5` |

## Gyakorló feladatok

1. **Névsor visszafelé.** Olvasd be a `choir.txt` fájlt, és írd a neveket fordított sorrendben a `choir-reversed.txt` fájlba.
2. **Monogramok.** A `choir.txt` minden nevéből készíts monogramot (`A. B.`), és írd ki a név mellé.
3. **Hideg reggelek.** A `pool-temperatures.txt` alapján írd ki azoknak a napoknak a sorszámát, amikor a víz 23 foknál hidegebb volt.
4. **Leghosszabb meleg időszak.** Hány egymást követő reggelen volt legalább 24 fokos a víz a leghosszabb ilyen időszakban?
5. **Játékidő szerint.** A `boardgames.csv` játékait írd három fájlba: `short.csv` (30 percig), `medium.csv` (31–60 perc), `long.csv` (60 perc felett).
6. **Áremelés.** A `market-prices.csv` minden árát emeld 8%-kal, és mentsd az új árlistát `market-prices-new.csv` néven, ugyanabban a formában, fölösleges szóközök és üres sor nélkül. Az árak két tizedesjegyre legyenek kerekítve.
7. **Késedelmi díj.** A kölcsönzőben a 7 napnál hosszabb kölcsönzésre a 8. naptól másfélszeres napidíj jár. Mennyivel nőne így a `rentals.csv` alapján számolt bevétel?
8. **Foglaltság.** A `rentals.csv` alapján írd ki szeptember minden napjára, hány eszköz volt kölcsönben.
9. **Napi hívások.** A `calls.csv` alapján írd ki naponként a hívások számát és összes időtartamát. (A fájl időrendben van: figyeld, mikor vált a dátum.)
10. **Saját adatfájl.** Készíts saját CSV-fájlt legalább 10 sorral és 4 mezővel egy téged érdeklő témáról (filmek, játékok, edzések). Írj hozzá osztályt, beolvasást és három kérdést. Ha a 9.7 feladatot is megoldottad, a listát mentsd JSON-fájlba is.

> **Vizsgaszemmel.** A vizsgafeladatok konzolos része jellemzően azzal indul, hogy egy kapott szövegfájlt be kell olvasnod egy saját osztály példányainak listájába. A többi részfeladat erre a listára épül.
>
> - **Legyen rutin a beolvasás:** `data` mappa, relatív útvonal, fejléc átugrása, `Split`, átalakítás, lista.
> - **Előbb nézd meg a fájlt:** mielőtt kódot írsz, nyisd meg, és nézd meg az elválasztót, a fejlécet és a tizedesjelet.
> - **Ellenőrizd az elemszámot:** beolvasás után rögtön írasd ki a lista elemszámát, és vesd össze a fájl sorainak számával. Ha egyezik, mehetsz tovább.
> - **Fájlba írás:** gyakori záró részfeladat. A kért fájlnevet és a sorok formáját betűre tartsd be, mert a javító a fájlt nézi meg.

<!-- pdf-page-break -->

# 10 – Kivételkezelés

| | |
|---|---|
| **Témakör** | kivétel elkapása (`try`, `catch`, `finally`), több `catch` ág; hibás sorok kezelése beolvasáskor; saját szabály kivétellel (`throw`, `ArgumentException`); a kivétel útja a hívások között, a veremnyom olvasása; hol érdemes a kivételt elkapni |
| **Előfeltétel** | 1.6 feladat: mi a kivétel, `TryParse`; 05. fejezet: metódusok, `ReadInt`, `WriteLineColored`; 08. fejezet: osztály, konstruktor, csak olvasható tulajdonság; 09. fejezet: fájlkezelés |
| **Törzsfeladatok** | 10.1, 10.2, 10.3, 10.5 |
| **Becsült idő** | kb. 8 tanóra |

Eddig ha valami nem stimmelt, a program leállt: hiányzott a fájl, betű volt a szám helyén, elfogyott a lista. Az „Ellenőrizd” táblázatokban sokszor direkt kerested is ezeket a leállásokat. Ebben a fejezetben a program **megmarad**, és értelmesen kezeli a hibát.

**Olvasnivaló a fejezethez:** [Kivételek kezelése](https://learn.microsoft.com/dotnet/csharp/fundamentals/exceptions/) (Microsoft Learn).

---

## 10.1 Hiányzó fájl

**Cél:** egy iskolai gyűjtés adományait kell összeadni. A felhasználó adja meg a fájl nevét; ha elgépeli, a program nem áll le, hanem újra kérdez. Ha a fájl tartalma hibás, a program ezt érthetően megmondja.

**Adatfájl:** `donations.csv` (UTF-8, fejléccel, az elválasztó pontosvessző). A fájlban **szándékosan vannak hibás sorok**: nézd végig, és keresd meg őket, mielőtt kódolni kezdesz.

```text
Nev;Datum;Osszeg_Ft
Bárdos Kinga;2026-11-02;5000
Csorba Huba;2026-11-02;2500
```

**Minta kimenet:**

<!-- színek: 2:3-48 piros; 5:1-83 piros -->
```text
Fájl neve: «donation.csv»
  Nincs ilyen fájl a data mappában: donation.csv
Fájl neve: «donations.csv»
A fájl 16 sorból áll.
Az összeg nem számolható ki. The input string 'ötezer' was not in a correct format.
A program vége.
```

> **Új elem: kivétel elkapása (`try`, `catch`)**
>
> A kivételt (exception) az 1.6 feladatból ismered: futás közbeni hiba, amelytől a program leáll. A leállás viszont megelőzhető, ha a veszélyes részt `try` blokkba teszed, és egy `catch` blokkban megmondod, mi történjen, ha baj van.
>
> ```csharp
> try
> {
>     lines = File.ReadAllLines(DataFolder + fileName);     // ez dobhat kivételt
>     Console.WriteLine("Sikerült.");                       // ha dobott, ez a sor már kimarad
> }
> catch (FileNotFoundException)
> {
>     Console.WriteLine("Nincs ilyen fájl.");               // csak hiba esetén fut le
> }
> ```
>
> - Ha a `try` blokkban nincs hiba, a `catch` kimarad.
> - Ha van, a végrehajtás **azonnal** a megfelelő `catch` blokkba ugrik: a `try` hátralévő sorai kimaradnak. Utána a program a `catch` után folytatódik.
> - A zárójelben a kivétel **típusa** áll. Más típusú hibát ez az ág nem kap el.
> - Ha a hiba szövege is kell, adj neki nevet: `catch (FormatException ex)`, és `ex.Message` a szöveg.
> - Több `catch` ág is lehet egymás után; az első illeszkedő fut le.
>
> | Kivétel | Mikor találkozol vele? |
> |---|---|
> | `FileNotFoundException` | a mappa megvan, a fájl nincs |
> | `DirectoryNotFoundException` | már az útvonal mappája sincs meg |
> | `FormatException` | az `int.Parse`, `DateTime.Parse` nem értelmezhető szöveget kap |
> | `OverflowException` | a szám nem fér bele a típusba |
> | `IndexOutOfRangeException` | a tömbnek nincs annyi eleme (`parts[2]` két mező esetén) |
> | `KeyNotFoundException` | a szótárban nincs ilyen kulcs |
> | `NullReferenceException` | a változóban nincs objektum (`null`) |
>
> Mikor `try`, és mikor `TryParse`? Ha a rossz bemenet **várható** (a felhasználó gépel), a `TryParse` egyszerűbb. A `try`–`catch` arra való, amit nem tudsz előre megkérdezni, vagy ahol egy egész műveletsor bárhol elromolhat.
>
> Bővebben: [try-catch](https://learn.microsoft.com/dotnet/csharp/language-reference/statements/exception-handling-statements)

> **Jó tudni: `finally`.** A `catch` után állhat egy `finally` blokk is: ez **mindig** lefut, akár volt hiba, akár nem. Lezárásra szokták használni (fájl, adatbázis-kapcsolat). A mi programjainkban erre ritkán van szükség, mert a `using` deklaráció hiba esetén is lezárja a fájlt.

**Működés:**

1. Kérd be a fájl nevét, és olvasd be a sorait (`File.ReadAllLines`, 9.2 feladat). Ha nincs ilyen fájl, írd ki, és kérdezd újra, amíg nem sikerül (ciklus, benne `try`–`catch`).
2. Írd ki, hány sorból áll a fájl.
3. Egy másik `try` blokkban add össze az összegeket. Hibás szám esetén írd ki a kivétel szövegét, hiányos sor esetén a saját üzenetedet.
4. A program végén írd ki: `A program vége.` Ennek hiba esetén is meg kell jelennie.
5. A hibaüzenetek pirosak (`WriteLineColored`, 5.1).

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Nem létező fájlnév, kétszer egymás után | kétszer az üzenet, harmadszor is kérdez |
| `donations.csv` | a program nem áll le, de összeget sem ír ki: a 6. sorban `ötezer` áll |
| A fájl másolatában az `ötezer` helyére `5000` kerül | most a hiányos sor üzenete jön (a 9. sorban csak két mező van) |
| A `DataFolder` értékében elgépeled a `data` szót | a program leáll: `DirectoryNotFoundException`, mert ezt a típust egyik ág sem kapja el. Így jó: ez nem a felhasználó hibája, hanem a programé |
| Az első ág `catch (Exception)`, utána `catch (FormatException)` | fordítási hiba (`CS0160`): az `Exception` mindent elkap, a második ág soha nem futna le |

**Továbbfejlesztési lehetőségek:**

- Üres fájlnévre a program lépjen ki.
- Sorold fel a felhasználónak, milyen `.csv` fájlok vannak a mappában: `Directory.GetFiles(DataFolder, "*.csv")`.

---

## 10.2 Hibás sorok

**Cél:** egyetlen elgépelés miatt nem jó az egész fájlt eldobni. A program a jó sorokat feldolgozza, a hibásakat pedig a sor számával együtt felsorolja, hogy ki lehessen javítani őket.

**Minta kimenet:**

<!-- színek: 2:3-64 piros; 3:3-49 piros; 4:3-70 piros -->
```text
Feldolgozva: 12 sor, hibás: 3 sor
  6. sor: The input string 'ötezer' was not in a correct format.
  9. sor: hiányzó mező (Kelemen Dénes;2026-11-08)
  12. sor: String '2026-11-31' was not recognized as a valid DateTime.
A jó sorok összege: 59 500 Ft
```

> **Új elem: hol legyen a `try`?**
>
> A `try` helye dönti el, mekkora darab marad ki hiba esetén.
>
> ```csharp
> try { while (…) { sor feldolgozása } } catch …        // az első hibánál az EGÉSZ ciklusnak vége
>
> while (…) { try { sor feldolgozása } catch … }        // csak a hibás SOR marad ki
> ```
>
> A második forma kell, ha a többi sor attól még használható. A sorok számát te vezeted:
>
> ```csharp
> int lineNumber = 1;                        // a fejléc az 1. sor
> while (!reader.EndOfStream)
> {
>     string line = reader.ReadLine();
>     lineNumber++;
>     try
>     {
>         …
>     }
>     catch (FormatException ex)
>     {
>         errors.Add($"{lineNumber}. sor: {ex.Message}");
>     }
> }
> ```
>
> A jó hibaüzenet **megmondja, hol a baj**. A „hibás adat” semmit nem ér; a „12. sor: 2026-11-31” alapján egy perc alatt megvan a javítás.
>
> Üres `catch` **nincs**. Ha a hibát elkapod, de nem csinálsz vele semmit, a program csendben rossz eredményt ad, és senki nem tudja meg. A fejezet végi kapott program erről szól.

**Működés:**

1. Készíts `Donation` osztályt (`Name`, `Date`, `Amount`), és egy listát a hibaüzeneteknek.
2. Olvasd be a fájlt soronként. A darabolás és az átalakítás legyen a cikluson **belüli** `try` blokkban; a hibás sor üzenete kerüljön a listába.
3. Írd ki a jó és a hibás sorok számát, a hibákat pirossal (`WriteLineColored`, 5.1), végül a jó sorok összegét (összegzés ciklussal).

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Jó és hibás sorok együtt | 12 + 3 = 15, a fájl sorai a fejléc nélkül |
| A 12. sor | november 31. nincs: a `DateTime.Parse` ezt is hibának veszi |
| A `try` a cikluson **kívülre** kerül | csak az első négy adomány marad meg (20 500 Ft) |
| Az összeg | 59 500 Ft. **Gyanús:** a 14. sorban `-2000` Ft adomány áll, és ez beleszámított. A gép szerint jó szám, szerintünk nem: ezt oldja meg a következő feladat |

**Továbbfejlesztési lehetőségek:**

- A hibás sorok kerüljenek a `donation-errors.txt` fájlba, sorszámmal.
- Ha a sorok több mint fele hibás, a program ne összegezzen, hanem írja ki: `Biztosan jó fájlt adtál meg?`

> **Háttér: a legdrágább kezeletlen kivétel**
>
> Az európai Ariane 5 rakéta 1996. június 4-én, az első útján, alig negyven másodperccel az indítás után letért a pályájáról, és megsemmisült. A vizsgálat szerint a hibát egyetlen számátalakítás okozta: a vezérlőprogram egy 64 bites valós számot próbált 16 bites egész számmá alakítani, az érték nem fért bele, és kivétel keletkezett. Ezt a kivételt semmi nem kezelte: a navigációs számítógép leállt, és a tartaléka is, mert azon ugyanaz a program futott.
>
> A programrészt az Ariane 4-ből vették át, ahol évekig hibátlanul működött: az a rakéta lassabban gyorsult, ott ez az érték sosem lett ilyen nagy. A rakéta négy kutatóműholdat vitt, a kárt több százmillió dollárra becsülték. A tanulság nem az, hogy mindent `try` blokkba kell tenni, hanem az, hogy végig kell gondolni: mi történik, ha egy adat nem olyan, amilyenre számítottál.

---

## 10.3 Saját szabály

**Cél:** a negatív adomány ne jöhessen létre. A szabály magába a `Donation` osztályba kerül, így bárhonnan készül adomány (fájlból, billentyűzetről), a szabályt nem lehet megkerülni.

**Minta kimenet:**

<!-- színek: 2:3-65 piros; 3:3-48 piros; 4:3-62 piros; 5:3-67 piros -->
```text
Feldolgozva: 11 sor, hibás: 4 sor
  6. sor, hibás szám vagy dátum: Galambos Petra;2026-11-05;ötezer
  9. sor, hiányzó mező: Kelemen Dénes;2026-11-08
  12. sor, hibás szám vagy dátum: Nyerges Alíz;2026-11-31;3500
  14. sor, szabálytalan adat (amount): Pálfi Tünde;2026-11-13;-2000
A jó sorok összege: 61 500 Ft
```

> **Új elem: kivétel dobása (`throw`)**
>
> Kivételt te is **dobhatsz** (throw), ha az osztályod olyasmit kap, amivel nem tud mit kezdeni. A konstruktorban a legfontosabb: ha kivételt dob, az objektum **létre sem jön**, tehát rossz állapotú objektum nincs.
>
> ```csharp
> public Donation(string name, DateTime date, int amount)
> {
>     if (string.IsNullOrWhiteSpace(name))
>     {
>         throw new ArgumentException("A név nem lehet üres.", nameof(name));
>     }
>     if (amount <= 0)
>     {
>         throw new ArgumentOutOfRangeException(nameof(amount), amount, "Az adomány csak pozitív lehet.");
>     }
>     Name = name;
>     Date = date;
>     Amount = amount;
> }
> ```
>
> | Melyiket dobd? | Mikor? |
> |---|---|
> | `ArgumentException` | rossz a kapott paraméter |
> | `ArgumentOutOfRangeException` | a paraméter kívül esik a megengedett tartományon (az `ArgumentException` egyik fajtája) |
> | `InvalidOperationException` | a paraméter jó, de az objektum **most** nem tudja ezt megtenni (nincs elég készlet, le van tiltva a kártya) |
> | `FormatException` | nem értelmezhető szöveg |
>
> - A `nameof(amount)` a paraméter nevét adja szövegként; átnevezéskor együtt változik vele.
> - Az `ArgumentException` ág az `ArgumentOutOfRangeException` hibát is elkapja, mert az utóbbi az előbbinek egy fajtája (hogy ez mit jelent pontosan, arról a 21. fejezet szól). Ezért a szűkebb típus ága kerül előre.
>
> Mikor elég a `bool`, és mikor kell kivétel? A 8.6 feladat `Borrow` metódusa `false` értékkel jelezte, ha a könyv már kint volt; a lista `IndexOf` metódusa −1 értékkel, ha a keresett elem nincs a listában (3.2). A −1 a veszélyesebb: aki elfelejti megvizsgálni, indexként használja tovább, és a program máshol, nehezen érthető helyen áll le. A kivételt nem lehet nem észrevenni. Szabály: amire a hívó **számít** (a könyv éppen kint van, a név nincs a listán), arra `bool`; ami **hiba** (negatív összeg, üres név), arra kivétel.
>
> Bővebben: [kivételek létrehozása és dobása](https://learn.microsoft.com/dotnet/csharp/fundamentals/exceptions/creating-and-throwing-exceptions)

**Működés:**

1. A `Donation` tulajdonságai legyenek csak olvashatók, és kerüljön bele a fenti konstruktor.
2. A beolvasásban az objektumot a konstruktorral hozd létre, és vegyél fel egy harmadik `catch` ágat az `ArgumentException` típusra. A hibaüzenetben szerepeljen a hibás paraméter neve (`ex.ParamName`) és maga a sor.
3. Próbáld ki kézzel is: hozz létre egy −500 forintos adományt a fájlolvasás után, először `try` nélkül.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A `donations.csv` | 11 jó és 4 hibás sor; 61 500 Ft, kétezerrel több, mint az előbb |
| `new Donation("Temesi Liza", DateTime.Today, -500)` `try` nélkül | a program leáll: `Az adomány csak pozitív lehet. (Parameter 'amount')`, a következő sorban `Actual value was -500.` |
| `new Donation("", DateTime.Today, 500)` | `A név nem lehet üres. (Parameter 'name')` |
| A konstruktorból kiveszed az `amount` vizsgálatát | újra 12 jó sor és 59 500 Ft |

**Továbbfejlesztési lehetőségek:**

- Új szabály: jövőbeli dátumú adomány nincs. Hány helyen kell a programot módosítani?
- A 9.4 feladat `MarketItem` konstruktora dobjon `FormatException` kivételt érthető üzenettel, ha a sorban nem négy mező van: `throw new FormatException($"Hibás sor: {line}");`. Mit kell emiatt a főprogramban átírni?

---

## 10.4 A kivétel útja

**Cél:** a kivétel ritkán ott keletkezik, ahol kezelni tudod: egy metódus hív egy másikat, az egy harmadikat, és a hiba a legbelsőben történik. Egy büfé rendeléseit feldolgozó kis programon megnézed, merre megy ilyenkor a kivétel, mely sorok maradnak ki, hogyan olvasd el a leállás üzenetét, és hol érdemes a hibát elkapni.

A program három szintből áll: a főprogram meghívja a `LoadOrders` metódust, az minden sorból létrehoz egy `Order` objektumot, a konstruktor pedig az `int.Parse` metódust hívja. Minden szint kiírja, hol tart; a behúzás mutatja, milyen mélyen jár a program. A harmadik rendelésben szám helyett a `sok` szó áll.

**Az `Order.cs` fájl:**

```csharp
#nullable disable
class Order
{
    public string Item { get; }
    public int Quantity { get; }
    public int UnitPrice { get; }

    public int Total => Quantity * UnitPrice;

    public Order(string line)
    {
        Console.WriteLine($"    Order: {line}");
        string[] parts = line.Split(';');
        Item = parts[0];
        Quantity = int.Parse(parts[1]);
        UnitPrice = int.Parse(parts[2]);
    }
}
```

**A `Program.cs` fájl:**

```csharp
#nullable disable
string[] lines = ["limonádé;2;450", "szendvics;3;890", "pogácsa;sok;250", "tea;1;390"];

Console.WriteLine("Főprogram: indul");
List<Order> orders = LoadOrders(lines);
int total = 0;
foreach (Order order in orders)
{
    total += order.Total;
}
Console.WriteLine($"Főprogram: {orders.Count} rendelés, {total:N0} Ft");
Console.WriteLine("Főprogram: vége");

static List<Order> LoadOrders(string[] lines)
{
    Console.WriteLine("  LoadOrders: indul");
    List<Order> orders = [];
    foreach (string line in lines)
    {
        orders.Add(new Order(line));
    }
    Console.WriteLine("  LoadOrders: vége");
    return orders;
}
```

**Minta kimenet (a 4. lépés után):**

<!-- színek: 6:3-49 piros -->
```text
Főprogram: indul
  LoadOrders: indul
    Order: limonádé;2;450
    Order: szendvics;3;890
    Order: pogácsa;sok;250
  LoadOrders: hibás sor kihagyva: pogácsa;sok;250
    Order: tea;1;390
  LoadOrders: vége
Főprogram: 3 rendelés, 3 960 Ft
Főprogram: vége
```

> **Új elem: a kivétel útja és a veremnyom**
>
> <!-- pdf-breakable -->
>
> Ha egy metódusban kivétel keletkezik, és ott nincs `try`, a metódus **azonnal** véget ér, a kivétel pedig a hívójához kerül. Ha ott sincs `try`, annak a hívójához, és így tovább, egészen a főprogramig. Ha a főprogram sem kapja el, a program leáll, és kiírja az utat, amelyet a kivétel bejárt. Ez a **veremnyom** (stack trace); az 1.6 feladatban már láttál ilyet:
>
> ```text
> Unhandled exception. System.FormatException: The input string 'sok' was not in a correct format.
>    at System.Number.ThrowFormatException[TChar](ReadOnlySpan`1 value)
>    at System.Int32.Parse(String s)
>    at Order..ctor(String line) in C:\…\Order.cs:line 15
>    at Program.<<Main>$>g__LoadOrders|0_0(String[] lines) in C:\…\Program.cs:line 20
>    at Program.<Main>$(String[] args) in C:\…\Program.cs:line 5
> ```
>
> Az első sor a kivétel típusa és üzenete. Alatta minden `at` kezdetű sor egy metódus: **legfelül** az áll, amelyikben a hiba keletkezett, alatta az, amelyik őt hívta, legalul a főprogram.
>
> | A nyom sora | Mit jelent? |
> |---|---|
> | `System.Number…`, `System.Int32.Parse` | a .NET saját metódusai: a hiba az `int.Parse` belsejében keletkezett |
> | `Order..ctor` … `Order.cs:line 15` | az `Order` konstruktora (a nyomban a neve `.ctor`), az `Order.cs` 15. sora |
> | `…g__LoadOrders…` … `Program.cs:line 20` | a `Program.cs` végére írt `LoadOrders` metódus (a nevét a fordító kiegészíti), a 20. sor |
> | `Program.<Main>$` … `Program.cs:line 5` | a főprogram, vagyis a legfelső szintű utasítások (1.1), az 5. sor |
>
> Így olvasd: felülről indulva keresd meg az első sort, amelyik a **saját** fájlodra mutat. A hibát ott keresd; a sor számát a nyom megadja. A lejjebb álló sorokból az derül ki, honnan jutott oda a program.
>
> Visual Studióból F5-tel indítva a program megáll azon a soron, ahol a kivétel keletkezett. Ugyanezt az utat ilyenkor a *Call Stack* ablak mutatja (*Debug → Windows → Call Stack*).
>
> Bővebben: [Exception.StackTrace](https://learn.microsoft.com/dotnet/api/system.exception.stacktrace)

> **Új elem: hol kapd el?**
>
> A kivételt ott érdemes elkapni, ahol **tudsz vele mit kezdeni**.
>
> | Hol? | Mit tud ott a program? |
> |---|---|
> | az `Order` konstruktorában | semmit: szám nélkül nem tud rendelést készíteni. Ha itt kapná el, félkész objektum jönne létre, ezért itt a kivételt **nem** kell elkapni |
> | a `LoadOrders` ciklusában | azt, hogy melyik sor hibás, és hogy a többi sor ettől még jó: a hibásat kihagyhatja és jelezheti |
> | a főprogramban | csak annyit, hogy a betöltés nem sikerült; az addig beolvasott rendelések is elvesznek |
>
> A `finally` blokk (10.1) akkor is lefut, ha a kivétel csak **áthalad** a metóduson: útközben minden érintett `finally` blokk végrehajtódik, és a kivétel csak utána megy tovább a hívóhoz.

**Működés:**

1. Készítsd el a programot a fenti két fájllal, és futtasd Ctrl+F5-tel (hibakeresés nélkül, 1.1). Olvasd el a veremnyomot. Melyik sor jelent meg utoljára a leállás előtt, és a program mely kiírásai maradtak el?
2. A főprogramban tedd `try` blokkba a `LoadOrders` hívását, és kapd el a `FormatException` kivételt: piros sor jelezze, hogy a betöltés nem sikerült, utána a kivétel üzenete álljon (`WriteLineColored`, 5.1). A lista a `try` előtt jöjjön létre üresen: `List<Order> orders = [];`.
3. A `LoadOrders` metódusban tedd a ciklust `try` blokkba, `catch` nélkül, `finally` ággal. A „vége” sor kerüljön a `finally` blokkba, és írja ki azt is, hány rendelés van addig a listában.
4. Végül kapd el a kivételt ott, ahol a legtöbbet tudsz róla: a `LoadOrders` ciklusán **belül**. A hibás sort piros üzenet jelezze, a többi rendelés maradjon meg. A 2. és a 3. lépés `try` blokkjaira már nincs szükség, vedd ki őket.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| 1. lépés | a nyom előtt az utolsó sor: `Order: pogácsa;sok;250`. Nem jelenik meg a `LoadOrders: vége`, a rendelések összesítése és a `Főprogram: vége` sem |
| 1. lépés, a veremnyom | az első saját sor az `Order.cs` 15. sorára mutat: ez a `Quantity` értékadása |
| 2. lépés | a program nem áll le, de `0 rendelés, 0 Ft`: a két jó rendelés a `LoadOrders` saját listájában volt, és a metódussal együtt elveszett. A `LoadOrders: vége` sor most sem jelenik meg |
| 3. lépés | a piros sor **előtt** megjelenik: `LoadOrders: vége, 2 rendelés`. A `finally` lefutott, a kivétel utána ment tovább a főprogramhoz |
| 4. lépés | a fenti minta: 3 rendelés, 3 960 Ft; a `tea` sora is feldolgozva |
| A 4. lépés programjában a `tea;1;390` sort `tea;1`-re rövidíted | a program leáll: `IndexOutOfRangeException`. A `catch (FormatException)` ág ezt a típust nem kapja el; a nyom most az `Order.cs` 16. sorára mutat |

**Továbbfejlesztési lehetőségek:**

- Vegyél fel a ciklusba egy második `catch` ágat a hiányos sorra (`IndexOutOfRangeException`).
- A `catch` ágban írd ki az `ex.StackTrace` értékét is: ugyanazt a nyomot kapod, mint az 1. lépésben, de a program fut tovább.
- Az `Order` konstruktora dobjon `ArgumentOutOfRangeException` kivételt, ha a darabszám nem pozitív (10.3), és próbáld ki a `kifli;0;120` sorral.

> **Háttér: a verem és a Stack Overflow**
>
> A hívások útját a program egy **veremben** (stack) tartja nyilván: minden metódushíváskor a tetejére kerül egy bejegyzés arról, hová kell majd visszatérni, visszatéréskor pedig lekerül onnan (a veremről a 3.5 feladatnál olvastál). A veremnyom ennek a veremnek a pillanatnyi tartalma: ezért olvasható le róla, ki kit hívott.
>
> A verem mérete véges. Ha egy metódus vég nélkül hívja önmagát, a verem betelik: ez a **veremtúlcsordulás** (stack overflow). A `StackOverflowException` különleges kivétel: nem lehet elkapni, a program utána mindenképp leáll. A programozók legismertebb kérdezz-felelek oldala, a 2008-ban indult Stack Overflow erről a hibáról kapta a nevét.

---

## 10.5 Tábori jelentkezések

**Cél:** záró feladat. A nyári tábor jelentkezéseit egy űrlapról mentették a `camp-registrations.csv` fájlba, ellenőrzés nélkül: van benne elgépelt összeg, nem létező dátum, hiányos sor és szabálytalan adat is. A program a jó sorokból kimutatást készít, a hibás sorokat pedig a sor számával együtt külön fájlba gyűjti, hogy a szervezők kijavíthassák őket.

A tábor három turnusban indul (1, 2, 3), egy turnus díja 48 000 Ft. A befizetett összeg 0 és a teljes díj közé esik, a határokat is beleértve.

A fájl eleje:

```text
Nev,Szuletett,Turnus,Befizetve_Ft
Ács Bálint,2012-03-14,1,48000
Bakos Lilla,2011-11-02,2,24000
```

**Minta kimenet:**

<!-- színek: 2:3-44 piros; 9:1-32 piros; 10:1-32 piros; 14:1-59 zöld -->
```text
Fájl neve (Enter: camp-registrations.csv): «camp.csv»
  Nincs ilyen fájl a data mappában: camp.csv
Fájl neve (Enter: camp-registrations.csv): «»
1. Érvényes jelentkezés: 14, hibás sor: 6
2. Létszám turnusonként: 1. turnus: 6, 2. turnus: 3, 3. turnus: 5
3. Befizetve: 480 000 Ft, hátralék: 192 000 Ft
4. A legfiatalabb jelentkező: Rigó Kata (2014. 01. 20.)
5. Melyik turnus névsora kell (1–3)? «négy»
1 és 3 közötti egész számot írj: «4»
1 és 3 közötti egész számot írj: «2»
   Bakos Lilla (hátralék: 24 000 Ft)
   Mohos Ádám
   Sipos Dávid
6. A hibás sorok listája elkészült: registration-errors.txt
```

**A létrejövő `registration-errors.txt` fájl:**

```text
6. sor, hibás szám vagy dátum: Egri Soma,2011-02-17,2,negyvenezer
9. sor, hiányzó mező: Halász Noel,2011-12-24,2
11. sor, hibás szám vagy dátum: Jakab Dorina,2012-02-30,2,36000
13. sor, szabálytalan adat (session): Lakatos Emma,2012-05-27,4,48000
16. sor, szabálytalan adat (name): ,2011-06-06,1,48000
17. sor, szabálytalan adat (paid): Orosz Gréta,2013-03-08,2,60000
```

Ez a fejezet záró feladata: fájl megnyitása újrakérdezéssel (10.1), soronkénti `try` több `catch` ággal (10.2), szabályok a konstruktorban (10.3), fájlba írás (9.6) és programozási tételek az objektumlistán (06. fejezet).

> **Kapaszkodó: melyik eszköz mire való?**
>
> | Helyzet | Eszköz |
> |---|---|
> | a felhasználó gépel, és elgépelheti (a turnus száma) | `TryParse`, újrakérdezés: a `ReadInt` metódus (5.1) |
> | a fájl vagy egy sora nem olyan, amilyennek lennie kellene | `try`–`catch`, a sor kihagyása, pontos hibaüzenet |
> | az adat értelmes alakú, de tilos (4. turnus, túlfizetés) | `throw` az osztály konstruktorában |
> | előre megkérdezhető (üres-e a lista?) | egyszerű `if`, kivétel nélkül |

**Működés:**

1. Készíts `Registration` osztályt csak olvasható tulajdonságokkal: `Name`, `Born` (`DateTime`), `Session` (a turnus száma), `Paid`. A turnusdíj és a turnusok száma konstans az osztályban (`public const int Fee = 48000;`, 8.5). A `Remaining` számított tulajdonság a hátralék.
2. A konstruktor négy paramétert kap, és kivételt dob, ha a név üres, ha a turnus nem 1 és 3 közötti, vagy ha a befizetés negatív, illetve nagyobb a díjnál. A kivétel nevezze meg a hibás paramétert (`nameof`).
3. A program kérje be a fájl nevét. Üres válasz az alapértelmezett fájlt jelenti; nem létező fájl esetén piros üzenet után kérdezzen újra.
4. A beolvasásnál a `try` egyetlen sort védjen. Három `catch` ág kell: hibás szám vagy dátum, hiányzó mező, szabálytalan adat. A hibaüzenet a sor számával kezdődik, és tartalmazza magát a sort is; az üzenetek egy listába kerülnek.
5. Válaszolj az 1–4. kérdésre. A 2–4. kérdéshez egyetlen ciklus kell: megszámlálás turnusonként (számlálók tömbje, 6.6), összegzés, szélsőérték. Ha egyetlen érvényes jelentkezés sincs, a program ezt írja ki, és a 2–5. kérdést hagyja ki.
6. Az 5. kérdésnél a turnus számát a `ReadInt` kéri be. A névsorban a hátralék csak annál szerepel, akinek van.
7. A hibalistát írd a `registration-errors.txt` fájlba; a sikert zöld sor jelezze. Ha nem volt hibás sor, fájl nem készül: `6. Hibás sor nem volt.`

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A fenti bemenetek | a fenti kimenet; 14 + 6 = 20, a fájl sorai a fejléc nélkül |
| Az `Orosz Gréta` sora (60 000 Ft) | hibás: többet fizetett be, mint a díj. A gép szerint jó szám, a szabály szerint nem |
| A 16. sor | a név üres: a sor vesszővel kezdődik |
| 5. kérdés: `1` | hat név; hátralék Fóris Zsombornál (36 000 Ft), Pintér Áronnál (48 000 Ft) és Tordai Jázminnál (12 000 Ft) |
| A konstruktorból kiveszed a befizetés vizsgálatát | 15 érvényes jelentkezés, a hátralék 180 000 Ft: a túlfizetés csökkentette |
| A három `catch` ág helyett egyetlen `catch (Exception)` | a program ugyanúgy fut, de a hibalistából nem derül ki, **mi** a baj a sorral |
| A fájl egy másolatában csak a fejléc marad | `1. Érvényes jelentkezés: 0, hibás sor: 0`, utána `A fájlban nincs érvényes jelentkezés.`, végül `6. Hibás sor nem volt.` A program nem áll le |

**Továbbfejlesztési lehetőségek:**

- Új szabály: a táborba a 2011 és 2014 között születettek jelentkezhetnek. Hány helyen kell a programot módosítani?
- A program a javított sorokat is fogadja: a hibás sorokat egyenként kiírja, a felhasználó begépeli a helyes változatot, és az is átmegy ugyanazon az ellenőrzésen.
- Írd ki turnusonként a befizetett összeget és a hátralékot is.

---

## Összefoglalás

- `try`: ami elromolhat. `catch (Típus)`: mi történjen, ha elromlott. A `try` hátralévő sorai hiba esetén kimaradnak.
- A `try` helye dönti el, mi marad ki: az egész ciklus, vagy csak egy sor.
- Szűkebb típus előre, `Exception` csak a végén, és üres `catch` soha.
- Várható rossz bemenetre `TryParse`; váratlan hibára `try`–`catch`.
- `throw new ArgumentException(…)`: az osztály visszautasítja a rossz adatot. Ha a konstruktor dob, nem jön létre objektum.
- A jó hibaüzenet megmondja, **hol** a baj: melyik fájl, hányadik sor, melyik adat.
- Amit egy metódus nem kap el, az a hívójához megy tovább, végül a főprogramhoz. A leállás üzenete, a veremnyom ezt az utat mutatja: legfelül a hiba helye, alatta a hívók.
- Ott kapd el a kivételt, ahol tudsz vele mit kezdeni. A `finally` akkor is lefut, ha a kivétel csak áthalad a metóduson.

A fejezet mintái egy programban:

```csharp
#nullable disable
string[] lines = ["Kék Bolygó;45", "Kavicsok;", "Zsebrádió", "Mira Holm;-5", "Borostyán;60"];

List<Show> shows = [];
int totalMinutes = 0;
for (int i = 0; i < lines.Length; i++)
{
    try                                                         // a try egyetlen sort véd
    {
        string[] parts = lines[i].Split(';');
        Show show = new(parts[0], int.Parse(parts[1]));         // itt háromféle kivétel keletkezhet
        shows.Add(show);                                        // hiba esetén ez a két sor kimarad
        totalMinutes += show.Minutes;
    }
    catch (FormatException ex)                                  // nem szám
    {
        Console.WriteLine($"{i + 1}. sor: {ex.Message}");
    }
    catch (IndexOutOfRangeException)                            // hiányzó mező
    {
        Console.WriteLine($"{i + 1}. sor: hiányzó mező");
    }
    catch (ArgumentException ex)                                // az osztály szabálya
    {
        Console.WriteLine($"{i + 1}. sor: szabálytalan adat ({ex.ParamName})");
    }
    finally                                                     // mindig lefut
    {
        Console.WriteLine($"   feldolgozva: {lines[i]}");
    }
}
Console.WriteLine($"{shows.Count} jó sor, összesen {totalMinutes} perc");

class Show             // a rövidség kedvéért itt egy fájlban; a saját projektedben külön fájlba kerül
{
    public string Performer { get; }
    public int Minutes { get; }

    public Show(string performer, int minutes)
    {
        if (minutes <= 0)                                       // a szabály az osztályban van
        {
            throw new ArgumentOutOfRangeException(nameof(minutes), minutes, "A műsoridő csak pozitív lehet.");
        }
        Performer = performer;
        Minutes = minutes;
    }
}
```

A program kimenete:

```text
   feldolgozva: Kék Bolygó;45
2. sor: The input string '' was not in a correct format.
   feldolgozva: Kavicsok;
3. sor: hiányzó mező
   feldolgozva: Zsebrádió
4. sor: szabálytalan adat (minutes)
   feldolgozva: Mira Holm;-5
   feldolgozva: Borostyán;60
2 jó sor, összesen 105 perc
```

## Mit ír ki?

Előbb gondold végig papíron, utána futtasd le.

**1.** Mind a négy bemenetre külön: hol tart a program, amikor a hiba történik, és hová ugrik onnan?

```csharp
#nullable disable
string[] inputs = ["12", "abc", "0", "-4"];
foreach (string input in inputs)
{
    try
    {
        Console.Write($"{input}: ");
        int value = int.Parse(input);
        Console.Write("A ");
        Console.Write($"{100 / value} ");
        Check(value);
        Console.Write("B ");
    }
    catch (FormatException)
    {
        Console.Write("C ");
    }
    catch (DivideByZeroException)
    {
        Console.Write("D ");
    }
    catch (ArgumentException)
    {
        Console.Write("E ");
    }
    finally
    {
        Console.WriteLine("F");
    }
}

static void Check(int number)
{
    if (number < 0)
    {
        throw new ArgumentException("negatív");
    }
    Console.Write("G ");
}
```

**2.** Kövesd a kivétel útját:

```csharp
try
{
    Console.Write("1 ");
    Outer();
    Console.Write("2 ");
}
catch (InvalidOperationException)
{
    Console.Write("3 ");
}
Console.WriteLine("4");

static void Outer()
{
    try
    {
        Console.Write("5 ");
        Inner(0);
        Console.Write("6 ");
    }
    finally
    {
        Console.Write("7 ");
    }
    Console.Write("8 ");
}

static void Inner(int divisor)
{
    Console.Write("9 ");
    if (divisor == 0)
    {
        throw new InvalidOperationException("nulla");
    }
    Console.Write("10 ");
}
```

**3.** A `Visitor` osztály külön fájlban van:

```csharp
List<Visitor> visitors = [];
int[] ages = [15, -2, 70, 200];
foreach (int age in ages)
{
    try
    {
        visitors.Add(new Visitor(age));
        Console.Write("A ");
    }
    catch (ArgumentOutOfRangeException)
    {
        Console.Write("B ");
    }
    catch (ArgumentException)
    {
        Console.Write("C ");
    }
}
Console.WriteLine(visitors.Count);
```

```csharp
class Visitor
{
    public int Age { get; }

    public Visitor(int age)
    {
        if (age < 0)
        {
            throw new ArgumentOutOfRangeException(nameof(age));
        }
        if (age > 120)
        {
            throw new ArgumentException("túl sok", nameof(age));
        }
        Age = age;
    }
}
```

## Kapott program: elnyelt hiba

A `ch10-donations.cs` fájl a jegyzet `given-programs` mappájában van, a `donations.csv` fájl kell hozzá. A program lefut, nem jelez hibát, és **rossz eredményt** ír ki.

```csharp
#nullable disable
const string FilePath = "..\\..\\..\\data\\donations.csv";

int count = 0;
int total = 0;
int largest = 0;
string largestName = "";
try
{
    using StreamReader reader = new(FilePath);
    reader.ReadLine();
    while (!reader.EndOfStream)
    {
        string[] parts = reader.ReadLine().Split(';');
        int amount = int.Parse(parts[2]);
        count++;
        total += amount;
        if (amount > largest)
        {
            largest = amount;
            largestName = parts[0];
        }
    }
}
catch
{
}
Console.WriteLine($"{count} adomány, összesen {total:N0} Ft");
Console.WriteLine($"A legnagyobb: {largestName}, {largest:N0} Ft");
```

**Előbb értsd meg:**

1. Futtasd le. Hány adományt számolt össze, és hány van a fájlban?
2. Melyik sornál állt meg a feldolgozás, és honnan tudhatná ezt meg a felhasználó?
3. Miért veszélyesebb ez, mint ha a program egyszerűen leállt volna?

**Módosítsd:**

1. Szedd szét: a beolvasás egy `ReadDonations` metódusba kerüljön a `Program.cs` végén. A metódus `List<Donation>` listát ad vissza (a 10.3 feladat osztályával), a hibás sorok üzenetét pedig egy paraméterként kapott listába gyűjti: `ReadDonations(string path, List<string> errors)`. A metódus a hivatkozás másolatát kapja (8.4), ezért amit a listához ad, azt a főprogram is látja.
2. A `try` csak egyetlen sort védjen, és a `catch` ágak nevezzék meg, milyen hibára számítanak.
3. A számolás (darabszám, összeg, legnagyobb adomány) ciklussal menjen végig a listán; a kiírás maradjon a főprogramban, a hibás sorok felsorolásával együtt.
4. Írj `Average(List<Donation> donations)` metódust, amely az adományok átlagát adja vissza. Mit tegyen üres listával? Döntsd el, és indokold.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Az eredeti program | 4 adomány, 20 500 Ft; a legnagyobb: Derzsi Flóra, 10 000 Ft |
| A javított program | 11 adomány, 61 500 Ft; a legnagyobb: Lengyel Rita, 12 000 Ft; négy hibás sor: 6., 9., 12., 14. |
| Átlag | 5591 Ft (egészre kerekítve) |
| Átlag üres listára, külön vizsgálat nélkül | egész osztással a program leáll (`DivideByZeroException`); valós osztással nincs hiba, az eredmény `NaN` („nem szám”). A második a veszélyesebb: a program értelmetlen eredménnyel fut tovább |

## Gyakorló feladatok

1. **Osztás.** Kérj be két egész számot, és írd ki a hányadosukat. Kezeld külön a nem szám bemenetet (`FormatException`) és a nullával osztást (`DivideByZeroException`). Utána írd át a programot úgy, hogy egyetlen `try` se legyen benne (`TryParse`, `if`). Melyik változat olvashatóbb?
2. **Hányadik elem?** A program egy tízelemű tömbből kiírja a bekért sorszámú elemet. Oldd meg kétféleképpen: az `IndexOutOfRangeException` elkapásával, majd a sorszám előzetes ellenőrzésével. Melyiket választanád, és miért?
3. **Fővárosok.** Készíts szótárat öt ország fővárosával (3.7). Ismeretlen országra a program ne álljon le: először a `KeyNotFoundException` elkapásával, utána a `ContainsKey` vizsgálatával oldd meg.
4. **Hőmérsékletek hibákkal.** Másold le a `pool-temperatures.txt` fájlt, és ronts el benne három mérést háromféleképpen: az egyik helyére írj szót, a másikat töröld ki (üres sor), a harmadikban a tizedespontot cseréld vesszőre. A program a jó sorokból számoljon átlagot, a hibásakat sorolja fel a sor számával. Az egyik hibát a program nem veszi észre: melyiket, és mi lett belőle? Hogyan szűrnéd ki?
5. **Társasjátékok, szabályokkal.** A 9.3 feladat `Game` osztálya kapjon konstruktort, amely nem enged meg negatív árat, 1-nél kisebb létszámot, és azt sem, hogy a legkisebb létszám nagyobb legyen a legnagyobbnál. Próbáld ki mindhárom szabályt egy-egy kézzel létrehozott játékkal.
6. **Piaci árak, hibás sorral.** A `market-prices.csv` másolatából törölj ki egy pontosvesszőt. A 9.4 programja ettől leáll; érd el, hogy a hibás sort a sor számával jelezze, a többit pedig feldolgozza.
7. **Kölcsönzések szabályai.** A 9.5 feladat `Rental` osztálya kapjon konstruktort, és dobjon kivételt, ha a visszahozás napja korábbi, mint a kiadásé, vagy ha a napidíj nem pozitív. Melyik kivételtípust választod a két esetben, és miért?
8. **A nyom olvasása.** Egy program ezzel az üzenettel állt le. Milyen kivétel keletkezett? Melyik fájl hányadik sorában? Melyik metódus hívta azt a metódust, amelyikben a hiba történt, és a főprogram hányadik sorából indult az egész? Mi lehetett a baj a beolvasott fájllal?

   ```text
   Unhandled exception. System.IndexOutOfRangeException: Index was outside the bounds of the array.
      at Student..ctor(String line) in C:\…\Student.cs:line 12
      at Program.<<Main>$>g__LoadStudents|0_0(String path) in C:\…\Program.cs:line 23
      at Program.<Main>$(String[] args) in C:\…\Program.cs:line 4
   ```

9. **Hibanapló.** A 10.3 programja a hibás sorokat a futás időpontjával együtt fűzze az `errors.log` fájl végéhez (9.6). Futtasd háromszor: hány sor van a fájlban?
10. **Keresd meg!** A Microsoft Learn minden metódus leírásában felsorolja, milyen kivételeket dobhat (*Exceptions* szakasz). Keresd meg az `int.Parse(string)` leírását: melyik három kivétel szerepel ott? Kettőt már ismersz; írj programot, amely a harmadikat idézi elő. Utána nézd meg a `File.ReadAllLines` listáját: melyik kivételt kapod, ha fájl helyett egy mappa útvonalát adod meg? Próbáld is ki.

> **Vizsgaszemmel.** A kivételkezelés a konzolos feladatban ritkán külön kérdés, de sokat segít, hogy ne veszíts pontot.
>
> - **Olvasd el a feladat szövegét:** ha azt írja, hogy a bemenetet nem kell ellenőrizni, ne tölts rá időt.
> - **Ne csomagold be az egész programot egyetlen `try` blokkba.** Az első hiba után az összes többi kérdés kimarad.
> - **Fejlesztés közben ne nyeld el a hibát.** A leállás és a hibaüzenet megmutatja a sort, ahol a baj van.
> - **Olvasd el a veremnyomot.** Ha a program leáll, az első sor megmondja a kivétel típusát, az első saját fájlodra mutató sor pedig azt, hol keresd a hibát.

<!-- pdf-page-break -->

# 11 – Érték- és referenciatípus: osztály és struktúra, egyenlőség, rekord, felsorolás

| | |
|---|---|
| **Témakör** | értéktípus és referenciatípus saját típuson: osztály (`class`) és struktúra (`struct`); értékadás és paraméterátadás; egyenlőség: `==` és `Equals`; rekord (`record`): adat szerinti egyenlőség, `with`; felsorolás (`enum`): átalakítás számmá és szöveggé, `Enum.TryParse`, `switch` kifejezés; állapotdiagram |
| **Előfeltétel** | 03. fejezet: érték- és referenciatípus (3.5), szótár (3.7); 08. fejezet: osztály, tulajdonság, konstruktor, a változó hivatkozást tárol (8.4); 02. fejezet: `switch` kifejezés; 10. fejezet: `try`–`catch`, `throw` |
| **Törzsfeladatok** | 11.1, 11.2, 11.3, 11.4, 11.5 |
| **Becsült idő** | kb. 9 tanóra |

A 3.5 és a 8.4 feladatban láttad, hogy a tömb, a lista és az objektum változója hivatkozást tárol, a számé magát az értéket. Ebben a fejezetben saját típuson nézed meg ugyanezt: mi a különbség az osztály és a struktúra között, mikor egyenlő két objektum, mit ad ehhez készen a rekord, és hogyan lehet egy adatnak csak néhány megengedett értéke (felsorolás). A fejezet végére négyféle saját típust ismersz, és el tudod dönteni, melyik mire való.

**Olvasnivaló a fejezethez:** [A C# típusrendszere](https://learn.microsoft.com/dotnet/csharp/fundamentals/types/) (Microsoft Learn).

---

## 11.1 Osztály vagy struktúra?

**Cél:** két típus, amely egyetlen szóban különbözik: a `PointClass` osztály, a `PointStruct` struktúra. Az alábbi program hat kérdésre ír ki választ. Futtatás **előtt** írd le mindegyikre a tippedet, és indokold meg egy mondatban.

**A két típus, külön fájlban:**

<table class="compare">
<tr><th><code>PointClass.cs</code></th><th><code>PointStruct.cs</code></th></tr>
<tr>
<td valign="top">

```csharp
#nullable disable
class PointClass
{
    public int X { get; set; }
    public int Y { get; set; }
}
```

</td>
<td valign="top">

```csharp
#nullable disable
struct PointStruct
{
    public int X { get; set; }
    public int Y { get; set; }
}
```

</td>
</tr>
</table>

**A `Program.cs` fájl eleje, az 1–3. kérdés:**

```csharp
#nullable disable
PointClass c1 = new() { X = 1, Y = 2 };
PointClass c2 = c1;
c2.X = 5;
Console.WriteLine($"1. {c1.X} {c2.X}");

PointStruct s1 = new() { X = 1, Y = 2 };
PointStruct s2 = s1;
s2.X = 5;
Console.WriteLine($"2. {s1.X} {s2.X}");

MoveClass(c1);
MoveStruct(s1);
Console.WriteLine($"3. {c1.X} {s1.X}");
```

**A folytatása, a 4–6. kérdés:**

```csharp
PointClass[] classPoints = new PointClass[3];
PointStruct[] structPoints = new PointStruct[3];
Console.WriteLine($"4. {classPoints[0] == null} {structPoints[0].X}");

List<PointClass> classList = [c1];
PointClass firstClass = classList[0];
firstClass.Y = 9;
Console.WriteLine($"5. {classList[0].Y}");

List<PointStruct> structList = [s1];
PointStruct firstStruct = structList[0];
firstStruct.Y = 9;
Console.WriteLine($"6. {structList[0].Y}");
```

**A két metódus a `Program.cs` végén:**

```csharp
static void MoveClass(PointClass point)
{
    point.X += 100;
}

static void MoveStruct(PointStruct point)
{
    point.X += 100;
}
```

> **Új elem: struktúra (`struct`)**
>
> <!-- pdf-breakable -->
>
> A struktúrát ugyanúgy írod meg, mint az osztályt, csak a `class` szó helyén `struct` áll (`struct PointStruct`): lehet tulajdonsága, konstruktora, metódusa, `ToString` metódusa. A különbség az, hogy mit tárol a **változó**.
>
> ![A program változói a 2. kérdés után: a c1 és a c2 változó ugyanarra az objektumra hivatkozik, az s1 és az s2 változó két külön értéket tárol.](img/fig-11-class-struct.svg)
>
> | | Osztály (`class`) | Struktúra (`struct`) |
> |---|---|---|
> | A változóban | hivatkozás van az objektumra (8.4) | maga az adat van |
> | Értékadás (`b = a;`) | a hivatkozást másolja: egy objektum, két név | az adatot másolja: két külön példány |
> | Metódus paramétereként | a metódus az eredeti objektumot módosíthatja | a metódus másolatot kap, az eredeti nem változik |
> | Listából kiolvasva (`list[0]`) | a listában lévő objektumot kapod | másolatot kapsz |
> | Lehet `null`? | igen | nem |
> | Új tömb elemei (`new T[3]`) | `null` | kész példányok, minden adatuk 0 |
>
> - Az osztály **referenciatípus**, a struktúra **értéktípus** (3.5).
> - Struktúrát eddig is használtál: az `int`, a `double`, a `bool`, a `char`, a `DateTime` és a `TimeSpan` mind az. Ezért nem változik meg egy szám vagy egy dátum attól, hogy a másolatával számolsz tovább.
> - Mikor melyik? Ebben a jegyzetben saját típusnak szinte mindig osztályt készítünk. Struktúra akkor jó választás, ha az adat kicsi, egyetlen értéket ír le (pont, időpont, pénzösszeg), és létrehozás után nem változik.
>
> Bővebben: [Struktúrák](https://learn.microsoft.com/dotnet/csharp/language-reference/builtin-types/struct), [Osztály vagy struktúra?](https://learn.microsoft.com/dotnet/standard/design-guidelines/choosing-between-class-and-struct)

**Működés:**

1. Írd le a hat tippedet indoklással.
2. Készítsd el a projektet (`PointClass.cs`, `PointStruct.cs`, `Program.cs`; a `Program.cs` három részlete ebben a sorrendben kerül egymás alá), és futtasd. Ahol tévedtél, keresd meg a táblázat megfelelő sorát.
3. A `PointStruct.cs` fájlban írd át a `struct` szót `class` szóra, és futtasd újra. Mely válaszok változtak meg? Utána állítsd vissza.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A program | `1. 5 5`, `2. 1 5`, `3. 105 1`, `4. True 0`, `5. 9`, `6. 2` |
| 3. lépés | `2. 5 5`, `3. 105 105`, a 4. kérdésnél pedig a program leáll (`NullReferenceException`): az új tömb elemei most `null` értékűek |
| `PointStruct p = null;` | fordítási hiba: `CS0037: Cannot convert null to 'PointStruct' because it is a non-nullable value type` |
| `structList[0].Y = 9;` | fordítási hiba (`CS1612`): a lista másolatot ad vissza, és a másolat módosításának nem volna értelme. Osztállyal működik: `classList[0].Y = 9;` |

**Továbbfejlesztési lehetőségek:**

- Írj `PointStruct Moved(PointStruct point, int distance)` metódust, amely az elmozdított pontot **visszaadja**. A hívó így teszi el: `s1 = Moved(s1, 100);`. Struktúránál ez a szokásos megoldás.
- Adj mindkét típusnak konstruktort és `ToString` metódust (8.2): a struktúrában ugyanúgy írod meg őket, mint az osztályban.
- Próbáld ki dátummal is: `DateTime trip = new(2027, 5, 10);`, `DateTime reserve = trip;`, `reserve = reserve.AddDays(14);`. Melyik változó értéke változott meg? És ha a harmadik sor csak ennyi: `reserve.AddDays(14);`?

> **Háttér: miért van kétféle típus?**
>
> Egy 1920 × 1080 képpontos kép több mint kétmillió képpontból áll. Ha a képpont osztály, a tömb kétmillió hivatkozást tárol, a halomban pedig kétmillió külön objektum van, amelyeket a szemétgyűjtőnek (3.5) mind számon kell tartania. Ha a képpont struktúra, a tömb egyetlen összefüggő memóriadarab, benne sorban az adatok: kevesebb hely kell, és gyorsabb a bejárás.
>
> A C# tervezői ezért a kezdetektől (2002) megengedték, hogy a programozó saját értéktípust készítsen. A Javában ez sokáig nem volt lehetséges: ott csak a beépített egyszerű típusok (a számok, a logikai érték, a karakter) értéktípusok, és a nyelv fejlesztői 2014 óta dolgoznak a pótlásán.
>
> Az ár a másolás: a struktúra minden értékadáskor és metódushíváskor teljes egészében lemásolódik. Ezért szól úgy az ajánlás, hogy a struktúra legyen kicsi.

---

## 11.2 Mikor egyenlő kettő?

**Cél:** egy mozi pénztárprogramja listában tartja a foglalt székeket. Amikor a pénztáros rákérdez az 5. sor 7. székére, a program azt feleli, hogy szabad, pedig a szék ott van a listában. Az ok: az egyenlőség mást jelent osztálynál, és mást struktúránál. Az alábbi program hét kérdésre ír ki választ; futtatás **előtt** írd le a tippedet.

**A `SeatClass.cs` fájl:**

```csharp
#nullable disable
class SeatClass
{
    public int Row { get; }
    public int Number { get; }

    public SeatClass(int row, int number)
    {
        Row = row;
        Number = number;
    }
}
```

A `SeatStruct` ugyanez, csak `struct` kulcsszóval (a konstruktor neve is `SeatStruct`).

**A `Program.cs` fájl:**

```csharp
#nullable disable
SeatClass a = new(5, 7);
SeatClass b = new(5, 7);
SeatClass c = a;
Console.WriteLine($"1. {a == b} {a == c}");
Console.WriteLine($"2. {a.Equals(b)} {a.Equals(c)}");

SeatStruct x = new(5, 7);
SeatStruct y = new(5, 7);
Console.WriteLine($"3. {x.Equals(y)}");

int row = 5;
string first = "5. sor";
string second = $"{row}. sor";
Console.WriteLine($"4. {first == second}");

List<SeatClass> classSeats = [new(5, 7), new(5, 8), a];
Console.WriteLine($"5. {classSeats.Contains(b)} {classSeats.Contains(a)}");
Console.WriteLine($"6. {classSeats.IndexOf(b)} {classSeats.IndexOf(a)}");

List<SeatStruct> structSeats = [new(5, 7), new(5, 8)];
Console.WriteLine($"7. {structSeats.Contains(y)} {structSeats.IndexOf(y)}");
```

> **Új elem: egyenlőség: `==` és `Equals`**
>
> <!-- pdf-breakable -->
>
> Két dolgot kétféleképpen lehet egyenlőnek tekinteni: **ugyanaz** a kettő (egy objektum, két név), vagy **egyforma** a kettő (két külön példány, azonos adatokkal). Hogy a `==` művelet és az `Equals` metódus melyiket vizsgálja, az a típustól függ.
>
> | Típus | `a == b` | `a.Equals(b)` |
> |---|---|---|
> | szám, `bool`, `char`, `DateTime` | egyforma az érték? | egyforma az érték? |
> | `string` | egyforma a szöveg? | egyforma a szöveg? |
> | saját osztály | ugyanaz az objektum? | ugyanaz az objektum? |
> | saját struktúra | fordítási hiba (`CS0019`) | egyforma minden adat? |
> | rekord (11.3) | egyforma minden adat? | egyforma minden adat? |
>
> - A lista `Contains`, `IndexOf` és `Remove` metódusa és a szótár kulcskeresése az `Equals` metódust használja. Ezért nem találja meg a lista az „ugyanolyan” széket, ha a szék osztály.
> - A `string` referenciatípus, mégis a tartalma szerint hasonlítható össze: a nyelv tervezői így írták meg, mert szövegnél szinte mindig ez kell (3.5).
> - Osztálynál az adatok szerinti összehasonlítást neked kell megírnod: tulajdonságonként (`a.Row == b.Row && a.Number == b.Number`), keresésnél pedig az eldöntés tételével (6.3).
> - Az `Equals` metódus osztályban felüldefiniálható, ahogy a `ToString` (8.2); erről a 22.3 feladat szól. Többnyire egyszerűbb megoldás a rekord: ez a következő feladat.
> - *Más nyelvben:* a Pythonban két külön, egyforma tartalmú lista egyenlő (`[1, 2] == [1, 2]` igaz). A C#-ban a lista is osztály, ezért két külön listára a `==` hamis, akkor is, ha ugyanazok az elemeik. A JavaScript tömbjei ugyanígy viselkednek.
>
> Bővebben: [Egyenlőség vizsgálata](https://learn.microsoft.com/dotnet/csharp/programming-guide/statements-expressions-operators/equality-comparisons)

**Működés:**

1. Írd le a hét tippedet indoklással.
2. Készítsd el a projektet (`SeatClass.cs`, `SeatStruct.cs`, `Program.cs`), és futtasd. Ahol tévedtél, keresd meg a táblázat megfelelő sorát.
3. Írj a `Program.cs` végére `bool IsReserved(List<SeatClass> seats, int row, int number)` metódust, amely az **adatokat** hasonlítja össze (eldöntés, 6.3). Nyolcadik kérdésként írasd ki vele: `{IsReserved(classSeats, 5, 7)} {IsReserved(classSeats, 6, 1)}`.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A program | `1. False True`, `2. False True`, `3. True`, `4. True`, `5. False True`, `6. -1 2`, `7. True 0` |
| 6. kérdés | a `b` nincs a listában (−1), pedig a 0. elem adatai ugyanezek. Az `a` a 2. indexen van: ott **ugyanaz** az objektum áll |
| 3. lépés | `8. True False` |
| `Console.WriteLine(x == y);` | fordítási hiba: `CS0019: Operator '==' cannot be applied to operands of type 'SeatStruct' and 'SeatStruct'` |

**Továbbfejlesztési lehetőségek:**

- Írj a `SeatClass` osztályba `bool SameAs(SeatClass other)` metódust, és használd az `IsReserved` ciklusában.
- Írd meg az `int IndexOfSeat(List<SeatClass> seats, int row, int number)` metódust is: az első egyforma adatú szék indexét adja vissza, vagy −1-et (keresés, 6.3).

> **Háttér: Thészeusz hajója**
>
> Plutarkhosz görög író jegyezte fel, hogy az athéniak évszázadokon át őrizték Thészeusz király hajóját: az elkorhadt deszkákat egyenként újakra cserélték. A filozófusok azóta vitatják: ha már egyetlen eredeti deszka sincs benne, **ugyanaz** a hajó-e még? És ha a kidobott deszkákból valaki összerakná a régit, melyik volna az igazi?
>
> A programozó ugyanezt a kérdést dönti el, amikor típust választ. Az osztály objektumának **azonossága** van: a könyvtár egy kötete ugyanaz a kötet marad, akárhányszor kölcsönzik ki, két egyforma kötet pedig mégis két külön könyv. A struktúra és a rekord **érték**: két ötszáz forintos érme egyenlő, és senkit nem érdekel, melyik melyik.

---

## 11.3 Rekord

**Cél:** az előző feladat mozijának helyfoglaló programja, most már jól. A szék **rekord**: egyetlen sorban megírható típus, amely adat szerint hasonlítható össze. A program kirajzolja az ötsoros, soronként nyolcszékes nézőteret, bekéri a kért helyet, és lefoglalja, ha szabad. Ha foglalt, megnézi a mellette lévő széket is.

**Minta kimenet:**

<!-- színek: 9:3-28 piros; 12:3-28 piros; 16:3-42 zöld -->
```text
    1 2 3 4 5 6 7 8
1.  . . . . . . . .
2.  . . . X X . . .
3.  . . . . . . . .
4.  X . . . . . . .
5.  . . . . . . . .
Sor (1–5, 0: vége): «2»
Szék (1–8): «4»
  A 2. sor 4. széke foglalt.
Sor (1–5, 0: vége): «4»
Szék (1–8): «1»
  A 4. sor 1. széke foglalt.
  A mellette lévő 2. szék szabad.
Sor (1–5, 0: vége): «4»
Szék (1–8): «2»
  Lefoglalva: Seat { Row = 4, Number = 2 }
Sor (1–5, 0: vége): «0»
    1 2 3 4 5 6 7 8
1.  . . . . . . . .
2.  . . . X X . . .
3.  . . . . . . . .
4.  X X . . . . . .
5.  . . . . . . . .
Foglalt helyek: 4
```

> **Új elem: rekord (`record`)**
>
> <!-- pdf-breakable -->
>
> ```csharp
> record Seat(int Row, int Number);
> ```
>
> Ez az egy sor egy teljes típus. A fordító megírja helyetted mindazt, amit a 08. fejezetben kézzel írtál, és azt is, ami az előző feladatban hiányzott:
>
> | Mit kapsz? | Példa |
> |---|---|
> | konstruktor a zárójelben felsorolt adatokkal | `Seat seat = new(2, 4);` |
> | csak olvasható tulajdonságok | `seat.Row`, `seat.Number` |
> | adat szerinti egyenlőség | `new Seat(2, 4) == new Seat(2, 4)` értéke `True`; a `Contains`, az `IndexOf`, a `Remove` és a szótár is megtalálja |
> | olvasható szöveges alak (`ToString`) | `Seat { Row = 2, Number = 4 }` |
> | másolat egy-két eltérő adattal (`with`) | `Seat next = seat with { Number = 5 };` |
>
> - A zárójelben álló nevekből tulajdonság lesz, ezért nagybetűvel kezdődnek (PascalCase).
> - A rekord adatai létrehozás után **nem módosíthatók**: a `seat.Number = 5;` fordítási hiba. Ha más adat kell, új rekord készül, legkönnyebben a `with` kifejezéssel; az eredeti változatlan marad.
> - A rekord is osztály, tehát referenciatípus. Mivel azonban nem módosítható, nem okoz meglepetést, ha két változó ugyanarra a rekordra hivatkozik.
> - Az egyenlőség és a módosíthatatlanság **egy szint mélyre** ér. Ha a rekord egyik adata lista, a rekord csak a hivatkozását tárolja (8.4): a lista elemei továbbra is módosíthatók, és két rekord nem lesz egyenlő attól, hogy a két listájuk tartalma egyforma, csak attól, ha ugyanarra a listára hivatkoznak. Rekordba ezért egyszerű adatot tegyél: számot, szöveget, dátumot, másik rekordot.
> - A rekordnak is lehet törzse: a sor végi pontosvessző helyén, kapcsos zárójelek között számított tulajdonság vagy metódus állhat, például saját `ToString`.
> - A rekord saját fájlba kerül, mint az osztály (`Seat.cs`).
>
> Bővebben: [Rekordok](https://learn.microsoft.com/dotnet/csharp/fundamentals/types/records), [with kifejezés](https://learn.microsoft.com/dotnet/csharp/language-reference/operators/with-expression)

> **Kapaszkodó: melyik saját típust válaszd?**
>
> | Ha az adat… | …akkor |
> |---|---|
> | élete során változik, és számít, **melyik** példányról van szó (könyv a könyvtárban, bankszámla, játékos) | osztály |
> | leírás, amelyet a tartalma azonosít, és nem változik (hely a nézőtéren, koordináta, egy beolvasott sor) | rekord |
> | néhány megengedett érték egyike (állapot, típus, a hét napja) | felsorolás (11.4) |
> | kicsi, számszerű érték (pont, pénzösszeg) | struktúra; saját programban ritkán kell |

**Működés:**

1. A `Seat.cs` fájlba kerül a rekord. A foglalt helyek listája három foglalással indul: 2. sor 4. és 5. szék, 4. sor 1. szék.
2. Írj `PrintHall` metódust, amely két egymásba ágyazott ciklussal kirajzolja a nézőteret. Hogy egy hely foglalt-e, azt a `reserved.Contains(new Seat(row, number))` dönti el: új rekordot hozol létre, és a lista megtalálja a vele egyenlőt.
3. A sor és a szék számát a `ReadInt` metódus (5.1) kéri be; a 0. sor a program vége.
4. Ha a hely szabad, vedd fel a listába, és írd ki zölddel; a rekordot közvetlenül is kiírhatod (`{wanted}`).
5. Ha foglalt, írd ki pirossal. A jobb oldali szomszédot a `with` kifejezéssel állítsd elő; ha van ilyen szék, és szabad, ajánld fel.
6. A végén rajzold ki újra a nézőteret, és írd ki a foglalt helyek számát.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A fenti bemenetek | a fenti kimenet |
| 2. sor 5. szék | foglalt, és `A mellette lévő 6. szék szabad.` |
| 2. sor 8. szék kétszer egymás után | először lefoglalja; másodszor foglalt, és nem ajánl szomszédot, mert 9. szék nincs |
| `wanted.Number = 5;` | fordítási hiba (`CS8852`): a rekord tulajdonsága csak létrehozáskor kaphat értéket |
| Gondold végig: mi történne, ha a `Seat` a 11.2 feladat osztálya volna? | a rajzon egyetlen `X` sem jelenne meg, és ugyanaz a hely akárhányszor lefoglalható volna |

**Továbbfejlesztési lehetőségek:**

- Adj a rekordnak saját szöveges alakot: `record Seat(int Row, int Number) { public override string ToString() => $"{Row}. sor {Number}. szék"; }`.
- Lehessen foglalást törölni is: a `reserved.Remove(new Seat(row, number))` igazat ad vissza, ha volt mit törölnie.
- A foglaláshoz név is tartozzon: a lista helyett `Dictionary<Seat, string>` (3.7), amelynek a rekord a kulcsa.

> **Háttér: adat, amely nem változik**
>
> A rekord 2020-ban, a C# 9-cel került a nyelvbe, de az ötlet régi: a funkcionális programozási nyelvekből származik (ilyen az 1973-ban megjelent ML, a .NET-en pedig az F#). Ezekben a nyelvekben az adat alapesetben **nem módosítható**: ha más érték kell, új példány készül.
>
> Ez elsőre pazarlásnak tűnik, pedig sok hibától megóv. A 8.4 feladatban láttad, mi történik, ha két változó ugyanarra az objektumra hivatkozik, és az egyiken át módosítod: a másik „magától” megváltozik. Ami nem módosítható, azzal ez nem fordulhat elő, nyugodtan odaadhatod bármelyik metódusnak. A `string` és a `DateTime` a kezdetektől ilyen, és ma egyre több adattípus készül így.

---

## 11.4 Rendelés állapota

**Cél:** egy pizzéria rendelései a `pizza-orders.csv` fájlban vannak. Minden rendelésnek állapota van: beérkezett, készül, átvehető, kiszállítva vagy törölve. Az állapot **felsorolás** (enum): olyan típus, amelynek csak néhány, névvel megadott értéke lehet. A program beolvassa a rendeléseket, kiírja őket az állapotuk szerint színezve, megszámolja őket állapotonként, és a kért rendelést a következő állapotba lépteti.

**Adatfájl:** `pizza-orders.csv` (UTF-8, fejléccel, az elválasztó vessző). Két sorában hibás az állapot.

```text
Azonosito,Pizza,Allapot
101,Margherita,Delivered
102,Hawaii,Delivered
```

**Minta kimenet:**

<!-- színek: 1:1-34 piros; 2:1-36 piros; 4:22-32 szürke; 5:22-32 szürke; 6:22-29 zöld; 7:22-27 sárga; 8:22-27 sárga; 9:22-28 piros; 10:22-31 sárga; 11:22-31 sárga; 20:3-23 piros -->
```text
Hibás állapot a(z) 8. sorban: Redy
Hibás állapot a(z) 11. sorban: ready
Rendelések:
  101  Margherita    kiszállítva
  102  Hawaii        kiszállítva
  103  Songoku       átvehető
  104  Négysajtos    készül
  105  Margherita    készül
  106  Vegetáriánus  törölve
  108  Diavola       beérkezett
  109  Songoku       beérkezett
Állapotonként: beérkezett: 2, készül: 2, átvehető: 1, kiszállítva: 2, törölve: 1
Melyik rendelés lép tovább (0: vége)? «104»
  104: készül, mostantól átvehető
Melyik rendelés lép tovább (0: vége)? «101»
  A(z) 101. rendelés állapota már nem változik (kiszállítva).
Melyik rendelés lép tovább (0: vége)? «106»
  A(z) 106. rendelés állapota már nem változik (törölve).
Melyik rendelés lép tovább (0: vége)? «120»
  Nincs ilyen rendelés.
Melyik rendelés lép tovább (0: vége)? «0»
Állapotonként: beérkezett: 2, készül: 1, átvehető: 2, kiszállítva: 2, törölve: 1
```

> **Új elem: felsorolás (`enum`)**
>
> <!-- pdf-breakable -->
>
> ```csharp
> enum OrderStatus
> {
>     Received,
>     Preparing,
>     Ready,
>     Delivered,
>     Cancelled
> }
> ```
>
> A felsorolás saját fájlba kerül, mint az osztály (`OrderStatus.cs`); a rövid felsorolás egy sorba is írható: `enum Level { Easy, Medium, Hard }`. Az `OrderStatus` típusú változó csak ezt az öt értéket veheti fel: `OrderStatus status = OrderStatus.Ready;`. Felsorolást eddig is használtál: a `ConsoleColor.Red` (1.2) és a `DayOfWeek.Saturday` (9.5) is az.
>
> Miért nem szöveg vagy szám az állapot? Ha szöveg (`"Ready"`), az elgépelt `"Redy"` is lefordul, és a hiba csak futás közben derül ki, ha kiderül egyáltalán. Ha szám (`2`), senki nem tudja fejből, mit jelent. A felsorolást a fordító ellenőrzi: az `OrderStatus.Redy` fordítási hiba, a szerkesztő pedig a pont után felkínálja a lehetséges értékeket.
>
> | Művelet | Példa |
> |---|---|
> | összehasonlítás | `status == OrderStatus.Ready`; `status < OrderStatus.Delivered` (a felsorolás sorrendje szerint) |
> | a név szövegként | `status.ToString()`, szövegközi kifejezésben `{status}`: `Ready` |
> | a sorszám | `(int)status`: `2` (a számozás 0-tól indul) |
> | sorszámból érték | `(OrderStatus)3`: `Delivered` |
> | szövegből érték, ha a rossz szöveg várható | `Enum.TryParse("Ready", out OrderStatus status)`: `true`, ha van ilyen nevű érték |
> | szövegből érték, kivétellel | `Enum.Parse<OrderStatus>("Ready")`: ismeretlen névre `ArgumentException` |
> | az összes érték tömbje | `Enum.GetValues<OrderStatus>()` |
>
> - A felsorolás értéktípus: a háttérben egész szám. Az alapértéke a 0 sorszámú, vagyis az első érték.
> - A `switch` kifejezés (2.1) jól illik hozzá: értékenként egy ág. Ha kihagysz egy értéket, és nincs `_` ág, a fordító figyelmeztet, és megnevezi a hiányzó értéket (`CS8509`): így ha később új állapotot veszel fel, megtudod, hol kell még kiegészítened a programot. Ha minden értéknek van ága, de `_` ág nincs, egy másik figyelmeztetést kapsz (`CS8524`): a változóba átalakítással név nélküli szám is kerülhet, például `(OrderStatus)9`, és arra nincs ág. A `_` ág mindkét figyelmeztetést megszünteti, de utána az új állapot hiányáról sem szól a fordító.
> - A `TryParse` megkülönbözteti a kis- és a nagybetűt (a `"ready"` nem jó), és van egy csapdája: a számot is elfogadja (`"7"`), akkor is, ha ilyen sorszámú érték nincs.
>
> Bővebben: [Felsorolások](https://learn.microsoft.com/dotnet/csharp/language-reference/builtin-types/enum), [Enum.TryParse](https://learn.microsoft.com/dotnet/api/system.enum.tryparse)

> **Jó tudni: állapotok és átmenetek**
>
> ![A rendelés állapotai és a megengedett lépések: beérkezett, készül, átvehető, kiszállítva; a beérkezett és a készülő rendelés törölhető.](img/fig-11-order-states.svg)
>
> A rendelés mindig pontosan egy állapotban van, és nem léphet bárhonnan bárhová: az `Advance` metódus a folytonos nyilak mentén lépteti. A kiszállított és a törölt rendelés állapota már nem változik. Az ilyen rajz neve állapotdiagram; érdemes a kódolás **előtt** elkészíteni, mert a `switch` ágai egyenként leolvashatók róla.

**Működés:**

1. Készítsd el az `OrderStatus` felsorolást.
2. Az `Order` osztály: `Id` és `Pizza` (csak olvasható), `Status` (módosítható), konstruktor a három adattal. A `bool Advance()` metódus a rendelést a következő állapotba lépteti; a következő állapotot `switch` kifejezés adja meg. Hamisat ad vissza, ha az állapot már nem változhat (mint a 8.6 feladat `Borrow` metódusa).
3. Beolvasás: az állapot szövegét az `Enum.TryParse` alakítja át. Ha nem sikerül, piros üzenet jelzi a sor számával, és a sor kimarad.
4. A listában az állapot magyar nevét a `StatusText`, a színét a `StatusColor` metódus adja meg; mindkettő `switch` kifejezés a `Program.cs` végén. Az átvehető rendelés zöld, a törölt piros, a kiszállított szürke (`ConsoleColor.DarkGray`), a többi sárga.
5. Megszámlálás: számlálótömb, amelynek indexe az állapot sorszáma (`(int)order.Status`, 6.6). A kiíráshoz járd be az összes állapotot (`Enum.GetValues`). Mivel kétszer kell, kerüljön metódusba.
6. Ciklus: a rendelés azonosítójának bekérése (0: vége), keresés, léptetés, üzenet. A végén újra a megszámlálás.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A fenti bemenetek | a fenti kimenet: 8 rendelés, 2 hibás sor |
| 103 kétszer egymás után | először `átvehető, mostantól kiszállítva`, másodszor már nem változik |
| `OrderStatus s = OrderStatus.Redy;` | fordítási hiba: `CS0117: 'OrderStatus' does not contain a definition for 'Redy'` |
| A `StatusText` metódusból kiveszed a `Cancelled` ágát és a `_` ágat | figyelmeztetés (`CS8509`); a szövege megnevezi a hiányzó értéket: `the pattern 'OrderStatus.Cancelled' is not covered` |
| A fájl egy másolatában a `Redy` helyére `7` kerül | a 107-es rendelés bekerül a listába `ismeretlen` állapottal, a megszámlálásnál pedig a program leáll (`IndexOutOfRangeException`): a rossz érték messze a beolvasástól okoz hibát |

**Továbbfejlesztési lehetőségek:**

- Fogadd el a kisbetűvel írt állapotot is: `Enum.TryParse(parts[2], true, out OrderStatus status)`. Ekkor csak egy hibás sor marad.
- Szűrd ki a számként megadott állapotot: a sor csak akkor jó, ha a `TryParse` után az `Enum.IsDefined(status)` is igaz.
- Írj `bool Cancel()` metódust: törölni csak beérkezett vagy készülő rendelést lehet (az ábra szaggatott nyilai).
- Mentsd a rendeléseket az új állapotukkal a `pizza-orders-new.csv` fájlba (9.6). A `{order.Status}` a felsorolás nevét írja ki, így a fájl ugyanezzel a programmal visszaolvasható.

> **Háttér: az állapotgép**
>
> Az a rendszer, amely véges sok állapot egyikében van, és meghatározott szabályok szerint lép az egyikből a másikba, a számítástudomány egyik legrégebbi modellje: a **véges állapotú gép** (finite-state machine). Az elméletét az 1950-es években dolgozták ki; a két alaptípusa ma is a leírói, George Mealy (1955) és Edward Moore (1956) nevét viseli.
>
> Állapotgép vezérli a közlekedési lámpát, a liftet, az italautomatát és a mosógép programját. A játékokban az ellenfelek viselkedését is többnyire így írják le: őrjárat, üldözés, támadás, menekülés. Ha egy feladatban azt olvasod, hogy valami „éppen” valamilyen, és ettől függ, mi történhet vele, gondolj állapotgépre, és rajzold le.

---

## 11.5 Parkolóház

**Cél:** záró feladat. Egy háromszintes parkolóház (szintenként 20 hely) egy napjának parkolásai a `parking.csv` fájlban vannak. A díj megkezdett óránként értendő, és a jármű típusától függ: motorkerékpár 200 Ft, személyautó 400 Ft, kisteherautó 700 Ft. A program hat kérdésre válaszol.

**Adatfájl:** `parking.csv` (UTF-8, fejléccel, az elválasztó vessző): rendszám, típus (`Motorcycle`, `Car` vagy `Van`), szint, hely, érkezés, távozás. A fájlban két hibás sor van.

```text
Rendszam,Tipus,Szint,Hely,Erkezes,Tavozas
KLM-204,Car,1,5,2026-10-05 06:48,2026-10-05 08:15
RBX-771,Car,1,6,2026-10-05 07:02,2026-10-05 16:30
```

**Minta kimenet:**

<!-- színek: 1:1-80 piros; 2:1-78 piros; 11:1-66 zöld -->
```text
13. sor, szabálytalan adat: BNM-431,Truck,2,16,2026-10-05 09:10,2026-10-05 11:00
16. sor, szabálytalan adat: AAZT-880,Car,4,3,2026-10-05 10:15,2026-10-05 12:00
1. Érvényes parkolás: 28, hibás sor: 2
2. Típusonként: motorkerékpár: 4, személyautó: 19, kisteherautó: 5
3. Bevétel: 44 500 Ft; a leghosszabb parkolás: RBX-771, 9 óra 28 perc
4. Használt helyek: 18; a legforgalmasabb: 1. szint 5. hely (3 jármű)
5. Szint (1–3): «2»
   Hely (1–20): «14»
   TZS-090 (kisteherautó), 07:15–09:15
   DFG-209 (személyautó), 09:40–13:05
6. A hosszú parkolások listája elkészült: parking-long.txt (5 sor)
```

**A létrejövő `parking-long.txt` fájl:**

```text
RBX-771;Car;10;4000
AABD-147;Car;8;3200
JKL-026;Motorcycle;9;1800
UIO-777;Car;9;3600
ERT-354;Car;10;4000
```

Ez a feladat a 08–11. fejezetet is összefoglalja: osztály számított tulajdonságokkal (08.), fájl olvasása és írása (09.), hibás sorok kezelése (10.), felsorolás és rekord (11.).

> **Kapaszkodó: melyik adat milyen típus legyen?**
>
> | Adat | Típus | Miért? |
> |---|---|---|
> | a jármű típusa | felsorolás (`VehicleType`) | három megengedett érték; a díj és a magyar név `switch` kifejezéssel adható meg |
> | a parkolóhely: szint és szám | rekord (`ParkingSpot`) | a tartalma azonosítja: két sor „2. szint 14. hely” adata ugyanazt a helyet jelenti. Ezért lehet szótár kulcsa, és ezért hasonlítható össze `==` jellel |
> | egy parkolás | osztály (`Parking`) | sok adat, számított tulajdonságok, szabályok a konstruktorban |

**Működés:**

1. Készítsd el a `VehicleType` felsorolást és a `ParkingSpot` rekordot.
2. A `Parking` osztály tulajdonságai csak olvashatók: `Plate`, `Type`, `Spot`, `Arrived`, `Left`. A szintek és a szintenkénti helyek száma konstans az osztályban (8.5). Számított tulajdonságok: `Duration` (időtartam), `BilledHours` (a megkezdett órák száma: felfelé kerekítés, 9.8), `HourlyFee` (`switch` kifejezés a típus szerint) és `Fee`.
3. A konstruktor kivételt dob, ha nincs ilyen parkolóhely, vagy ha a távozás korábbi az érkezésnél (10.3).
4. Beolvasás: a `try` egyetlen sort véd (10.2). A típus szövegét az `Enum.Parse<VehicleType>(…)` alakítja át: ismeretlen névre `ArgumentException` kivételt dob, így a szabálytalan hellyel közös `catch` ágba kerül. A hibás sorok pirossal jelennek meg.
5. A 2–4. kérdéshez egyetlen bejárás kell: megszámlálás típusonként (számlálótömb, 11.4), összegzés, szélsőérték, és megszámlálás helyenként szótárral (6.7), amelynek kulcsa a `ParkingSpot`.
6. Az 5. kérdésnél a bekért szintből és helyből készíts rekordot, és azzal hasonlítsd össze a parkolások helyét (`parking.Spot == wanted`).
7. A legalább 8 megkezdett órás parkolásokat írd a `parking-long.txt` fájlba: rendszám, típus, órák száma, díj, pontosvesszővel elválasztva. A sikert zöld sor jelezze.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A program | a fenti kimenet; 28 + 2 = 30, a fájl sorai a fejléc nélkül |
| A `PLD-663` (1 óra 1 perc) és az `AARV-905` (pontosan 1 óra) díja | 800 Ft és 400 Ft |
| 5. kérdés: 1. szint, 5. hely | három jármű: `KLM-204`, `MNO-885`, `UIO-777` |
| 5. kérdés: 3. szint, 20. hely | `Ezen a helyen ma senki nem állt.` |
| A megkezdett órák helyett a befejezett órák számítanak (`(int)Duration.TotalHours`) | a bevétel 34 500 Ft: tízezerrel kevesebb |
| Gondold végig: mi történne, ha a `ParkingSpot` osztály volna? | a 4. kérdésre `28` használt hely jönne ki, a legforgalmasabb helyen 1 járművel; az 5. kérdés senkit nem találna |

**Továbbfejlesztési lehetőségek:**

- Írd ki a bevételt típusonként is (még egy tömb a számlálók mellé).
- Melyik szint volt a legforgalmasabb?
- Ellenőrizd az adatokat: állt-e ugyanazon a helyen két jármű egyszerre? A fájlban nincs ilyen; a kipróbáláshoz írj be egy ilyen sort egy másolatba.

---

## Összefoglalás

- Az **osztály** referenciatípus: a változó hivatkozást tárol, az értékadás és a paraméterátadás a hivatkozást másolja. A **struktúra** értéktípus: a változó maga az adat, az értékadás és a paraméterátadás az egész adatot másolja.
- A `==` és az `Equals` osztálynál azt nézi, **ugyanaz-e** a két objektum; struktúránál és rekordnál azt, **egyformák-e** az adatok. A lista `Contains`, `IndexOf`, `Remove` metódusa és a szótár az `Equals` szerint keres.
- A **rekord** (`record Seat(int Row, int Number);`) egysoros típus: konstruktor, csak olvasható tulajdonságok, adat szerinti egyenlőség, szöveges alak. Nem módosítható; a `with` módosított másolatot készít.
- A **felsorolás** (`enum`) néhány névvel megadott érték. A fordító ellenőrzi, a `switch` kifejezés ágai rá épülnek. Számmá: `(int)status`; szövegből: `Enum.TryParse`.
- Melyiket válaszd? Ami változik, és számít, melyik példányról van szó: osztály. Amit a tartalma azonosít: rekord. Ami néhány érték egyike: felsorolás. Struktúrát ritkán kell írnod, de sokat használsz (`int`, `DateTime`).
- Állapotot és megengedett lépéseket érdemes előbb lerajzolni (állapotdiagram), és csak utána kódolni.

A fejezet mintái egy programban:

```csharp
#nullable disable
// Felsorolás: a változó csak a felsorolt értékek egyikét veheti fel.
Level level = Level.Medium;
Console.WriteLine($"{level} {(int)level} {level > Level.Easy}");

// Rekord: adat szerint egyenlő, nem módosítható; a with másolatot készít.
Card first = new("tök", 7);
Card second = new("tök", 7);
Card third = first with { Rank = 8 };
Console.WriteLine($"{first == second} {first == third} {third}");

// Osztály: a változó hivatkozás; két külön objektum akkor sem egyenlő, ha az adataik egyformák.
Player anna = new() { Name = "Anna", Score = 10 };
Player same = anna;
Player other = new() { Name = "Anna", Score = 10 };
same.Score = 20;
Console.WriteLine($"{anna.Score} {anna == same} {anna == other}");

// Struktúra: a változó maga az érték; az értékadás másol.
Size small = new() { Width = 2, Height = 3 };
Size copy = small;
copy.Width = 9;
Console.WriteLine($"{small.Width} {copy.Width} {small.Equals(copy)}");

// A típusok a rövidség kedvéért itt egy fájlban állnak; a saját projektedben külön fájlba kerülnek.
enum Level { Easy, Medium, Hard }

record Card(string Suit, int Rank);

class Player
{
    public string Name { get; set; }
    public int Score { get; set; }
}

struct Size
{
    public int Width { get; set; }
    public int Height { get; set; }
}
```

A program kimenete:

```text
Medium 1 True
True False Card { Suit = tök, Rank = 8 }
20 True False
2 9 False
```

## Mit ír ki?

Előbb gondold végig papíron, utána futtasd le. A típusok minden blokk végén állnak.

**1.** Osztály és struktúra:

```csharp
#nullable disable
Box a = new() { Width = 2 };
Box b = a;
b.Width = 7;
Tile c = new() { Width = 2 };
Tile d = c;
d.Width = 7;
GrowBox(a);
GrowTile(c);
Console.WriteLine($"{a.Width} {b.Width} {c.Width} {d.Width}");

static void GrowBox(Box box)
{
    box.Width++;
}

static void GrowTile(Tile tile)
{
    tile.Width++;
}

class Box
{
    public int Width { get; set; }
}

struct Tile
{
    public int Width { get; set; }
}
```

**2.** Egyenlőség:

```csharp
#nullable disable
Coin x = new("euró", 2);
Coin y = new("euró", 2);
Coin z = y with { Value = 1 };
Token p = new() { Value = 2 };
Token q = new() { Value = 2 };
Token r = p;
Console.WriteLine($"A: {x == y}");
Console.WriteLine($"B: {y == z}");
Console.WriteLine($"C: {p == q}");
Console.WriteLine($"D: {p == r}");
Console.WriteLine($"E: {p.Value == q.Value}");
List<Coin> coins = [x, z];
Console.WriteLine($"F: {coins.Contains(y)} {coins.IndexOf(new Coin("euró", 1))}");
List<Token> tokens = [p];
Console.WriteLine($"G: {tokens.Contains(q)} {tokens.Contains(r)}");

record Coin(string Currency, int Value);

class Token
{
    public int Value { get; set; }
}
```

**3.** Felsorolás:

```csharp
#nullable disable
Season season = Season.Autumn;
Console.WriteLine($"A: {season}");
Console.WriteLine($"B: {(int)season}");
Console.WriteLine($"C: {(Season)1}");
Console.WriteLine($"D: {season > Season.Summer}");
Console.WriteLine($"E: {Enum.TryParse("winter", out Season parsed)} {parsed}");
Console.WriteLine($"F: {Next(season)} {Next(Season.Winter)}");

static Season Next(Season season)
{
    return season switch
    {
        Season.Winter => Season.Spring,
        _ => (Season)((int)season + 1),
    };
}

enum Season { Spring, Summer, Autumn, Winter }
```

**4.** Egy gyakori hiba. Mit ír ki, és miért? Hogyan javítanád?

```csharp
#nullable disable
List<Item> items = [];
Item item = new();
string[] names = ["alma", "körte", "szilva"];
foreach (string name in names)
{
    item.Name = name;
    items.Add(item);
}
Console.WriteLine($"{items.Count} {items[0].Name} {items[2].Name} {items[0] == items[2]}");

class Item
{
    public string Name { get; set; }
}
```

## Kapott program: hibajegyek

A `ch11-tickets.cs` fájl a jegyzet `given-programs` mappájában van. Az iskola géptermeinek hibajegyeit összesíti. Lefut, nem jelez hibát, és **két számot rosszul** ír ki.

```csharp
#nullable disable
List<Ticket> tickets =
[
    new(new Workstation("B12", 3), "nem kapcsol be a projektor", "nyitott"),
    new(new Workstation("A04", 1), "ragad a szóköz billentyű", "lezárt"),
    new(new Workstation("B12", 3), "recseg a hangszóró", "folyamatban"),
    new(new Workstation("C21", 7), "nem mozog az egér", "nyitott"),
    new(new Workstation("A04", 1), "villog a monitor", "Nyitott"),
    new(new Workstation("B12", 5), "hiányzik a tápkábel", "lezárt"),
    new(new Workstation("C21", 7), "két betű nem működik", "folyamatban"),
    new(new Workstation("B12", 3), "nincs hálózat", "nyitott")
];

int open = 0;
List<Workstation> machines = [];
foreach (Ticket ticket in tickets)
{
    if (ticket.Status == "nyitott")
    {
        open++;
    }
    if (!machines.Contains(ticket.Machine))
    {
        machines.Add(ticket.Machine);
    }
}
Console.WriteLine($"Hibajegyek: {tickets.Count}, ebből nyitott: {open}");
Console.WriteLine($"Érintett gépek: {machines.Count}");

class Workstation
{
    public string Room { get; }
    public int Number { get; }

    public Workstation(string room, int number)
    {
        Room = room;
        Number = number;
    }
}

class Ticket
{
    public Workstation Machine { get; }
    public string Problem { get; }
    public string Status { get; }

    public Ticket(Workstation machine, string problem, string status)
    {
        Machine = machine;
        Problem = problem;
        Status = status;
    }
}
```

**Előbb értsd meg:**

1. Futtasd le. Hány nyitott hibajegyet számolt, és hány van valójában? Melyik sor okozza az eltérést?
2. Hány gépet írt ki érintettként, és hány különböző gép szerepel a listában? Miért nem működik a `Contains`?
3. Mi történne, ha valaki a `"lezárt"` helyett `"lezart"` állapotot írna be? Jelezné bármi?

**Módosítsd:**

1. Az állapot legyen felsorolás (`TicketStatus`: `Open`, `InProgress`, `Closed`); a magyar nevét `switch` kifejezés adja meg.
2. A `Workstation` legyen rekord.
3. Számold meg a hibajegyeket állapotonként (számlálótömb), és írd ki mindhárom számot.
4. Számold meg, melyik gépre hány hibajegy érkezett (szótár, amelynek kulcsa a gép), és írd ki azokat a gépeket, amelyekre egynél több.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Az eredeti program | `Hibajegyek: 8, ebből nyitott: 3`, `Érintett gépek: 8` |
| A javított program | 4 nyitott, 2 folyamatban, 2 lezárt; 4 érintett gép |
| Több hibajegy | B12 terem 3. gép: 3; A04 terem 1. gép: 2; C21 terem 7. gép: 2 |
| A javított programban `TicketStatus.Opne` | fordítási hiba: az elgépelést most a fordító találja meg |

## Gyakorló feladatok

1. **Idő struktúrában.** Készíts `ClockTime` struktúrát (`Hour`, `Minute`) konstruktorral és `ToString` metódussal (`07:05` alak). Írj `ClockTime AddMinutes(ClockTime time, int minutes)` metódust, amely az új időt **visszaadja** (az óra és a nap átfordulására figyelj). Mutasd meg, hogy az eredeti változó nem változott.
2. **Színek.** Az `Rgb` rekord három adata a vörös, a zöld és a kék összetevő (0–255). Hozz létre két egyforma színt, és hasonlítsd össze őket. Készíts a `with` kifejezéssel egy változatot, amelyben a kék összetevő 0. Írj `Rgb Darker(Rgb color)` metódust, amely mindhárom összetevőt megfelezi.
3. **Dominó.** A `Domino` rekord két száma a két fél pöttyeinek száma. A `(2, 5)` és az `(5, 2)` ugyanaz a dominó, a rekord szerint mégsem egyenlők. Írj `bool SameTile(Domino a, Domino b)` metódust, és keresd meg vele, benne van-e egy dominó egy listában.
4. **A hét napjai.** A beépített `DayOfWeek` felsorolással: kérd be, hány nap múlva lesz egy esemény, és írd ki, a hét melyik napjára esik, ha ma `DateTime.Today.DayOfWeek` van. A nap magyar nevét `switch` kifejezés adja. (Segítség: a napok sorszáma 0-tól 6-ig tart, a maradékos osztás visszaforgatja.)
5. **Közlekedési lámpa.** Készíts `Light` felsorolást (`Red`, `RedYellow`, `Green`, `Yellow`) és `Light Next(Light light)` metódust. Rajzold le előbb az állapotdiagramot. A program nyolc lépésen át írja ki a lámpa állapotát magyarul, a megfelelő színnel.
6. **A robot útja.** Egy robot a (0, 0) pontból indul, és az `FFJJLLBFJ` betűsor szerint lép (`F`: fel, `L`: le, `J`: jobbra, `B`: balra). A meglátogatott pontokat `Point` rekordok listájában tárold. Melyik az első pont, ahová a robot másodszor is odalép, és hányadik lépésben?
7. **Osztályzat.** Készíts `Grade` felsorolást (`Fail`, `Pass`, `Fair`, `Good`, `Excellent`) úgy, hogy a sorszámozás 1-től induljon: az első érték után írd oda, hogy `= 1`. Írj metódust, amely a százalékból osztályzatot ad a 2.1 feladat ponthatáraival, és egy másikat, amely a magyar nevét adja meg. Mit ír ki a `(int)Grade.Good`?
8. **Létszámtartományok.** A `boardgames.csv` (9.3) minden játékához tartozik egy legkisebb és egy legnagyobb létszám. Készíts `PlayerRange(int Min, int Max)` rekordot, és számold meg szótárral (6.7), melyik tartomány hányszor fordul elő. Melyik a leggyakoribb?
9. **Melyik típus?** Döntsd el, és indokold egy-egy mondatban, minek készítenéd el: bankszámla; GPS-koordináta; a tanuló egy tantárgyi jegye; kártyaszín (pikk, kőr, káró, treff); egy webáruház kosara; egy sakkfigura helye a táblán; a nyomtató állapota; pénzösszeg a pénznemével.
10. **Keresd meg!** Keresd meg a Microsoft Learn oldalán a `DayOfWeek` felsorolás leírását: melyik nap sorszáma a 0? Írj programot, amely kiírja mind a hét nap nevét és sorszámát (`Enum.GetValues`). Utána nézd meg a `ConsoleColor` leírását: hány értéke van, és melyik szín a 12-es? Ellenőrizd programmal is: `(ConsoleColor)12`.

> **Vizsgaszemmel.** A konzolos vizsgafeladathoz jellemzően elég a megszokott adatosztály; struktúrát, rekordot vagy felsorolást akkor használj, ha biztosan megy. A fejezet három tanulsága viszont minden beolvasó és kereső programban számít.
>
> - **Minden sorhoz új objektum:** a beolvasó ciklusban a `new` a cikluson **belül** áll. Ha egyetlen objektumot töltesz fel újra meg újra, a lista minden eleme az utolsó sor adatait mutatja.
> - **Adat szerint keress:** a listában a keresett **adatot** hasonlítsd össze (`item.Name == name`), ne egy frissen létrehozott objektumot keress a `Contains` metódussal.
> - **A dátum és a szöveg nem változik meg magától:** a `date.AddDays(1);` és a `text.ToUpper();` eredményét el kell tenni (`date = date.AddDays(1);`).
> - **Ellenőrizd a darabszámot:** ha egy megszámlálás gyanúsan kicsi, nézd meg, nincs-e kétféleképpen írva ugyanaz az érték a fájlban (kis- és nagybetű, szóköz a végén).

<!-- pdf-page-break -->

# 12 – LINQ: sorozatból érték (lambda, megszámlálás, összegzés, szélsőérték)

| | |
|---|---|
| **Témakör** | mi a LINQ; lambdakifejezés; megszámlálás (`Count`), összegzés (`Sum`), átlag (`Average`), szélsőérték (`Min`, `Max`, `MinBy`, `MaxBy`); szűrés az összesítés előtt (`Where`); üres sorozat; számított kifejezés a lambdában |
| **Előfeltétel** | 09. fejezet: CSV-fájl beolvasása objektumlistába; 08. fejezet: saját osztály, `ToString()`; 06. fejezet: megszámlálás, összegzés, szélsőérték ciklussal |
| **Törzsfeladatok** | 12.1, 12.2, 12.3, 12.4, 12.6 |
| **Becsült idő** | kb. 10 tanóra |

A 06. fejezetben megtanultad a programozási tételeket (más néven nevezetes algoritmusokat): megszámlálás, összegzés, szélsőérték-kiválasztás. Mindegyik ugyanarra a sémára épül: kezdőérték, ciklus, feltétel, frissítés. A 09. fejezet feladataiban ezeket már objektumlistán használtad, és észrevehetted, hogy újra meg újra ugyanazt a négy-öt sort írod le.

A **LINQ** (Language Integrated Query, nyelvbe épített lekérdezés) ezeket a ciklusokat készen adja. Neked csak azt kell megmondanod, **mit** keresel; azt, hogy **hogyan** kell végigmenni a listán, a LINQ tudja. A „hány vonat késett?” kérdésből egyetlen sor lesz:

```csharp
int late = trains.Count(t => t.Delay > 0);
```

A LINQ nem új tudás a tételek helyett, hanem rövidebb írásmód ugyanarra. Ha egy LINQ-sor eredményében bizonytalan vagy, írd meg mellé ciklussal is: a két számnak egyeznie kell. Aki adatbázis-kezelést tanult, annak ismerős lesz: a LINQ a listákon azt tudja, amit az SQL a táblákon. A fejezet végén táblázat mutatja a három írásmódot egymás mellett.

A LINQ-t hat fejezetben tanulod meg. A fejezetek aszerint követik egymást, hogy **mi lesz a sorozatból**: egy érték, egy elem, egy másik sorozat vagy csoportok.

| Fejezet | Mi lesz a sorozatból? | Tipikus kérdés |
|---|---|---|
| 12 | **érték:** megszámlálás, összegzés, átlag, szélsőérték | Hány? Mennyi összesen? Melyik a legnagyobb? |
| 13 | **egy elem:** eldöntés, kiválasztás, keresés | Van-e? Mind olyan? Melyik az első? Nincs ilyen? |
| 14 | **sorozat:** kiválogatás, leképezés, rendezés | Melyek azok? Milyen sorrendben? Az első három? |
| 15 | **két sorozatból egy:** halmazműveletek | Melyik van meg mindkettőben? Melyik csak az egyikben? |
| 16 | **csoportok:** csoportosítás és szótár | Kategóriánként hány? Melyik kategória a legnagyobb? |
| 17 | vizsgaszintű feladatsorok | minden együtt |

**Olvasnivaló a fejezethez** (csharptutorial.hu, *Helló C#! Helló Világ!*): [Lambdakifejezések](https://csharptutorial.hu/docs/hellovilag-hellocsharp/8-nyelvi-szolgaltatasok/lambda-kifejezesek/), [LINQ bevezető](https://csharptutorial.hu/docs/hellovilag-hellocsharp/8-nyelvi-szolgaltatasok/linq-bevezeto/), [LINQ alap műveletek](https://csharptutorial.hu/docs/hellovilag-hellocsharp/8-nyelvi-szolgaltatasok/linq-alap-muveletek/), [Legkisebb, legnagyobb elem kiválasztása](https://csharptutorial.hu/docs/hellovilag-hellocsharp/7-algoritmusok/legkisebb-legnagyobb-elem-kivalasztasa/).

**A fejezet adatfájlja.** A 12.1–12.5 feladat (és az egész 13. fejezet) a `trains.csv` fájllal dolgozik: egy pályaudvarról egy napon induló 51 vonat adatai, indulási idő szerint rendezve. A járatszámok, az adatok kitaláltak.

```text
Jaratszam,Tipus,Celallomas,Indulas,Vagany,Kocsik,Utasok,Jegyar_Ft,Keses_perc
EC824,nemzetközi,Pozsony,05:05,1,7,377,8400,0
IC774,InterCity,Sopron,05:32,10,9,455,4990,0
```

A típus négyféle lehet: `személy`, `gyors`, `InterCity`, `nemzetközi`. A jegyár a teljes útra szól, a késés az indulás késése percben (0, ha pontosan indult).

Minden feladathoz új projektet készíts, és a beolvasást **írd meg újra**, ne másold: mire a fejezet végére érsz, fejből fog menni.

---

## 12.1 Hány vonat késett?

**Cél:** a forgalmi iroda napi jelentéséhez öt számra van szükség: hány járat indult késve, hány pontosan, hány volt InterCity, hány indult dél előtt, és hány késett 5 percnél többet. Az elsőt ciklussal és LINQ-val is megszámolod, hogy lásd: ugyanazt adják.

**Minta kimenet:**

```text
Járatok száma: 51
Késve indult (ciklussal számolva): 37
Késve indult: 37
Pontosan indult: 14
InterCity: 16
Dél előtt indult: 22
5 percnél többet késett: 22
```

> **Új elem: lambdakifejezés**
>
> A megszámlálás tétele ciklussal:
>
> ```csharp
> int late = 0;
> foreach (Train train in trains)
> {
>     if (train.Delay > 0)
>     {
>         late++;
>     }
> }
> ```
>
> Ebben a hat sorban egyetlen dolog egyedi: a **feltétel** (`train.Delay > 0`). A többi minden megszámlálásnál ugyanaz. A LINQ `Count` metódusa a közös részt tartalmazza; a feltételt neked kell átadnod neki. Erre való a **lambdakifejezés** (lambda expression): egy név nélküli, rövid metódus.
>
> ```csharp
> int late = trains.Count(t => t.Delay > 0);
> ```
>
> | Rész | Jelentés |
> |---|---|
> | `t` | a paraméter: a lista **egy** eleme (itt egy vonat). A nevét te adod; a szokás a típus kezdőbetűje (`t`, mint *train*). |
> | `=>` | a lambda jele; olvasd így: „amelyre” vagy „amelyből” |
> | `t.Delay > 0` | a kiszámolt érték, itt egy feltétel (igaz vagy hamis) |
>
> Az egész sor kiolvasva: „számold meg azokat a `t` vonatokat, amelyekre igaz, hogy a késésük nagyobb nullánál”. A `Count` a lista minden elemére meghívja a lambdát, és megszámolja, hányszor kapott igazat.
>
> A lambda ugyanazt tudja, mint egy kis metódus, csak helyben írod le:
>
> ```csharp
> static bool IsLate(Train t)
> {
>     return t.Delay > 0;
> }
> ```
>
> A LINQ metódusai a `System.Linq` névtérben vannak. A .NET 10 konzolprojektje ezt magától beemeli, `using` sort nem kell írnod.
>
> Bővebben: [lambdakifejezések](https://learn.microsoft.com/dotnet/csharp/language-reference/operators/lambda-expressions), [Enumerable.Count](https://learn.microsoft.com/dotnet/api/system.linq.enumerable.count), [Lambdakifejezések](https://csharptutorial.hu/docs/hellovilag-hellocsharp/8-nyelvi-szolgaltatasok/lambda-kifejezesek/)

> **Új elem: időpont dátum nélkül (`TimeOnly`)**
>
> A menetrendben csak óra és perc van, nap nincs. Erre való a `TimeOnly` típus:
>
> ```csharp
> TimeOnly departure = TimeOnly.Parse("05:42");
> bool isMorning = departure < new TimeOnly(12, 0);    // 12:00 előtt
> Console.WriteLine($"{departure:HH:mm}");              // 05:42
> ```
>
> Összehasonlítani ugyanúgy lehet, mint a számokat. Az `Hour` és a `Minute` tulajdonság az órát és a percet adja. Párja a `DateOnly`, amely csak dátumot tárol.
>
> Bővebben: [TimeOnly](https://learn.microsoft.com/dotnet/api/system.timeonly)

**Működés:**

1. Készíts `Train` osztályt külön fájlban: `Number`, `Type`, `Destination` (szöveg), `Departure` (`TimeOnly`), `Platform`, `Cars`, `Passengers`, `Price`, `Delay` (egész).
2. Írd felül a `ToString()` metódust; a 12.3 feladattól használni fogod. Például: `EC955 (nemzetközi) Kolozsvár, 06:17, 5. vágány, 8 kocsi, 371 utas, késés: 47 perc`.
3. Olvasd be a `trains.csv` fájlt egy `List<Train>` listába (9.3 feladat), és írd ki a járatok számát.
4. Számold meg **ciklussal**, hány járat indult késve.
5. Számold meg ugyanezt `Count` metódussal, majd a másik négy adatot is. A „dél előtt” azt jelenti: 12:00 előtt.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Késve indult, ciklussal és LINQ-val | mindkettő 37 |
| Késve és pontosan indult együtt | 37 + 14 = 51, vagyis az összes járat |
| `trains.Count(t => t.Type == "Intercity")` (kis c-vel) | 0, hibaüzenet nélkül: a szöveg-összehasonlítás betűre pontos |
| 5 percnél többet késett | 22; `>=` jellel 25 lenne, mert három járat pontosan 5 percet késett |
| `trains.Count` és `trains.Count()` | mindkettő 51: az első a lista tulajdonsága, a második a LINQ feltétel nélküli metódusa |
| A lambdában `t` helyett `train` vagy `x` | ugyanaz az eredmény: a paraméter neve szabadon választható |

**Továbbfejlesztési lehetőségek:**

- Hány járat indult a 4. vágányról? Hány legalább 8 kocsis szerelvény volt?
- Hány járat indult 16:00 és 18:00 között (a határokat is beleértve)? A lambdában két feltételt `&&` köt össze.
- Kérj be egy célállomást, és írd ki, hány járat indult oda.

> **Háttér: honnan jön a „lambda” szó?**
>
> A lambda (λ) a görög ábécé egyik betűje. Alonzo Church amerikai matematikus az 1930-as években ezzel a betűvel jelölte a név nélküli függvényt abban a rendszerben, amelyet ma lambdakalkulusnak hívnak. Programozható számítógép akkor még nem volt: Church azt vizsgálta, mit lehet egyáltalán kiszámolni.
>
> A jelölést az 1958-ban tervezett Lisp nyelv vette át (ugyanaz a nyelv, amelyhez a szemétgyűjtést kitalálták, 3.5 feladat), onnan pedig sok más nyelv. A C#-ban a betűből nyíl lett, a név megmaradt: a `=>` jel neve lambdaoperátor.
>
> *Más nyelvben:* a JavaScript nyílfüggvénye (arrow function) ugyanez a dolog, ugyanazzal a jellel. A `t => t.Delay > 0` kifejezés ott is ugyanazt jelenti.

---

## 12.2 Utasok és kocsik

**Cél:** a pályaudvar napi forgalmi összesítője: hány utas és hány kocsi indult el összesen, és mennyi az átlagos utasszám, az átlagos késés és az átlagos szerelvényhossz.

**Minta kimenet:**

```text
Összes utas: 15 476 fő
Összes kocsi: 321
Átlagos utasszám: 303,5 fő/járat
Átlagos késés: 8,45 perc
Átlagos szerelvényhossz: 6,3 kocsi
```

> **Új elem: összegzés és átlag (`Sum`, `Average`)**
>
> Az összegzés tétele ciklussal és LINQ-val:
>
> ```csharp
> int passengers = 0;
> foreach (Train train in trains)
> {
>     passengers += train.Passengers;
> }
>
> int passengers = trains.Sum(t => t.Passengers);
> ```
>
> Itt a lambda nem feltétel, hanem **kiválasztás**: megmondja, a vonat melyik adatát kell összeadni. Olvasd így: „add össze a `t` vonatok utasszámát”.
>
> Az `Average` ugyanígy működik, és az átlagot adja. Az eredménye mindig `double`, akkor is, ha egész számokat átlagolsz:
>
> ```csharp
> double averageDelay = trains.Average(t => t.Delay);
> ```
>
> A kétféle lambdát a metódus dönti el: a `Count` **feltételt** vár (igaz vagy hamis), a `Sum` és az `Average` **számot**. Ha felcseréled, a fordító szól.
>
> Bővebben: [Enumerable.Sum](https://learn.microsoft.com/dotnet/api/system.linq.enumerable.sum), [Enumerable.Average](https://learn.microsoft.com/dotnet/api/system.linq.enumerable.average), [összesítő műveletek](https://learn.microsoft.com/dotnet/csharp/linq/standard-query-operators/aggregation-operations)

**Működés:**

1. Új projekt; a `Train` osztály és a beolvasás ugyanaz, mint a 12.1 feladatban.
2. Számold ki `Sum` metódussal az összes utast és az összes kocsit.
3. Számold ki `Average` metódussal az átlagos utasszámot (egy tizedesjegy), az átlagos késést (két tizedesjegy) és az átlagos szerelvényhosszt (egy tizedesjegy).
4. Az utasszámot ezres tagolással írd ki: `{passengers:N0}`.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Összes utas, összes kocsi | 15 476 és 321 |
| Átlagos utasszám `Average` metódussal | 303,5 |
| Átlagos utasszám így: `trains.Sum(t => t.Passengers) / trains.Count` | 303: egész osztás, a tört rész elveszett |
| Átlagos késés | 8,45 perc; ebben a pontosan induló járatok 0 perce is benne van |
| `int average = trains.Average(t => t.Cars);` | fordítási hiba: az `Average` eredménye `double` |

**Továbbfejlesztési lehetőségek:**

- Hány ülőhely indult el összesen, ha egy kocsiban 80 hely van? A szorzás a lambdába kerül: `t => t.Cars * 80`.
- Hány percet késtek a vonatok összesen? Ez hány óra és hány perc?
- Írd ki, a járatok hány százaléka indult késve (a 12.1 számából és a lista elemszámából, egy tizedesjegyre).

---

## 12.3 A nap rekordjai

**Cél:** a nap szélsőértékei: a legnagyobb késés és a legtöbbet késő járat, az első és az utolsó indulás, a legkevesebb utast vivő járat, a leghosszabb szerelvény, a legolcsóbb jegy.

**Minta kimenet:**

```text
A legnagyobb késés: 47 perc
A legtöbbet késő járat: EC955 (Kolozsvár, 06:17)
Ennyi járat késett 47 percet: 2
Az első járat 05:05-kor, az utolsó 20:50-kor indult.
A legkevesebb utast vitte: S136 (Vác, 79 fő)
A leghosszabb szerelvény: EC904 (10 kocsi)
A legolcsóbb jegy: 790 Ft
EC955 (nemzetközi) Kolozsvár, 06:17, 5. vágány, 8 kocsi, 371 utas, késés: 47 perc
```

> **Új elem: a legnagyobb érték és a legnagyobb elem (`Max` és `MaxBy`)**
>
> A szélsőérték-kiválasztásnak két kérdése van, és nem ugyanaz a válasz rájuk:
>
> | A kérdés | Metódus | Az eredmény |
> |---|---|---|
> | **Mennyi** a legnagyobb késés? | `trains.Max(t => t.Delay)` | egy szám: `47` |
> | **Melyik vonat** késett a legtöbbet? | `trains.MaxBy(t => t.Delay)` | egy `Train` objektum, minden adatával |
>
> ```csharp
> int maxDelay = trains.Max(t => t.Delay);
> Train mostLate = trains.MaxBy(t => t.Delay);
> Console.WriteLine($"{mostLate.Number} ({mostLate.Destination}): {mostLate.Delay} perc");
> ```
>
> A `Min` és a `MinBy` ugyanez a legkisebbre. Ha a feladat nevet, címet, járatszámot kér a szélsőértékhez, szinte mindig a `MaxBy` vagy a `MinBy` kell.
>
> Mi van **holtversenynél**? Ha több elem is a legnagyobb, a `MaxBy` az **elsőt** adja vissza közülük (ugyanúgy, mint a `>` jellel írt ciklus). Hogy hány ilyen van, azt a `Count` mondja meg: `trains.Count(t => t.Delay == maxDelay)`.
>
> Nem csak számnak van legnagyobbja: időpontra, dátumra, szövegre (ábécérend) is működik: `trains.Min(t => t.Departure)`.
>
> Bővebben: [Enumerable.Max](https://learn.microsoft.com/dotnet/api/system.linq.enumerable.max), [Enumerable.MaxBy](https://learn.microsoft.com/dotnet/api/system.linq.enumerable.maxby)

**Működés:**

1. Új projekt, a szokásos kezdéssel.
2. Írd ki a legnagyobb késést (`Max`), majd a legtöbbet késő járat számát, célállomását és indulási idejét (`MaxBy`).
3. Írd ki, hány járat késett ugyanennyit.
4. Írd ki az első és az utolsó indulás időpontját.
5. Írd ki a legkevesebb utast vivő járatot, a leghosszabb szerelvényt és a legolcsóbb jegy árát.
6. Végül írd ki a legtöbbet késő járatot egyben is: `Console.WriteLine(mostLate);`. Ez a `ToString()` metódusodat hívja.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A legnagyobb késés | 47 perc |
| A legtöbbet késő járat | EC955 (Kolozsvár); az IC665 (Nyíregyháza) is 47 percet késett, de később indult |
| `Console.WriteLine(trains.Max(t => t.Delay).Number);` | fordítási hiba: a `Max` számot ad, annak nincs `Number` tulajdonsága |
| A leghosszabb szerelvény | EC904, 10 kocsi; két 10 kocsis vonat van, ez indult előbb |
| A `ToString()` metódust törlöd a `Train` osztályból | az utolsó sor csak ennyi: `Train` |
| A legdrágább jegy (`Max`) és a hozzá tartozó járat (`MaxBy`) | 14 500 Ft, EC955 |

**Továbbfejlesztési lehetőségek:**

- Írd ki a legtöbb utast vivő járat minden adatát.
- Mennyi idő telt el az első és az utolsó indulás között? (Két `TimeOnly` különbsége `TimeSpan`.)
- Melyik a legkisebb és a legnagyobb sorszámú vágány, amelyről ma vonat indult?

> **Háttér: a `MaxBy` fiatal metódus**
>
> A LINQ 2007-ben jelent meg (1.2 feladat, a C# családfája), a `MaxBy` és a `MinBy` viszont csak 2021-ben, a .NET 6-tal került bele. Addig a „melyik a legnagyobb?” kérdésre kerülőúton lehetett felelni: a programozók csökkenő sorrendbe rendezték a listát, és az első elemét vették (a rendezés a 14., az első elem a 13. fejezet témája).
>
> Ezért látsz régebbi programokban és sok internetes válaszban `OrderByDescending(…).First()` alakot ott, ahová ma `MaxBy` való. Mindkettő jó eredményt ad; a `MaxBy` rövidebb, és pontosan azt mondja, amit keresel.

---

## 12.4 Csak az InterCity

**Cél:** az eddigi kérdések az összes vonatra vonatkoztak. Most csak a vonatok egy részére: az InterCity járatok utasai és átlagos késése, a **késő** járatok átlagos késése, a legtöbb utast vivő személyvonat, a bécsi járatok legnagyobb késése.

**Minta kimenet:**

```text
InterCity járatok: 16
InterCity-utasok: 6 045 fő
Az InterCity-k átlagos késése: 11,4 perc
A késő járatok átlagos késése: 11,6 perc
A legtöbb utast vivő személyvonat: S288 (Vác, 367 fő)
A bécsi járatok legnagyobb késése: 8 perc
Nincs tehervonat a listában.
```

> **Új elem: előbb szűrés, utána összesítés (`Where`)**
>
> A `Sum`, az `Average`, a `Max` és a `MaxBy` lambdája azt mondja meg, **mit** kell összesíteni, azt nem, hogy **mely elemeken**. A szűrést a `Where` végzi: feltételt kap (mint a `Count`), és csak azokat az elemeket engedi tovább, amelyekre a feltétel igaz.
>
> ```csharp
> int icPassengers = trains
>     .Where(t => t.Type == "InterCity")
>     .Sum(t => t.Passengers);
> ```
>
> Olvasd balról jobbra: „a vonatok közül azok, amelyek InterCityk; ezeknek az utasszáma összeadva”. A metódusokat ponttal fűzöd egymás után, ez a **láncolás** (method chaining). Hosszabb láncot tördelj úgy, hogy minden sor ponttal kezdődjön.
>
> Ugyanez ciklussal az a megszokott minta, ahol az `if` a ciklusmagban van:
>
> ```csharp
> int icPassengers = 0;
> foreach (Train train in trains)
> {
>     if (train.Type == "InterCity")
>     {
>         icPassengers += train.Passengers;
>     }
> }
> ```
>
> Az eddig tanult metódusok közül a `Count` az egyetlen, amely a feltételt maga is fogadja: a `trains.Count(t => t.Delay > 5)` és a `trains.Where(t => t.Delay > 5).Count()` ugyanazt adja. A rövidebbet használd.
>
> Bővebben: [Enumerable.Where](https://learn.microsoft.com/dotnet/api/system.linq.enumerable.where), [szűrés](https://learn.microsoft.com/dotnet/csharp/linq/standard-query-operators/filtering-data)

> **Új elem: az üres sorozat**
>
> Mi történik, ha a szűrés után egyetlen elem sem marad? A listában nincs tehervonat:
>
> | Lekérdezés a tehervonatokra | Eredmény |
> |---|---|
> | `Count(…)` | `0` |
> | `Where(…).Sum(…)` | `0` |
> | `Where(…).Average(…)` | a program leáll: `InvalidOperationException: Sequence contains no elements` |
> | `Where(…).Max(…)`, `Min(…)` | ugyanez a hiba |
> | `Where(…).MaxBy(…)`, `MinBy(…)` | `null` („nincs ilyen objektum”); a hiba akkor jön, amikor egy tulajdonságát kérdezed: `NullReferenceException` |
>
> Nulla darab számnak nincs átlaga és nincs legnagyobbja. Ha nem biztos, hogy van megfelelő elem (például a feltétel a felhasználótól jön), előbb számold meg:
>
> ```csharp
> if (trains.Count(t => t.Type == type) > 0)
> {
>     double average = trains.Where(t => t.Type == type).Average(t => t.Delay);
>     Console.WriteLine($"Átlagos késés: {average:F1} perc");
> }
> else
> {
>     Console.WriteLine("Nincs ilyen vonat a listában.");
> }
> ```
>
> A 13. fejezetben erre az `Any` metódust fogod használni.

**Működés:**

1. Új projekt, a szokásos kezdéssel.
2. Írd ki az InterCity járatok számát, utasaik számát és átlagos késésüket.
3. Írd ki a **késő** járatok átlagos késését: csak azokat a járatokat vedd figyelembe, amelyek késtek.
4. Írd ki a legtöbb utast vivő személyvonatot és a bécsi járatok legnagyobb késését.
5. Számold ki a tehervonatok (`teher`) átlagos késését úgy, hogy a program ne álljon le, ha ilyen vonat nincs. A keresett típus legyen konstans.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| InterCity-utasok | 6 045 fő (az összes utas 15 476 volt) |
| A késő járatok átlagos késése | 11,6 perc; az összes járaté 8,45 volt, mert abban a 14 pontos járat 0 perce is benne van |
| A `Where` sort kihagyod az InterCity-utasoknál | 15 476: szűrés nélkül az összes utast kapod |
| A legtöbb utast vivő személyvonat | S288 (Vác, 367 fő); az összes vonat közül nem ez a legteltebb |
| A tehervonatos részben kiveszed az `if` vizsgálatot | `InvalidOperationException: Sequence contains no elements` |
| A konstanst `gyors` értékre írod át | a program kiírja a gyorsvonatok átlagos késését |

**Továbbfejlesztési lehetőségek:**

- Kérj be egy célállomást, és írd ki az oda induló járatok számát, összes utasát és a legkorábbi indulást. Ha oda nem indul vonat, a program ezt írja ki.
- Mennyi a délelőtti és a délutáni járatok átlagos késése külön?
- Melyik a legolcsóbb jegy a legalább 8 kocsis vonatokon?

> **Háttér: lekérdezés a nyelvben**
>
> A LINQ előtt a programozó háromféleképpen kérdezett: a listát ciklussal járta be, az adatbázisnak SQL-mondatot küldött szövegként, az XML-fájlokhoz megint más eszközt használt. A szövegként írt SQL-t a fordító nem látta: az elgépelt oszlopnév csak futás közben derült ki.
>
> A LINQ neve (Language Integrated Query, nyelvbe épített lekérdezés) erre felel: a lekérdezés a nyelv része lett. Ugyanaz a `Where` és ugyanaz a `Sum` működik listán, fájl sorain és adatbázison, a fordító pedig ellenőrzi a neveket és a típusokat. Hasonló eszközt ma a legtöbb nyelvben találsz: a Pythonban a listaértelmezést (list comprehension), a JavaScriptben a `filter` és a `map` metódust.

---

## 12.5 Kihasználtság és bevétel

**Cél:** a vasúttársaság gazdasági osztálya a nap bevételét és a vonatok kihasználtságát kéri. Egy kocsiban 80 ülőhely van. Az adatok egyike sincs a fájlban: mindet a meglévő mezőkből kell **kiszámolni**.

**Minta kimenet:**

```text
Jegybevétel: 73 766 470 Ft
Férőhelyek: 25 680, utasok: 15 476, üres helyek: 10 204
Kihasználtság összesen: 60,3%
A járatok átlagos kihasználtsága: 60,6%
A legzsúfoltabb járat: IC972 (Pécs), 100,0%
A legnagyobb bevételű járat: EC603 (Bécs), 5 385 600 Ft
Egy kocsira jutó utasok átlaga: 48,52
```

> **Új elem: számolás a lambdában**
>
> A lambda nyila után nem csak egy tulajdonság állhat, hanem bármilyen kifejezés, amely a paraméterből kiszámolható:
>
> ```csharp
> int income = trains.Sum(t => t.Passengers * t.Price);
> Train bestIncome = trains.MaxBy(t => t.Passengers * t.Price);
> ```
>
> Az első: „add össze vonatonként az utasszám és a jegyár szorzatát”. A második: „melyik vonatnál a legnagyobb ez a szorzat”.
>
> A lambdában is van **egész osztás**: két `int` hányadosa itt is egész. A `t.Passengers / t.Cars` levágja a tört részt, még mielőtt az `Average` bármit átlagolna. Az egyik tagot alakítsd `double` típusúvá:
>
> ```csharp
> double perCar = trains.Average(t => (double)t.Passengers / t.Cars);
> ```
>
> A **nagy összegekre** is figyelj: az `int` legfeljebb kb. 2,1 milliárdig tud számolni (1.3 feladat). Ha az **összeg** ebbe nem fér bele, a `Sum` nem ad csendben hibás eredményt, hanem leáll (`OverflowException`). A lambdán belüli **szorzásra** ez nem igaz: ha a szorzat nem fér el az `int` típusban, csendben hibás, akár negatív szám lesz belőle. Ezért a lambdában az **első tényezőt** kell `long` típusra váltani: `t => (long)t.Passengers * t.Price`. Így a szorzás és az összegzés is `long` típussal történik; a `(long)(t.Passengers * t.Price)` már késő, ott a szorzás még `int`.
>
> Ha ugyanaz a képlet több helyen is kell (itt a kihasználtság), tedd az osztályba **számított tulajdonságként** (08. fejezet), és a lambdában már csak a nevét írd: `t => t.Load`.

**Működés:**

1. Új projekt, a szokásos kezdéssel. Az egy kocsira jutó ülőhelyek száma konstans: `const int SeatsPerCar = 80;`.
2. Számold ki a napi jegybevételt (minden utas megvette a teljes árú jegyet).
3. Számold ki az összes férőhelyet, az összes utast és az üres helyek számát.
4. A kihasználtságot kétféleképpen számold ki, mert két különböző kérdés:
   - **összesen:** az összes utas osztva az összes férőhellyel;
   - **a járatok átlaga:** vonatonként kiszámolt kihasználtság átlaga.
5. Írd ki a legzsúfoltabb járatot (a legnagyobb kihasználtságút) és a legnagyobb bevételt hozó járatot.
6. Írd ki, átlagosan hány utas jutott egy kocsira (a vonatonkénti hányadosok átlaga, két tizedesjegyre).

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Jegybevétel | 73 766 470 Ft |
| Férőhelyek, utasok, üres helyek | 25 680, 15 476, 10 204 (az első kettő különbsége a harmadik) |
| A kétféle kihasználtság | 60,3% és 60,6%: nem ugyanaz. Az elsőben a hosszú vonatok többet nyomnak a latban, a másodikban minden vonat egyformán számít |
| A legzsúfoltabb járat | IC972 (Pécs), 100,0%: minden helye elkelt |
| A legnagyobb bevételű járat | EC603 (Bécs), 5 385 600 Ft; nem ez vitte a legtöbb utast |
| Az egy kocsira jutó utasok átlaga `(double)` nélkül | 48,08 a helyes 48,52 helyett: vonatonként elveszett a tört rész, hibaüzenet nincs |
| A bevételt százszorosára szorzod a lambdában (`* 100`) | `OverflowException`: az összeg nem fér el az `int` típusban |

**Továbbfejlesztési lehetőségek:**

- A `Train` osztály kapjon `Seats`, `FreeSeats`, `Load` és `Income` számított tulajdonságot, és írd át a lekérdezéseket ezekre.
- Hány járat indult félig sem telve (50% alatti kihasználtság)?
- Mennyi lett volna a bevétel, ha a 15 percnél többet késő járatok utasai a jegyár felét visszakapják?

---

## 12.6 Színházi november

**Cél:** záró feladat. A városi színház novemberi előadásainak adatai a `theatre.csv` fájlban vannak. Készíts programot, amely a gazdasági igazgató tíz kérdésére válaszol. Minden választ LINQ-val adj meg; a kiírás formáját a minta mutatja.

A fájl eleje:

```text
Datum,Cim,Mufaj,Terem,Ferohely,EladottJegy,Jegyar_Ft
2026-11-03,A molnár lánya,dráma,Nagyterem,320,211,5900
2026-11-04,Tavaszi zápor,musical,Nagyterem,320,293,7900
```

**Minta kimenet:**

```text
1. feladat: 30 előadás volt novemberben.
2. feladat: 4 713 jegy kelt el.
3. feladat: a bevétel 29 025 700 Ft.
4. feladat: 3 telt házas előadás volt.
5. feladat: az átlagos kihasználtság 72,1%.
6. feladat: a legtöbb néző: Éjféli vonat, 11. 07., 320 fő.
7. feladat: a legkevesebb néző 19 fő volt, először ekkor: Üres szék, 11. 10.; összesen 2 ilyen előadás volt.
8. feladat: a vígjátékok átlagos nézőszáma 145,4 fő.
9. feladat: a hétvégi előadások bevétele 15 837 200 Ft.
10. feladat: november 15. után 14 előadás volt.
```

**Működés:**

1. Készíts `Show` osztályt: `Date` (`DateTime`), `Title`, `Genre`, `Room`, `Seats`, `Sold`, `Price`. Olvasd be a fájlt, és írd ki az előadások számát.
2. Hány jegy kelt el összesen?
3. Mennyi volt a havi bevétel?
4. Hány előadás volt telt házas (minden hely elkelt)?
5. Mennyi az előadások átlagos kihasználtsága (előadásonként az eladott jegyek és a férőhelyek aránya, ezek átlaga, százalékban, egy tizedesjegyre)?
6. Melyik előadáson volt a legtöbb néző? Írd ki a címét, a napját és a nézőszámot.
7. Mennyi volt a legkisebb nézőszám, melyik előadáson fordult elő először, és hány ilyen előadás volt?
8. Mennyi a vígjátékok (`vígjáték`) átlagos nézőszáma?
9. Mennyi bevételt hoztak a szombati és vasárnapi előadások?
10. Hány előadás volt november 15. **után**? A dátumot így add meg: `new DateTime(2026, 11, 15)`.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| 1–3. feladat | 30 előadás, 4 713 jegy, 29 025 700 Ft |
| 4. feladat | 3 telt ház |
| 5. feladat `(double)` nélkül | 10,0%: a három telt házas előadás hányadosa 1, a többié 0. A helyes érték 72,1% |
| 7. feladat | 19 fő; két ilyen előadás volt, az első az Üres szék november 10-én |
| 9. feladat | 15 837 200 Ft, a havi bevétel több mint fele |
| 10. feladat | 14; `>=` jellel 16, mert 15-én két előadás volt |
| 10. feladat így: `new DateTime(2026 - 11 - 15, 1, 1)` | 30: a `2026 - 11 - 15` kivonás, az eredménye a 2000. év |

**Továbbfejlesztési lehetőségek:**

- Melyik teremben mennyi volt az átlagos nézőszám? (Termenként egy-egy `Where`; a 16. fejezetben ezt egy lépésben oldod meg.)
- Melyik volt a legnagyobb bevételű előadás, és a havi bevétel hány százalékát adta?
- Kérj be egy műfajt; a program írja ki az előadásai számát és átlagos kihasználtságát, vagy azt, hogy ilyen műfaj nem volt műsoron.

---

## Tétel, LINQ, SQL

Ugyanaz a kérdés háromféleképpen. A ciklus kezdőértékét és frissítését a 06. fejezetből ismered; az SQL oszlop azoknak szól, akik már tanultak adatbázis-kezelést (a tábla neve `trains`, az oszlopoké a tulajdonságoké). Az „első n sor” írásmódja adatbázis-kezelőnként eltér: a táblázatok a MySQL, a MariaDB, a PostgreSQL és az SQLite alakját mutatják (`… LIMIT 1`); SQL Serveren ugyanez `SELECT TOP 1 …`.

| A kérdés | Tétel (ciklus) | LINQ | SQL |
|---|---|---|---|
| Hány elem van? | – | `trains.Count` | `SELECT COUNT(*) FROM trains` |
| Hány olyan van, amely…? | megszámlálás: `0`, feltétel esetén `++` | `trains.Count(t => t.Delay > 0)` | `SELECT COUNT(*) FROM trains WHERE delay > 0` |
| Mennyi összesen? | összegzés: `0`, `+=` | `trains.Sum(t => t.Passengers)` | `SELECT SUM(passengers) FROM trains` |
| Mennyi átlagosan? | összegzés, majd osztás | `trains.Average(t => t.Delay)` | `SELECT AVG(delay) FROM trains` |
| Mennyi a legnagyobb? | maximumkiválasztás: az első elem értéke | `trains.Max(t => t.Delay)` | `SELECT MAX(delay) FROM trains` |
| Melyik a legnagyobb? | maximumkiválasztás: az első elem | `trains.MaxBy(t => t.Delay)` | `SELECT * FROM trains ORDER BY delay DESC LIMIT 1` |
| …csak bizonyos elemekre | `if` a ciklusmagban | `trains.Where(…).Sum(…)` | `… WHERE type = 'InterCity'` |

## Összefoglalás

- A LINQ a programozási tételek kész megvalósítása: te csak a feltételt vagy a kiválasztott adatot adod meg, lambdakifejezéssel.
- Lambda: `t => t.Delay > 0`. A nyíl előtt a lista egy eleme, utána az, amit kiszámolsz belőle.
- `Count(feltétel)`: hány elemre igaz. `Sum(adat)`, `Average(adat)`: összeg és átlag; az átlag mindig `double`.
- `Max`, `Min`: a legnagyobb, legkisebb **érték**. `MaxBy`, `MinBy`: a legnagyobb, legkisebb értékhez tartozó **elem**. Holtversenynél az első.
- Szűrés az összesítés előtt: `Where(feltétel)`, utána ponttal a többi.
- Üres sorozat: a `Count` és a `Sum` 0-t ad, az `Average`, a `Max` és a `Min` hibával leáll, a `MaxBy` és a `MinBy` `null` értéket ad.
- A lambdában is van egész osztás: ha tört eredmény kell, az egyik tag legyen `double`.

A fejezet mintái egy programban:

```csharp
#nullable disable
List<Student> students =
[
    new() { Name = "Antal Lili", Group = "A", Points = 72 },
    new() { Name = "Bodó Máté", Group = "B", Points = 38 },
    new() { Name = "Cseh Anna", Group = "A", Points = 91 },
    new() { Name = "Dudás Bence", Group = "B", Points = 55 },
    new() { Name = "Erdős Dóra", Group = "A", Points = 91 },
];

Console.WriteLine($"Létszám: {students.Count}");                              // a lista tulajdonsága
Console.WriteLine($"A csoport: {students.Count(s => s.Group == "A")} fő");    // megszámlálás
Console.WriteLine($"Összpontszám: {students.Sum(s => s.Points)}");            // összegzés
Console.WriteLine($"Átlag: {students.Average(s => s.Points):F1}");            // átlag
Console.WriteLine($"Legjobb pontszám: {students.Max(s => s.Points)}");        // a legnagyobb ÉRTÉK
Student weakest = students.MinBy(s => s.Points);                              // a legkisebb ELEM
Console.WriteLine($"Leggyengébb: {weakest.Name} ({weakest.Points} pont)");

double groupAverage = students.Where(s => s.Group == "B").Average(s => s.Points);   // előbb szűrés
Console.WriteLine($"B csoport átlaga: {groupAverage:F1}");

if (students.Count(s => s.Group == "C") == 0)                                 // üres sorozatra nincs átlag
{
    Console.WriteLine("C csoport nincs.");
}

class Student          // a rövidség kedvéért itt egy fájlban
{
    public string Name { get; set; }
    public string Group { get; set; }
    public int Points { get; set; }
}
```

A kimenete:

```text
Létszám: 5
A csoport: 3 fő
Összpontszám: 347
Átlag: 69,4
Legjobb pontszám: 91
Leggyengébb: Bodó Máté (38 pont)
B csoport átlaga: 46,5
C csoport nincs.
```

## Mit ír ki?

Előbb gondold végig papíron, utána futtasd le.

**1.** Egyszerű tömbökön a lambda paramétere maga az elem (egy szám vagy egy szöveg):

```csharp
int[] numbers = [4, 9, 2, 9, 5];
string[] words = ["alma", "szilva", "dió", "barack", "meggy"];

Console.WriteLine($"A: {numbers.Count(n => n > 4)}");
Console.WriteLine($"B: {numbers.Sum(n => n / 2)}");
Console.WriteLine($"C: {numbers.Max()} {numbers.Count(n => n == numbers.Max())}");
Console.WriteLine($"D: {numbers.Where(n => n % 2 == 1).Average()}");
Console.WriteLine($"E: {words.Max(w => w.Length)} {words.MaxBy(w => w.Length)}");
Console.WriteLine($"F: {words.Count(w => w.Contains('a'))} {words.Sum(w => w.Length)}");
Console.WriteLine($"G: {words.Min()} {words.MinBy(w => w.Length)}");
Console.WriteLine($"H: {numbers.Average():F1} {numbers.Sum() / numbers.Length}");
```

**2.** Objektumok listáján. Melyik sor állna le hibával, ha az F sorban `Sum` helyett `Average` állna?

```csharp
List<Song> songs =
[
    new() { Title = "Hajnal", Seconds = 235, Year = 2019 },
    new() { Title = "Köd", Seconds = 177, Year = 2021 },
    new() { Title = "Tenger", Seconds = 301, Year = 2019 },
    new() { Title = "Zápor", Seconds = 177, Year = 2023 },
];

Console.WriteLine($"A: {songs.Count(s => s.Year == 2019)}");
Console.WriteLine($"B: {songs.Sum(s => s.Seconds) / 60}");
Console.WriteLine($"C: {songs.Sum(s => s.Seconds / 60)}");
Console.WriteLine($"D: {songs.MinBy(s => s.Seconds).Title} {songs.MaxBy(s => s.Year).Title}");
Console.WriteLine($"E: {songs.Where(s => s.Year == 2019).Max(s => s.Seconds)}");
Console.WriteLine($"F: {songs.Where(s => s.Year > 2030).Sum(s => s.Seconds)}");
Console.WriteLine($"G: {songs.Where(s => s.Year > 2030).MaxBy(s => s.Seconds) == null}");
Console.WriteLine($"H: {songs.Count(s => s.Seconds == songs.Min(m => m.Seconds))}");

class Song
{
    public string Title { get; set; }
    public int Seconds { get; set; }
    public int Year { get; set; }
}
```

## Kapott program: a pályaudvar adatai ciklussal

A `ch12-station.cs` fájl a jegyzet `given-programs` mappájában van. Készíts új projektet a `Train` osztállyal, a program szövegét másold a `Program.cs` fájlba, és futtasd le. A program eleje a szokásos beolvasás, itt csak az utána következő hat részt látod.

```csharp
int longTrains = 0;
foreach (Train train in trains)
{
    if (train.Cars >= 8)
    {
        longTrains++;
    }
}
Console.WriteLine($"1. Legalább 8 kocsis szerelvények: {longTrains}");

int fastPassengers = 0;
foreach (Train train in trains)
{
    if (train.Type == "gyors")
    {
        fastPassengers += train.Passengers;
    }
}
Console.WriteLine($"2. A gyorsvonatok utasai: {fastPassengers}");
```

**A 3. és a 4. rész:**

```csharp
int localSum = 0;
int localCount = 0;
foreach (Train train in trains)
{
    if (train.Type == "személy")
    {
        localSum += train.Price;
        localCount++;
    }
}
Console.WriteLine($"3. A személyvonatok átlagos jegyára: {(double)localSum / localCount:F0} Ft");

int mostPassengers = trains[0].Passengers;
foreach (Train train in trains)
{
    if (train.Passengers > mostPassengers)
    {
        mostPassengers = train.Passengers;
    }
}
Console.WriteLine($"4. A legtöbb utas egy vonaton: {mostPassengers}");
```

**Az 5. és a 6. rész:**

```csharp
Train cheapestIc = null;
foreach (Train train in trains)
{
    if (train.Type == "InterCity" && (cheapestIc == null || train.Price < cheapestIc.Price))
    {
        cheapestIc = train;
    }
}
Console.WriteLine($"5. A legolcsóbb InterCity: {cheapestIc.Number} ({cheapestIc.Destination}), {cheapestIc.Price} Ft");

int lateBeforeNoon = 0;
int lateAfterNoon = 0;
foreach (Train train in trains)
{
    if (train.Delay > 0)
    {
        if (train.Departure.Hour < 12)
        {
            lateBeforeNoon++;
        }
        else
        {
            lateAfterNoon++;
        }
    }
}
Console.WriteLine($"6. Késő járatok: délelőtt {lateBeforeNoon}, délután {lateAfterNoon}");
```

**Előbb értsd meg:**

1. Melyik programozási tételt valósítja meg a hat ciklus? Írd melléjük megjegyzésben.
2. Miért `null` az 5. ciklus kezdőértéke, és miért nem `trains[0]`, mint a 4. ciklusban? Mit vizsgál a `cheapestIc == null` feltétel?
3. Mi történne a 3. és az 5. résznél, ha a listában nem volna személyvonat, illetve InterCity?
4. A legolcsóbb InterCity-jegy három vonaton is ugyanannyiba kerül. Melyiket írja ki a program, és miért?

**Módosítsd:**

1. Írd át mind a hat részt LINQ-ra, egyenként. Minden átírás után futtasd le: a kiírt számnak ugyanannak kell maradnia. A 6. részhez két `Count` kell.
2. Írd ki a gyorsvonatok átlagos utasszámát is egy tizedesjegyre.
3. Írd ki a legtöbbet késő személyvonatot (járatszám, célállomás, késés).
4. A program végén kérj be egy típust, és írd ki, hány ilyen járat volt, és mennyi az átlagos jegyáruk. Ha ilyen típusú vonat nem indult, a program ezt írja ki, és ne álljon le.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Az eredeti program | 12; 3660; 1540 Ft; 689; IC714 (Szeged), 4290 Ft; délelőtt 13, délután 24 |
| A LINQ-ra átírt program | pontosan ugyanez a hat sor |
| A 6. rész két száma együtt | 37, ahogy a 12.1 feladatban |
| A gyorsvonatok átlagos utasszáma | 281,5 |
| A legtöbbet késő személyvonat | S913 (Cegléd), 26 perc |
| A bekért típus `gyors` | 13 járat, átlagos jegyár: 3875 Ft |
| A bekért típus `teher` | `Ilyen típusú vonat nem indult.` |

## Gyakorló feladatok

A feladatokat LINQ-val oldd meg. Az 1–5. a `trains.csv`, a 6–9. a 09. fejezet fájljaival dolgozik (az osztályokat és a beolvasást onnan veheted át). Hármat közülük írj meg ciklussal is: a két eredménynek egyeznie kell.

1. **Vágányok.** Hány járat indult páratlan számú vágányról? Hány utas indult a 10-es vagy annál nagyobb sorszámú vágányokról?
2. **Reggeli csúcs.** Hány járat indult 6:00 és 9:00 között (a határokat is beleértve), és mennyi volt ezek átlagos utasszáma?
3. **Olcsó és drága.** Mennyi a legolcsóbb és a legdrágább jegy különbsége? Melyik járatokhoz tartoznak?
4. **Nemzetközi.** A nemzetközi járatok közül melyik vitte a legkevesebb utast, és mennyi a nemzetközi járatok összes bevétele?
5. **Egy célállomás.** Kérj be egy célállomást; írd ki az oda induló járatok számát, az első és az utolsó indulás idejét és az átlagos késést. Ha oda nem indul járat, a program ezt írja ki.
6. **Társasjátékok.** A `boardgames.csv` alapján: mennyi a legalább 8,0 értékelésű játékok átlagára; melyik a legrövidebb játék; hány játék játszható egyedül.
7. **Piac.** A `market-prices.csv` alapján: mennyibe kerül a legdrágább bio termék; mennyi a darabra, csomóra vagy üvegre árult termékek száma.
8. **Kölcsönző.** A `rentals.csv` alapján: mennyi a kölcsönzések átlagos hossza napban; melyik kölcsönzés hozta a legtöbb bevételt; mennyi volt az októberi bevétel.
9. **Hívások.** A `calls.csv` alapján: mennyi a mobilhívások átlagos hossza másodpercben; melyik volt a legdrágább hívás; mennyi a csúcsidős hívások összes díja.
10. **Keresd meg!** Keresd meg a Microsoft Learn oldalán az `Enumerable.Sum` leírását: milyen típusú számokat tud összeadni? Nézd meg a `Count` mellett a `LongCount` metódust is: miben különbözik? Végül olvasd el az `Enumerable.Max` leírásában, milyen kivételt dob üres sorozatra, és próbáld ki programmal.

> **Vizsgaszemmel.** A vizsgafeladatok kérdéseinek nagy része ebbe a fejezetbe tartozik: hány, mennyi összesen, mennyi átlagosan, melyik a legnagyobb. Ha a beolvasás megvan, ezekre egy-egy LINQ-sor a válasz, de a pontok a részleteken múlnak.
>
> - **Olvasd el kétszer, mit kérdez a feladat:** darabszámot vagy összeget; értéket (`Max`) vagy a hozzá tartozó elemet (`MaxBy`); „több mint” (`>`) vagy „legalább” (`>=`).
> - **Minden elemre vonatkozik a kérdés, vagy csak egy részükre?** Az utóbbihoz `Where` kell.
> - **A kiírás formáját a minta szerint add meg:** tizedesjegyek száma, mértékegység, sorszám.
> - **A gyanús eredményt ellenőrizd,** ha marad időd: egy gyors ciklussal, vagy a fájl néhány sorát fejben átszámolva.

<!-- pdf-page-break -->

# 13 – LINQ: sorozatból egy elem (eldöntés, kiválasztás, keresés)

| | |
|---|---|
| **Témakör** | eldöntés (`Any`, `All`); kiválasztás (`First`, `Last`, `Single`); keresés (`FirstOrDefault`, `LastOrDefault`, `SingleOrDefault`); a `null` vizsgálata (`is null`); az elem helye (`FindIndex`); a „nincs ilyen” ág |
| **Előfeltétel** | 12. fejezet: lambdakifejezés, `Count`, `Where`, üres sorozat; 06. fejezet: eldöntés, kiválasztás és keresés ciklussal (6.3); 08. fejezet: hivatkozás és `null` (8.4) |
| **Törzsfeladatok** | 13.1, 13.2, 13.4, 13.5, 13.7 |
| **Becsült idő** | kb. 8 tanóra |

Az előző fejezet kérdéseire többnyire egy szám volt a válasz. Most a 6.3 feladat három tétele következik LINQ-val; mindhárom a „van-e ilyen elem?” kérdés körül forog:

| Tétel | A kérdés | Mit tudunk előre? |
|---|---|---|
| **eldöntés** | Van-e ilyen? Mind ilyen? | semmit; a válasz igen vagy nem |
| **kiválasztás** | Melyik az első ilyen? | **biztosan van** ilyen elem |
| **keresés** | Van-e ilyen, és ha igen, melyik? | semmit; lehet, hogy nincs |

A kiválasztás és a keresés között egyetlen különbség van, de azon múlik, hogy a program leáll-e: a keresésnél a „nincs ilyen” esetet **neked kell** lekezelned. A fejezet nagyobb része erről szól.

A fejezet a 12. fejezet `trains.csv` fájljával és `Train` osztályával dolgozik. A vonatok indulási idő szerint rendezve állnak a fájlban; ezért az „első” a listában egyben a legkorábbit is jelenti.

**Olvasnivaló a fejezethez** (csharptutorial.hu, *Helló C#! Helló Világ!*): [LINQ sorozat és elem műveletek](https://csharptutorial.hu/docs/hellovilag-hellocsharp/8-nyelvi-szolgaltatasok/linq-sorozat-es-elem-muveletek/), [Lineáris keresés](https://csharptutorial.hu/docs/hellovilag-hellocsharp/7-algoritmusok/linearis-kereses/), [Null típus](https://csharptutorial.hu/docs/hellovilag-hellocsharp/5-osztalyok-objektumok/null-tipus/), [Null ellenőrzés lehetőségei](https://csharptutorial.hu/docs/hellovilag-hellocsharp/8-nyelvi-szolgaltatasok/null-ellenorzes-lehetosegei/).

---

## 13.1 Volt-e? Mind?

**Cél:** a forgalmi ügyeletes hat eldöntendő kérdést tesz fel a napról. A program mindegyikre `igen` vagy `nem` választ ad.

**Minta kimenet:**

```text
Volt 30 percnél nagyobb késés: igen
Indult járat Tihanyba: nem
Minden nemzetközi járat legalább 7 kocsis: igen
Minden InterCity pontosan indult: nem
Volt telt házas járat: igen
Minden jegy olcsóbb 15 000 Ft-nál: igen
```

> **Új elem: eldöntés (`Any`, `All`)**
>
> <!-- pdf-breakable -->
>
> Az eldöntés tétele ciklussal (6.3): a ciklus megáll az első találatnál vagy a lista végén, és utána az index megmondja, melyik történt.
>
> ```csharp
> int index = 0;
> while (index < trains.Count && trains[index].Delay <= 30)   // lép, amíg van elem, és az nem találat
> {
>     index++;
> }
> bool bigDelay = index < trains.Count;                       // a vége előtt állt meg: volt találat
> ```
>
> Ugyanez LINQ-val:
>
> ```csharp
> bool bigDelay = trains.Any(t => t.Delay > 30);     // van-e legalább egy ilyen?
> bool allCheap = trains.All(t => t.Price < 15000);  // mindegyik ilyen?
> ```
>
> Mindkettő feltételt vár, és `bool` értéket ad. Az `Any` az első találatnál megáll, az `All` az első ellenpéldánál: nem járják végig fölöslegesen a listát.
>
> A két metódus egymás tükörképe. „Nem mind pontos” ugyanazt jelenti, mint „van olyan, amelyik késett”:
>
> ```csharp
> bool notAllOnTime = !trains.All(t => t.Delay == 0);
> bool someLate = trains.Any(t => t.Delay > 0);        // ugyanaz az érték
> ```
>
> Ha a kérdés a vonatoknak csak egy részére vonatkozik, előbb szűrj: `trains.Where(t => t.Type == "InterCity").All(t => t.Delay == 0)`.
>
> Mi a helyzet az **üres sorozattal**? Az `Any` üres sorozatra hamis (nincs benne semmi, tehát ilyen sincs). Az `All` üres sorozatra **igaz**: nincs ellenpélda. A listában nincs tehervonat, ezért a „minden tehervonat pontosan indult” állítás igaz. Ha ez nem az, amit a feladat vár, előbb az `Any` metódussal nézd meg, van-e egyáltalán ilyen elem.
>
> A feltétel nélküli `trains.Any()` azt mondja meg, van-e a sorozatban bármi. Ez a 12.4 feladat `Count(…) > 0` vizsgálatának rövidebb és gyorsabb párja.
>
> Bővebben: [Enumerable.Any](https://learn.microsoft.com/dotnet/api/system.linq.enumerable.any), [Enumerable.All](https://learn.microsoft.com/dotnet/api/system.linq.enumerable.all)

**Működés:**

1. Új projekt, a szokásos kezdéssel (`Train` osztály, beolvasás).
2. Válaszolj a hat kérdésre `Any` vagy `All` metódussal. Előbb döntsd el mindegyikről, melyik kell.
3. Egy vonat telt házas, ha az utasok száma megegyezik a férőhelyek számával (kocsinként 80 hely).
4. A `bool` értéket ne `True`/`False` alakban írd ki, hanem szöveggel: `{(bigDelay ? "igen" : "nem")}`.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A hat válasz | igen, nem, igen, nem, igen, igen |
| „Volt pontosan 30 perces késés?” (`== 30`) | nem |
| „Volt legalább 47 perces késés?” és „Volt 47 percnél nagyobb?” | igen, illetve nem: a legnagyobb késés 47 perc |
| „Minden tehervonat pontosan indult?” | igen, pedig tehervonat nincs is: üres sorozatra az `All` igaz |
| `trains.All(t => t.Cars >= 3)` és `!trains.Any(t => t.Cars < 3)` | mindkettő igaz: ugyanazt kérdezik |
| A `Where` nélkül: `trains.All(t => t.Cars >= 7)` | nem: így már nem csak a nemzetközi járatokról szól a kérdés |

**Továbbfejlesztési lehetőségek:**

- Írd meg az egyik `All` kérdést ciklussal is. Ellenpéldát keress, ahogy a 6.3 feladatban: ha a ciklus a lista végéig ért, nem volt ellenpélda.
- Kérj be egy vágányszámot; indult-e onnan nemzetközi járat?
- Van-e olyan célállomás, ahová a nap első és utolsó járata is megy?

> **Háttér: minden egyszarvú kék**
>
> A logika két alapszava a „minden” és a „van olyan”. A matematikában külön jelük van: a „van olyan” jele a megfordított E betű (∃), a „minden” jele a fejre állított A betű (∀). Az elsőt Giuseppe Peano olasz matematikus használta 1897-ben, a másodikat Gerhard Gentzen német logikus vezette be 1935-ben, az első mintájára. A két jel neve **kvantor**. Az `Any` és az `All` ezeknek a programbeli megfelelője.
>
> A „minden egyszarvú kék” állítás a logika szerint igaz. Nem azért, mert az egyszarvúak kékek, hanem mert nincs egyszarvú: ahhoz, hogy az állítás hamis legyen, mutatni kellene egyet, amelyik nem kék. Ezt hívják **üres igazságnak** (vacuous truth), és az `All` pontosan így viselkedik az üres sorozaton.
>
> A hétköznapi beszédben ez furcsán hangzik. Aki azt mondja, hogy „minden tehervonat pontosan indult”, az közben azt is sejteti, hogy volt tehervonat. A program nem sejtet semmit: ha ez is számít, külön meg kell kérdezned (`Any`).

---

## 13.2 Az első és az utolsó

**Cél:** a menetrendi tábla kiemelt sorai: a nap első és utolsó járata, az első és az utolsó szegedi járat, az első délutáni járat, az első késő és az utolsó pontos járat.

**Minta kimenet:**

```text
A nap első járata: EC824 (Pozsony, 05:05)
A nap utolsó járata: S890 (Cegléd, 20:50)
Az első szegedi járat: IC714 (07:53)
Az utolsó szegedi járat: G782 (19:20)
Az első délutáni járat: S736 (Cegléd, 12:08)
Az első késő járat: S856 (4 perc)
Az utolsó pontos járat: G199 (20:23)
```

> **Új elem: kiválasztás (`First`, `Last`)**
>
> ```csharp
> Train first = trains.First();                                      // a lista első eleme
> Train firstSzeged = trains.First(t => t.Destination == "Szeged");  // az első, amelyre a feltétel igaz
> Train lastSzeged = trains.Last(t => t.Destination == "Szeged");    // az utolsó ilyen
> ```
>
> Az eredmény nem szám és nem `bool`, hanem a lista **egy eleme**: egy `Train` objektum, amelynek minden adatát használhatod.
>
> Az „első” mindig a lista sorrendjében értendő. A `trains` lista indulási idő szerint rendezett, ezért itt az első egyben a legkorábbi. Rendezetlen listán a „legkorábbi” kérdésre a `MinBy` felel (12.3 feladat), nem a `First`.
>
> A `First` és a `Last` arra való, amikor **biztosan van** megfelelő elem. Ha nincs, a program leáll:
>
> ```text
> System.InvalidOperationException: Sequence contains no matching element
> ```
>
> Bővebben: [Enumerable.First](https://learn.microsoft.com/dotnet/api/system.linq.enumerable.first), [Enumerable.Last](https://learn.microsoft.com/dotnet/api/system.linq.enumerable.last)

**Működés:**

1. Új projekt, a szokásos kezdéssel.
2. Válaszd ki a hét járatot `First`, illetve `Last` metódussal. A délutáni járat 12:00-kor vagy később indul.
3. Írd ki őket a minta szerint.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A nap első és utolsó járata | EC824 (05:05) és S890 (20:50) |
| `trains.First()` és `trains[0]` | ugyanaz a vonat |
| `trains.Last()` és `trains[trains.Count - 1]` | ugyanaz a vonat |
| Az első délutáni járat | S736, 12:08 |
| `trains.First(t => t.Destination == "Tihany")` | a program leáll: `Sequence contains no matching element` |
| Az első késő járat és a legtöbbet késő járat | S856 (4 perc), illetve EC955 (47 perc): az első nem a legnagyobb |

**Továbbfejlesztési lehetőségek:**

- Melyik az első legalább 9 kocsis szerelvény, és melyik az utolsó nemzetközi járat?
- Mennyi idő telik el az első és az utolsó szegedi járat indulása között?
- Melyik az első olyan járat, amely több mint 500 utast vitt?

---

## 13.3 Pontosan egy

**Cél:** néhány kérdésnél azt is tudjuk, hogy a válasz **egyetlen** elem: Egerbe naponta egy járat megy, egy járatszám egyszer szerepel, és ma egyetlen telt házas járat volt. A program ezeket írja ki, és közben ellenőrzi is, hogy tényleg egy van-e belőlük.

**Minta kimenet:**

```text
Az egri járat: G676, 06:29, 2. vágány
Az IC815: Debrecen, 15:20, 689 utas
A telt házas járat: IC972 (Pécs)
```

> **Új elem: pontosan egy elem (`Single`)**
>
> A `Single` azt az elemet adja vissza, amelyre a feltétel igaz, **ha pontosan egy ilyen van**. Minden más esetben leáll:
>
> | Hány elemre igaz a feltétel? | `First` | `Single` |
> |---|---|---|
> | egyre sem | hiba: `no matching element` | hiba: `no matching element` |
> | pontosan egyre | az az elem | az az elem |
> | többre | az első közülük | hiba: `more than one matching element` |
>
> A `Single` tehát ellenőrzés is: ha az adatokban hiba van (kétszer szerepel egy járatszám), nem kapsz csendben fél választ, hanem azonnal kiderül. Azonosító (járatszám, rendszám, kód) szerinti kiválasztásnál ezt használd.
>
> Bővebben: [Enumerable.Single](https://learn.microsoft.com/dotnet/api/system.linq.enumerable.single)

**Működés:**

1. Új projekt, a szokásos kezdéssel.
2. Válaszd ki `Single` metódussal az egri járatot, az `IC815` számú járatot és a telt házas járatot (13.1 feladat).
3. Írd ki őket a minta szerint.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A három járat | G676, IC815 (Debrecen), IC972 (Pécs) |
| `trains.Single(t => t.Destination == "Szeged")` | hiba: `Sequence contains more than one matching element` (hat szegedi járat van) |
| `trains.Single(t => t.Destination == "Tihany")` | hiba: `Sequence contains no matching element` |
| `trains.First(t => t.Destination == "Szeged")` | nincs hiba: IC714, az első a hat közül |
| `trains.Single(t => t.Destination == "Pozsony")` | EC824: Pozsonyba is egyetlen járat megy |

**Továbbfejlesztési lehetőségek:**

- Írd ki a nap egyetlen kolozsvári és egyetlen zágrábi járatát.
- Hány olyan célállomás van, ahová pontosan egy járat megy? (Előbb gondold végig ciklussal; a 16. fejezetben egy sorban megoldod.)

---

## 13.4 Hová utazol?

**Cél:** az utas beír egy célállomást; a program kiírja az oda induló **első** járatot és a jegy árát. Ha oda nem megy vonat, a program ezt közli, és nem áll le. A kis- és nagybetű ne számítson.

**Minta kimenet:**

```text
Hová utazol? «Miskolc»
Az első járat: G806 (gyors), 08:38, 7. vágány
Jegyár: 4 390 Ft
```

```text
Hová utazol? «Tihany»
Nem indul járat ide: Tihany
```

> **Új elem: keresés (`FirstOrDefault`) és az `is null` vizsgálat**
>
> <!-- pdf-breakable -->
>
> A célállomást a felhasználó adja meg, ezért nem tudhatod, lesz-e találat. A `First` ilyenkor veszélyes. A párja, a `FirstOrDefault` nem áll le, ha nincs megfelelő elem: ilyenkor az **alapértelmezett értéket** (default) adja vissza.
>
> ```csharp
> Train found = trains.FirstOrDefault(t => t.Destination == destination);
> ```
>
> Osztályoknál (referenciatípusoknál) az alapértelmezett érték a **`null`**, amelyet a 8.4 feladatban ismertél meg: a változó **nem mutat egyetlen objektumra sem**. A `null` nem üres vonat, hanem a vonat hiánya. Ha egy `null` értékű változó tulajdonságát kérdezed (`found.Number`), a program leáll:
>
> ```text
> System.NullReferenceException: Object reference not set to an instance of an object.
> ```
>
> Ezért a `FirstOrDefault` után **mindig** vizsgálat következik, mielőtt az eredményhez nyúlnál:
>
> ```csharp
> if (found is null)
> {
>     Console.WriteLine("Nem indul járat ide.");
> }
> else
> {
>     Console.WriteLine($"Az első járat: {found.Number}");
> }
> ```
>
> Az `is null` ugyanazt kérdezi, mint a 8.4 feladat `== null` vizsgálata, csak úgy írod le, ahogy kimondod. A párja az `is not null`. A jegyzet innentől ezt az alakot használja; más programokban mindkettővel találkozol.
>
> Ez a keresés tétele (6.3). Ott a ciklus után azt vizsgáltad, hogy az index a lista vége előtt állt-e meg; itt ugyanezt a `null` vizsgálata dönti el.
>
> | Ha biztosan van ilyen | Ha lehet, hogy nincs |
> |---|---|
> | `First` | `FirstOrDefault` + `is null` |
> | `Last` | `LastOrDefault` + `is null` |
> | `Single` | `SingleOrDefault` + `is null` (több találatnál ez is leáll) |
>
> Számoknál az alapértelmezett érték a `0`, ami megtévesztő lehet: `numbers.FirstOrDefault(n => n > 100)` nullát ad, ha nincs ilyen szám, pedig a 0 akár valódi elem is lehetne. Számsorozatnál ezért előbb az `Any` metódussal kérdezz.
>
> Bővebben: [Enumerable.FirstOrDefault](https://learn.microsoft.com/dotnet/api/system.linq.enumerable.firstordefault), [null](https://learn.microsoft.com/dotnet/csharp/language-reference/keywords/null), [Null ellenőrzés lehetőségei](https://csharptutorial.hu/docs/hellovilag-hellocsharp/8-nyelvi-szolgaltatasok/null-ellenorzes-lehetosegei/)

> **Új elem: összehasonlítás kis- és nagybetűtől függetlenül**
>
> ```csharp
> t.Destination.Equals(destination, StringComparison.CurrentCultureIgnoreCase)
> ```
>
> Az `==` betűre pontos: az `eger` nem egyenlő az `Eger` szöveggel. Az `Equals` második paramétere mondja meg, hogy a kis- és nagybetű különbsége ne számítson. A bekért szöveg széléről a szóközöket a `Trim()` vágja le.

**Működés:**

1. Új projekt, a szokásos kezdéssel.
2. Kérd be a célállomást; a széleiről vágd le a szóközöket.
3. Keresd meg `FirstOrDefault` metódussal az első oda induló járatot, kis- és nagybetűtől függetlenül.
4. Ha nincs ilyen, írd ki: `Nem indul járat ide:` és a beírt szöveg. Ha van, írd ki a járat számát, típusát, indulási idejét, vágányát, majd a jegy árát.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| `Miskolc` | G806 (gyors), 08:38, 7. vágány, 4 390 Ft |
| `Tihany` | `Nem indul járat ide: Tihany` |
| `eger` (kisbetűvel) | G676 (gyors), 06:29, 2. vágány, 3 390 Ft |
| `  Miskolc  ` (szóközökkel) | ugyanaz, mint az első sor |
| Az `if (found is null)` vizsgálatot kiveszed, a bemenet `Tihany` | `NullReferenceException` |
| A `FirstOrDefault` helyett `First`, a bemenet `Tihany` | `InvalidOperationException`: a hiba már a keresésnél jön |

**Továbbfejlesztési lehetőségek:**

- Írd ki az utolsó oda induló járatot is (`LastOrDefault`), és azt, hány járat megy oda összesen.
- A program addig kérdezzen, amíg a felhasználó üres sort nem ad meg.
- Ha a beírt szöveggel nem egyezik egy célállomás sem, a program ajánlja fel azokat, amelyek ugyanazzal a betűvel kezdődnek.

---

## 13.5 Hányadik?

**Cél:** az utas egy járatszámot ad meg. A program kiírja a járat adatait, azt, hogy a nap hányadik járata, és melyik járat indul közvetlenül előtte és utána.

**Minta kimenet:**

```text
Járatszám: «G676»
G676: Eger, 06:29, 2. vágány
A nap 5. járata.
Előtte indul: EC955 (06:17)
Utána indul: IC674 (06:41)
```

> **Új elem: az elem helye (`FindIndex`)**
>
> Néha nem maga az elem kell, hanem az, hogy **hol van** a listában, mert a szomszédjaira is szükség van. A `List<T>` `FindIndex` metódusa az első megfelelő elem indexét adja, vagy **−1**-et, ha nincs ilyen:
>
> ```csharp
> int index = trains.FindIndex(t => t.Number == number);
> if (index == -1)
> {
>     Console.WriteLine("Nincs ilyen járat.");
> }
> ```
>
> Ez a keresés tétele (6.3) készen; a −1 azt jelzi, hogy nincs találat, ahogy az `IndexOf` metódusnál (4.3). A `FindIndex` nem LINQ-metódus, hanem a lista sajátja; tömbnél így hívod: `Array.FindIndex(numbers, n => n > 4)`. Az utolsó megfelelő elem helyét a `FindLastIndex` adja.
>
> Az index birtokában a szomszédok: `trains[index - 1]` és `trains[index + 1]`. Mielőtt lekérdezed őket, ellenőrizd, hogy léteznek-e: az első elem előtt és az utolsó után nincs semmi (`ArgumentOutOfRangeException`).
>
> Bővebben: [List&lt;T&gt;.FindIndex](https://learn.microsoft.com/dotnet/api/system.collections.generic.list-1.findindex)

**Működés:**

1. Új projekt, a szokásos kezdéssel.
2. Kérd be a járatszámot. A szóközöket vágd le, és alakítsd nagybetűssé (`ToUpper()`), mert a fájlban minden járatszám nagybetűs.
3. Keresd meg a járat indexét. Ha nincs ilyen járat, írd ki; a következő két lépés az `else` ágba kerül.
4. Írd ki a járat adatait és a sorszámát (az index plusz 1).
5. Írd ki az előtte és az utána induló járatot. Az első járatnál `Előtte nem indul járat.`, az utolsónál `Utána nem indul járat.` jelenjen meg.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| `G676` | a nap 5. járata; előtte EC955 (06:17), utána IC674 (06:41) |
| `ec824` (kisbetűvel) | a nap 1. járata; `Előtte nem indul járat.`; utána IC774 (05:32) |
| `S890` | a nap 51. járata; előtte IC972 (20:32); `Utána nem indul járat.` |
| `X1` | `Nincs ilyen járat.` |
| Az `index > 0` vizsgálatot kiveszed, a bemenet `EC824` | `ArgumentOutOfRangeException`: a −1. elem nem létezik |

**Továbbfejlesztési lehetőségek:**

- Írd ki, hány perc telik el az előző járat indulása óta, és hány perc múlva indul a következő.
- Írd ki, hány járat indul még a megadott járat után ugyanarra a célállomásra.
- Keresd meg a megadott járat után az első olyan járatot, amely ugyanarról a vágányról indul (ciklus az `index + 1` helytől).

> **Háttér: miért éppen −1?**
>
> A `FindIndex` egyetlen számban két dolgot közöl: van-e ilyen elem, és ha van, hol. Ehhez kell egy érték, amely indexként biztosan nem fordulhat elő; ez a −1. Az ilyen, külön jelentéssel felruházott értéket a szakma **különleges értéknek** (sentinel value) hívja; ha egy adatsor végét jelzi, magyarul **végjel** a neve.
>
> Az ötlet a programozással egyidős. A lyukkártyás időkben az adatok végét gyakran egy megbeszélt, „lehetetlen” értéket tartalmazó utolsó kártya jelezte. A C nyelvben a szöveg végét ma is egy 0 kódú karakter mutatja. Te is írtál már ilyet: a névsor végét jelző üres sor (3.2 feladat) ugyanez az ötlet.
>
> A különleges érték addig jó, amíg biztosan nem lehet valódi adat. A −1 indexnek megfelel, mert index nem lehet negatív. A `FirstOrDefault` nullája számsorozatnál már nem ilyen: a 0 lehet valódi elem is (13.4). A `null` sem veszélytelen: aki elfelejti megvizsgálni, annak a programja leáll, ezért kapta a „milliárd dolláros tévedés” nevet (8.4).

---

## 13.6 Információs pult

**Cél:** a pályaudvar információs pultjának programja. Az utas megadja az úti célt és azt, mikortól tud indulni; a program megmondja a következő alkalmas járatot, és hogy utána hány járat megy még oda. A program addig fut, amíg az úti cél helyett üres sort nem kap.

**Minta kimenet:**

```text
Úti cél (üres sor: kilépés): «Szeged»
Legkorábbi indulás (óó:pp): «16:26»
  A következő járat: IC472 (InterCity), 16:26, 4. vágány, 4 290 Ft
  Utána még 1 járat indul ide.
Úti cél (üres sor: kilépés): «Szeged»
Legkorábbi indulás (óó:pp): «19:21»
  Ma már nem indul járat ide. Az utolsó 19:20-kor ment el.
Úti cél (üres sor: kilépés): «Tihany»
  Ide nem közlekedik járat.
Úti cél (üres sor: kilépés): «Győr»
Legkorábbi indulás (óó:pp): «reggel»
  Ez nem időpont.
Úti cél (üres sor: kilépés): «»
Jó utat!
```

**Működés:**

1. Új projekt, a szokásos kezdéssel. A párbeszéd `do`–`while` ciklusban fut, mint a 3.2 feladat névbekérése: a ciklusmag bekéri az úti célt, és ha az nem üres, válaszol rá; a ciklus addig ismétel, amíg az úti cél nem üres.
2. Az egy úti célra adott választ írd külön metódusba, hogy a ciklus rövid maradjon: `static void Inform(List<Train> trains, string destination)`. A következő lépések ennek a metódusnak a részei.
3. Ha a megadott célállomásra egyáltalán nem megy járat (`Any`), írd ki: `Ide nem közlekedik járat.` Minden további lépés az `else` ágba kerül.
4. Kérd be az időpontot, és ellenőrizd: `TimeOnly.TryParse(text, out TimeOnly from)`. Ha nem időpont: `Ez nem időpont.`; a keresés megint az `else` ágba kerül.
5. Keresd meg az első járatot, amely a megadott célállomásra megy, és a megadott időpontban **vagy később** indul (`FirstOrDefault`, a lambdában két feltétel `&&` jellel).
6. Ha nincs ilyen, írd ki, mikor ment el az utolsó oda induló járat. Itt már használhatod a `Last` metódust: a 3. lépés óta tudod, hogy van oda járat.
7. Ha van, írd ki az adatait, és azt, hogy utána még hány járat indul ugyanoda (`Count`).

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Szeged, 16:26 | IC472, 16:26: a pontosan akkor induló járat még elérhető (`>=`); utána még 1 járat |
| Szeged, 16:30 | G782, 19:20; utána még 0 járat |
| Szeged, 19:21 | `Ma már nem indul járat ide. Az utolsó 19:20-kor ment el.` |
| Eger, 07:00 | `Ma már nem indul…`, az utolsó 06:29-kor ment el |
| Tihany | `Ide nem közlekedik járat.`; az időpontot a program már nem kéri |
| Győr, majd `reggel`, `25:00` vagy `7` | `Ez nem időpont.` |
| Üres sor | `Jó utat!`, a program véget ér |

**Továbbfejlesztési lehetőségek:**

- A program a kis- és nagybetűt ne különböztesse meg a célállomásnál.
- Ha a következő járat késik, a program írja ki a várható tényleges indulást (`next.Departure.AddMinutes(next.Delay)`).
- Az utas megadhatja, legfeljebb mennyit szán a jegyre; a program csak az ennél nem drágább járatokat ajánlja.

---

## 13.7 Bajnokság

**Cél:** záró feladat. Egy megyei labdarúgó-bajnokság őszi idényének mérkőzései a `matches.csv` fájlban vannak, időrendben. Hat csapat játszik, mindenki mindenkivel oda-vissza. Készíts programot, amely válaszol a szövetség tíz kérdésére.

A fájl eleje:

```text
Fordulo,Datum,Hazai,Vendeg,HazaiGol,VendegGol,Nezok
1,2026-08-15,Tiszakanyar SE,Kőhíd FC,2,1,728
1,2026-08-16,Bükkalja FC,Vadvirág TE,3,2,643
```

**Minta kimenet:**

```text
1. feladat: 30 mérkőzés
2. feladat: volt gól nélküli mérkőzés
3. feladat: minden mérkőzésen volt legalább 100 néző
4. feladat: az első vendéggyőzelem: 1. forduló, 08. 15.: Rétköz SK – Homokhát SC 1:2
5. feladat: a Bükkalja FC utolsó hazai mérkőzése: 10. forduló, 10. 17.: Bükkalja FC – Tiszakanyar SE 2:0
6. feladat: az egyetlen mérkőzés 1000-nél több nézővel: 6. forduló, 09. 19.: Homokhát SC – Rétköz SK 5:4 (1240 néző)
7. feladat: volt legalább négygólos győzelem
8. feladat: a legtöbb gól: 6. forduló, 09. 19.: Homokhát SC – Rétköz SK 5:4 (9 gól)
9. feladat: az első gól nélküli mérkőzés a(z) 2. fordulóban volt
10. feladat: csapat neve: «Homokhát SC»
    Az első hazai győzelem: 5. forduló, 09. 12.: Homokhát SC – Vadvirág TE 4:0
```

**Működés:**

1. Készíts `Match` osztályt: `Round`, `Date`, `Home`, `Away`, `HomeGoals`, `AwayGoals`, `Spectators`; számított tulajdonság: `Goals` (a mérkőzés összes gólja). A `ToString()` a mintában látható alakot adja: `1. forduló, 08. 15.: Rétköz SK – Homokhát SC 1:2`. Olvasd be a fájlt, és írd ki a mérkőzések számát.
2. Volt-e gól nélküli mérkőzés?
3. Igaz-e, hogy minden mérkőzésen volt legalább 100 néző?
4. Melyik volt az idény első vendéggyőzelme?
5. Melyik volt a Bükkalja FC utolsó hazai mérkőzése?
6. Az idényben egyetlen mérkőzésen volt 1000-nél **több** néző. Melyiken? A megoldásod azt is ellenőrizze, hogy valóban csak egy ilyen volt.
7. Volt-e legalább négy gól különbségű győzelem? (`Math.Abs`)
8. Melyik mérkőzésen esett a legtöbb gól?
9. Hányadik fordulóban volt az első gól nélküli mérkőzés? (A 2. feladat után tudod, hogy volt ilyen.)
10. Kérj be egy csapatnevet. Ha ilyen csapat nincs a bajnokságban (sem hazaiként, sem vendégként nem szerepel), írd ki. Egyébként írd ki a csapat első hazai győzelmét, vagy azt, hogy otthon egyszer sem nyert.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| 1–3. feladat | 30 mérkőzés; volt gól nélküli; mindenhol volt legalább 100 néző |
| 4. feladat | Rétköz SK – Homokhát SC 1:2, már az 1. fordulóban |
| 6. feladat | Homokhát SC – Rétköz SK 5:4, 1240 néző |
| 6. feladat `>=` jellel | hiba: `Sequence contains more than one matching element`; a 8. fordulóban volt egy pontosan 1000 nézős mérkőzés is |
| 8. feladat | ugyanaz a mérkőzés, 9 gól |
| 10. feladat: `Homokhát SC` | 5. forduló, 09. 12.: Homokhát SC – Vadvirág TE 4:0 |
| 10. feladat: `Vadvirág TE` | `A(z) Vadvirág TE otthon egyszer sem nyert.` |
| 10. feladat: `Dunapart FC` | `Nincs ilyen csapat a bajnokságban.` |

**Továbbfejlesztési lehetőségek:**

- Hány pontot szerzett a bekért csapat? (Győzelem 3, döntetlen 1 pont; hazai és vendégmérkőzések külön `Count` hívással.)
- Melyik volt a bekért csapat legnagyobb arányú veresége?
- Volt-e olyan forduló, amelyben minden mérkőzés hazai győzelemmel végződött? (Fordulónként egy `Where` és egy `All`.)

---

## Tétel, LINQ, SQL

| A kérdés | Tétel (ciklus) | LINQ | SQL |
|---|---|---|---|
| Van-e olyan, amely…? | eldöntés: megálló ciklus; a lista vége előtt állt-e meg? | `trains.Any(t => t.Delay > 30)` | `SELECT COUNT(*) > 0 FROM trains WHERE delay > 30` |
| Mind olyan? | eldöntés ellenpéldával: megálló ciklus; a lista végéig ért-e? | `trains.All(t => t.Price < 15000)` | `SELECT COUNT(*) = 0 FROM trains WHERE NOT price < 15000` |
| Melyik az első? (biztosan van) | kiválasztás: ciklus az első találatig | `trains.First(t => …)` | `SELECT * FROM trains WHERE … ORDER BY departure LIMIT 1` |
| Melyik az egyetlen? | kiválasztás | `trains.Single(t => t.Number == "IC815")` | `SELECT * FROM trains WHERE number = 'IC815'` |
| Van-e, és ha igen, melyik? | keresés: megálló ciklus; ha a vége előtt állt meg, az index a találat helye | `trains.FirstOrDefault(t => …)` és `is null` | ugyanaz a lekérdezés; ha nincs találat, nulla sort ad |
| Hol van? Hányadik? | keresés | `trains.FindIndex(t => …)` | – (a táblának nincs sorrendje) |

*Más nyelvben:* a JavaScriptben az `Any`, az `All` és a `FirstOrDefault` párja a tömbök `some`, `every` és `find` metódusa. A `find` találat nélkül `undefined` értéket ad vissza; ezt ugyanúgy meg kell vizsgálni, mint itt a `null` értéket.

## Összefoglalás

- `Any(feltétel)`: van-e legalább egy ilyen elem. `All(feltétel)`: minden elem ilyen-e. Üres sorozatra az `Any` hamis, az `All` igaz.
- `First`, `Last`: az első, az utolsó megfelelő elem. Csak akkor használd, ha biztosan van ilyen; különben a program leáll.
- `Single`: az egyetlen megfelelő elem. Nulla és több találatnál is leáll, ezért ellenőrzésnek is jó.
- `FirstOrDefault`, `LastOrDefault`, `SingleOrDefault`: ha nincs megfelelő elem, `null` az eredmény (számoknál 0). Utánuk mindig `is null` vizsgálat áll.
- A `null` azt jelenti: a változó nem mutat objektumra (8.4). A tulajdonságát lekérdezni hiba (`NullReferenceException`).
- `FindIndex`: az elem helye a listában, vagy −1. Akkor kell, ha a szomszédos elemekre is szükség van.
- Amit a felhasználó ad meg, arra mindig a kereső változatot használd, és írd meg a „nincs ilyen” ágat.

A fejezet mintái egy programban:

```csharp
#nullable disable
List<Student> students =
[
    new() { Name = "Antal Lili", Group = "A", Points = 72 },
    new() { Name = "Bodó Máté", Group = "B", Points = 38 },
    new() { Name = "Cseh Anna", Group = "A", Points = 91 },
    new() { Name = "Dudás Bence", Group = "B", Points = 55 },
    new() { Name = "Erdős Dóra", Group = "A", Points = 91 },
];
const int PassLimit = 40;

Console.WriteLine($"Volt bukás: {students.Any(s => s.Points < PassLimit)}");          // van-e olyan?
Console.WriteLine($"Mindenki átment: {students.All(s => s.Points >= PassLimit)}");    // mind olyan?

Student firstTop = students.First(s => s.Points == 91);                    // biztosan van ilyen
Console.WriteLine($"Az első 91 pontos: {firstTop.Name}");
Student lastTop = students.Last(s => s.Points == 91);
Console.WriteLine($"Az utolsó 91 pontos: {lastTop.Name}");

Console.Write("Kit keresel? ");
string name = Console.ReadLine();
Student found = students.FirstOrDefault(s => s.Name == name);              // lehet, hogy nincs ilyen
if (found is null)
{
    Console.WriteLine("Nincs ilyen nevű tanuló.");
}
else
{
    int index = students.FindIndex(s => s.Name == name);                   // hányadik?
    Console.WriteLine($"{found.Name}: {found.Points} pont, a névsor {index + 1}. tanulója");
}

class Student          // a rövidség kedvéért itt egy fájlban
{
    public string Name { get; set; }
    public string Group { get; set; }
    public int Points { get; set; }
}
```

A kimenete, ha a keresett név `Dudás Bence`:

```text
Volt bukás: True
Mindenki átment: False
Az első 91 pontos: Cseh Anna
Az utolsó 91 pontos: Erdős Dóra
Kit keresel? «Dudás Bence»
Dudás Bence: 55 pont, a névsor 4. tanulója
```

## Mit ír ki?

Előbb gondold végig papíron, utána futtasd le.

**1.** Egyszerű tömbökön. Az egyik sor hibával leáll: melyik, és miért? (Azt a sort tedd megjegyzésbe, hogy a többit is lásd.)

```csharp
int[] numbers = [4, 9, 2, 9, 5];
string[] words = ["alma", "szilva", "dió", "barack", "meggy"];

Console.WriteLine($"A: {numbers.Any(n => n > 8)} {numbers.All(n => n > 2)}");
Console.WriteLine($"B: {numbers.First(n => n > 4)} {numbers.Last(n => n < 5)}");
Console.WriteLine($"C: {numbers.FirstOrDefault(n => n > 10)} {words.FirstOrDefault(w => w.Length > 10) is null}");
Console.WriteLine($"D: {words.First(w => w.Contains('a'))} {words.Last(w => w.Contains('a'))}");
Console.WriteLine($"E: {words.Single(w => w.Length == 3)}");
Console.WriteLine($"F: {Array.FindIndex(numbers, n => n == 9)} {Array.IndexOf(numbers, 7)}");
Console.WriteLine($"G: {words.Any(w => w.StartsWith("b")) && words.All(w => w.Length >= 3)}");
Console.WriteLine($"H: {numbers.Single(n => n == 9)}");
Console.WriteLine($"I: {numbers.Where(n => n > 100).All(n => n < 0)}");
```

**2.** Objektumok listáján. Itt az utolsó sor áll le: mi a hiba neve, és melyik korábbi sor árulta el előre?

```csharp
List<Book> books =
[
    new() { Title = "Árnyék", Pages = 312, Year = 2019 },
    new() { Title = "Bolygó", Pages = 148, Year = 2022 },
    new() { Title = "Csend", Pages = 420, Year = 2019 },
    new() { Title = "Delta", Pages = 148, Year = 2024 },
];

Console.WriteLine($"A: {books.Any(b => b.Pages > 400)} {books.All(b => b.Year > 2019)}");
Console.WriteLine($"B: {books.First(b => b.Pages == 148).Title} {books.Last(b => b.Pages == 148).Title}");
Console.WriteLine($"C: {books.Single(b => b.Year == 2022).Title}");
Book old = books.FirstOrDefault(b => b.Year < 2000);
Console.WriteLine($"D: {old is null}");
Console.WriteLine($"E: {books.FindIndex(b => b.Year == 2019)} {books.FindIndex(b => b.Pages > 500)}");
Console.WriteLine($"F: {books.FindLastIndex(b => b.Year == 2019)}");
Console.WriteLine($"G: {books.Where(b => b.Year > 2030).Any()}");
Console.WriteLine($"H: {books.Where(b => b.Year > 2030).All(b => b.Pages > 1000)}");
Console.WriteLine($"I: {books.First(b => b.Year == 2019).Pages + books.Last().Pages}");
Console.WriteLine($"J: {old.Title}");

class Book
{
    public string Title { get; set; }
    public int Pages { get; set; }
    public int Year { get; set; }
}
```

## Kapott program: járatinformáció

A `ch13-train-info.cs` fájl a jegyzet `given-programs` mappájában van. Készíts új projektet a `Train` osztállyal, a program szövegét másold a `Program.cs` fájlba, és próbáld ki a `G676`, az `IC714` és az `S890` járatszámmal. A program eleje a szokásos beolvasás, itt csak az utána következő részt látod. A három ciklus a 6.3 feladat megálló ciklusa: a feltételükben a keresett tulajdonság tagadása áll.

```csharp
Console.Write("Járatszám: ");
string number = Console.ReadLine();

Train train = trains.First(t => t.Number == number);
Console.WriteLine(train);

int later = 0;
while (later < trains.Count
    && !(trains[later].Destination == train.Destination && trains[later].Departure > train.Departure))
{
    later++;
}
bool hasLater = later < trains.Count;
Console.WriteLine(hasLater ? "Később még indul járat ugyanoda." : "Ma ez az utolsó járat oda.");
```

**A második és a harmadik ciklus:**

```csharp
int next = 0;
while (next < trains.Count
    && !(trains[next].Platform == train.Platform && trains[next].Departure > train.Departure))
{
    next++;
}
if (next == trains.Count)
{
    Console.WriteLine("Erről a vágányról ma már nem indul több vonat.");
}
else
{
    Console.WriteLine($"A vágányról a következő vonat: {trains[next].Number}, {trains[next].Departure:HH:mm}");
}

int late = 0;
while (late < trains.Count
    && !(trains[late].Destination == train.Destination && trains[late].Delay > 0))
{
    late++;
}
bool allOnTime = late == trains.Count;
Console.WriteLine(allOnTime ? "Ide ma minden járat pontosan indult." : "Ide ma volt késő járat.");
```

**Előbb értsd meg:**

1. Melyik tételt valósítja meg a három ciklus? Melyik LINQ-metódus felel meg nekik?
2. Mi történik, ha olyan járatszámot írsz be, amilyen nincs (`X1`)? És ha kisbetűvel írod be (`g782`)? Melyik sorban áll le a program?
3. A harmadik ciklus késő járatot keres, a kiírás mégis arról szól, hogy minden járat pontos volt-e. Hogyan függ össze a kettő?

**Módosítsd:**

1. A program ne álljon le ismeretlen járatszámra: írja ki, hogy `Nincs ilyen járat.`; a többi rész csak akkor fusson le, ha van találat (`else` ág). A kis- és nagybetű ne számítson.
2. Írd át a három ciklust LINQ-ra: az első `Any`, a második `FirstOrDefault` (az index helyett maga a vonat), a harmadik `Where` és `All`.
3. Ha később még indul járat ugyanoda, írd ki, hány perc múlva indul a következő, és mi a száma. Két `TimeOnly` különbsége `TimeSpan` (a későbbiből vond ki a korábbit); a percek száma a `TotalMinutes` (9.8).
4. Írd ki azt is, melyik vonat indult **előtte** utoljára ugyanarról a vágányról (`LastOrDefault`), vagy azt, hogy ez volt az első.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Az eredeti program, `G676` | `Ma ez az utolsó járat oda.`; a vágányról a következő: G609, 16:41; `Ide ma minden járat pontosan indult.` |
| Az eredeti program, `IC714` | `Később még indul járat ugyanoda.`; a vágányról a következő: S705, 12:32; `Ide ma volt késő járat.` |
| Az eredeti program, `S890` | utolsó járat oda; `Erről a vágányról ma már nem indul több vonat.` |
| Az eredeti program, `X1` vagy `g782` | `InvalidOperationException: Sequence contains no matching element` |
| A módosított program, `X1` | `Nincs ilyen járat.` |
| A módosított program, `g782` | a G782 adatai: ugyanaz, mint nagybetűvel |
| A módosított program, `IC714` | a fenti három sor, majd: a következő járat ugyanoda 66 perc múlva indul (G896); a vágányról ez volt az első vonat |
| A módosított program, `S890` | a vágányról előtte: G171, 20:11 |

## Gyakorló feladatok

Az 1–5. feladat a `trains.csv`, a 6–9. a korábbi fejezetek fájljaival dolgozik (az osztályokat és a beolvasást onnan veheted át). Mindegyiknél döntsd el előbb: biztosan van megfelelő elem, vagy lehet, hogy nincs?

1. **Igaz vagy hamis.** Igaz-e, hogy minden gyorsvonat legalább 4 kocsis? Van-e személyvonat, amely 20 percnél többet késett? Van-e olyan vágány (1–12), amelyről egyetlen vonat sem indult? (Az utolsóhoz ciklus és `Any` kell.)
2. **Vágány szerint.** Kérj be egy vágányszámot; írd ki az onnan induló első és utolsó járatot, vagy azt, hogy onnan ma nem indult vonat. Hibás (nem szám) bemenetre kérdezzen újra.
3. **Átszállás.** Az utas megad egy időpontot és két célállomást. Melyik az első járat az időpont után az egyik, illetve a másik célállomásra? Amelyikre nincs, arra a program ezt írja ki.
4. **Olcsóbb járat.** Kérj be egy járatszámot. Van-e ugyanarra a célállomásra olcsóbb járat? Ha van, melyik az első ilyen?
5. **Hosszú szünet.** Melyik két egymást követő járat indulása között telt el a legtöbb idő? Holtversenynél az első ilyen párt írd ki. (Ciklus a szomszédos elemeken; a 13.5 feladat mintájára.)
6. **Kórus.** A `choir.txt` alapján: kérj be egy nevet; a program írja ki, hányadik a névsorban, ki áll előtte és utána, vagy azt, hogy nem kórustag.
7. **Társasjáték-ajánló.** A `boardgames.csv` alapján: a felhasználó megadja a játékosok számát és a legnagyobb játékidőt. Van-e megfelelő játék? Ha van, melyik az első a fájlban?
8. **Kölcsönző.** A `rentals.csv` alapján: kérj be egy eszköznevet; írd ki az első és az utolsó kölcsönzését, vagy azt, hogy ilyet nem kölcsönöztek. Volt-e olyan kölcsönzés, amely hétvégén kezdődött és hétvégén is ért véget?
9. **Színház.** A `theatre.csv` alapján: melyik volt az első telt házas előadás; igaz-e, hogy minden musical legalább 200 nézőt vonzott; volt-e olyan nap, amikor egyetlen előadáson sem volt 50 nézőnél több? (Az utolsóhoz ciklus kell a hónap napjain. Vigyázz: amelyik napon nem volt előadás, arra az `All` igazat ad.)
10. **Keresd meg!** Keresd meg a Microsoft Learn oldalán a `FirstOrDefault` leírásában azt a változatot, amelynek te adod meg az alapértelmezett értéket. Mit ad a `numbers.FirstOrDefault(n => n > 100, -1)`, ha nincs 100-nál nagyobb szám? Nézd meg a `List<T>` saját metódusait is: melyik felel meg az `Any`, az `All` és a `FirstOrDefault` metódusnak? Próbáld ki őket a `trains` listán.

> **Vizsgaszemmel.** A „nincs ilyen” ág a vizsgafeladatok visszatérő csapdája. A hiba itt ritkán a LINQ-n múlik, inkább azon, hogy a program az első váratlan bemenetre leáll; egy leálló programnál pedig a hiba utáni részfeladatok kiírása sem jelenik meg.
>
> - **„Ha nincs ilyen, írja ki, hogy…”**, vagy a keresett értéket a felhasználó adja meg: `FirstOrDefault` és `is null` kell.
> - **Mindkét ágat próbáld ki:** egy létező és egy nem létező értékkel is.
> - **„Feltételezheti, hogy van ilyen”:** elég a `First`.
> - **Eldöntendő kérdésnél** a kiírás szövegét a minta szerint add meg, ne `True` és `False` jelenjen meg.

<!-- pdf-page-break -->

# 14 – LINQ: sorozatból sorozat (kiválogatás, leképezés, rendezés)

| | |
|---|---|
| **Témakör** | kiválogatás (`Where`) mint eredmény; `var`, `ToList`; összetett feltétel a lambdában; leképezés (`Select`), különböző értékek (`Distinct`), `string.Join`; rendezés (`OrderBy`, `OrderByDescending`, `ThenBy`); az első n elem és a lapozás (`Take`, `Skip`); a lánc sorrendje; késleltetett végrehajtás |
| **Előfeltétel** | 13. fejezet: `First`, `FirstOrDefault`, `Any`; 12. fejezet: lambda, `Where` az összesítés előtt; 09. fejezet: fájlba írás; 06. fejezet: kiválogatás ciklussal |
| **Törzsfeladatok** | 14.1, 14.2, 14.3, 14.4, 14.5, 14.7 |
| **Becsült idő** | kb. 12 tanóra |
| **Forrás** | a 14.7 feladat Molnár Judit Zita feladata alapján készült |

Az eddigi két fejezetben a lekérdezés eredménye mindig **egy** érték volt: egy szám, egy igen vagy nem, egy elem. Most a kérdésekre **több elem** a válasz: „melyek azok a koncertek, amelyek…?”, „milyen műfajok vannak?”, „mi a sorrend?”. Az eredmény itt egy újabb sorozat, amelyet be lehet járni, tovább lehet szűrni, rendezni, és a végén ki lehet írni a képernyőre vagy fájlba.

Ebben a fejezetben a lekérdezések hosszabbak lesznek: több metódus követi egymást, mindegyik az előző eredményével dolgozik. A sorrendjük számít; a fejezet egyik fő célja, hogy ezt megértsd.

**Olvasnivaló a fejezethez** (csharptutorial.hu, *Helló C#! Helló Világ!*): [LINQ alap műveletek](https://csharptutorial.hu/docs/hellovilag-hellocsharp/8-nyelvi-szolgaltatasok/linq-alap-muveletek/), [LINQ halmazműveletek, összefűzés, szeletelés](https://csharptutorial.hu/docs/hellovilag-hellocsharp/8-nyelvi-szolgaltatasok/linq-halmaz-muveletek-osszefuzes-szeleteles/), [Lista](https://csharptutorial.hu/docs/hellovilag-hellocsharp/6-adatstrukturak/lista/).

**A fejezet adatfájlja.** A 14.1–14.6 feladat (és a 15–16. fejezet nagy része) a `concerts.csv` fájllal dolgozik: a háromnapos *Tóparti Hangok* fesztivál 45 koncertje, három színpadon. Az előadók kitaláltak.

```text
Nap,Kezdes,Szinpad,Eloado,Mufaj,Orszag,Hossz_perc,Nezok
2026-07-18,17:30,Akusztik sátor,Szélkakas,népzene,HU,90,354
2026-07-18,20:00,Akusztik sátor,Los Girasoles,pop,ES,60,708
```

A fesztivál péntektől vasárnapig tart (2026. július 17–19.). A színpadok: `Nagyszínpad`, `Tóparti színpad`, `Akusztik sátor`. Az ország kétbetűs kód (`HU`, `DE`, …), a hossz a koncert hossza percben, az utolsó mező a nézők száma. **A fájl nincs időrendben:** a sorok abban a sorrendben állnak, ahogy a szervezők felvitték őket. Egy előadó több napon is felléphet.

A `Concert` osztály tulajdonságai: `Day` (`DateTime`), `Start` (`TimeOnly`), `Stage`, `Performer`, `Genre`, `Country` (szöveg), `Minutes`, `Audience` (egész). A beolvasást a 9.3 feladat mintájára írd meg.

---

## 14.1 Jazzkoncertek

**Cél:** a műsorfüzet szerkesztője listákat kér: a jazzkoncerteket, a 10 000 főnél nagyobb közönséget vonzó koncerteket, és (mert valaki megkérdezte) a metálkoncerteket.

**Minta kimenet:**

```text
Jazzkoncertek:
  07. 17. 16:15 Holdvilág Kvartett (Akusztik sátor)
  07. 18. 15:00 Holdvilág Kvartett (Akusztik sátor)
  07. 18. 18:45 Mare Blu (Akusztik sátor)
  07. 17. 20:00 Tengerszem (Akusztik sátor)
  07. 19. 22:00 Tengerszem (Tóparti színpad)
Jazzkoncertek száma: 5
10 000 főnél nagyobb közönség: 5 koncert
  Kék Bolygó: 10 751 fő
  Static Garden: 10 170 fő
  Villanyfény: 11 996 fő
  Ötödik Évszak: 10 751 fő
  Éjjeli Őrjárat: 11 270 fő
Metálkoncertek száma: 0
```

> **Új elem: a kiválogatás eredménye sorozat (`Where`, `var`, `ToList`)**
>
> A kiválogatás tétele ciklussal (6.5): üres lista, és ami megfelel a feltételnek, bekerül.
>
> ```csharp
> List<Concert> jazz = [];
> foreach (Concert concert in concerts)
> {
>     if (concert.Genre == "jazz")
>     {
>         jazz.Add(concert);
>     }
> }
> ```
>
> A `Where` metódust a 12.4 feladatban már használtad, de ott rögtön összesítés követte. Most maga a kiválogatott sorozat az eredmény:
>
> ```csharp
> var jazz = concerts.Where(c => c.Genre == "jazz");
> foreach (Concert concert in jazz)
> {
>     Console.WriteLine(concert.Performer);
> }
> ```
>
> - A `Where` eredménye **nem lista**, hanem bejárható sorozat: `foreach` ciklussal végigmehetsz rajta, és minden LINQ-metódust hívhatsz rá (`jazz.Count()`, `jazz.Max(…)`), de indexelni (`jazz[0]`) nem lehet, és `Count` **tulajdonsága** sincs.
> - A **`var`** azt jelenti: a változó típusát a fordító állapítja meg a jobb oldalból. A sorozat pontos típusa (`IEnumerable<Concert>`) hosszú és keveset mond, ezért lekérdezésnél `var` áll. Egyszerű típusoknál (`int`, `string`, `List<Concert>`) a jegyzet továbbra is kiírja a típust.
> - Ha valódi lista kell (indexelnéd, vagy többször is felhasználod), a lánc végére `ToList()` kerül:
>
> ```csharp
> List<Concert> big = concerts.Where(c => c.Audience > 10000).ToList();
> ```
>
> - A sorozat elemei az **eredeti sorrendben** maradnak. A szűrés nem rendez.
> - Ha egyetlen elem sem felel meg, az eredmény üres sorozat: a `foreach` egyszer sem fut le, hiba nincs.
>
> Bővebben: [Enumerable.Where](https://learn.microsoft.com/dotnet/api/system.linq.enumerable.where), [Enumerable.ToList](https://learn.microsoft.com/dotnet/api/system.linq.enumerable.tolist), [var](https://learn.microsoft.com/dotnet/csharp/language-reference/statements/declarations#implicitly-typed-local-variables)

**Működés:**

1. Készítsd el a `Concert` osztályt és a beolvasást. Írd ki ellenőrzésül a koncertek számát (45), utána ezt a sort törölheted.
2. Válogasd ki a jazzkoncerteket, és írd ki őket a minta szerint: nap (`{concert.Day:MM. dd.}`), kezdés, előadó, zárójelben a színpad. Alá a darabszámukat.
3. Válogasd ki listába (`ToList`) a 10 000 főnél nagyobb közönségű koncerteket; írd ki a darabszámot, majd az előadót és a nézőszámot.
4. Válogasd ki a metálkoncerteket (`metál`), és írd ki a számukat.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Jazzkoncertek | 5 koncert, a fájl sorrendjében (nem időrendben: a 07. 17-i 20:00-s a 07. 18-iak után áll) |
| 10 000 fő felett | 5 koncert |
| Metálkoncertek | 0; a program nem áll le, a ciklus egyszerűen nem ír ki semmit |
| `Console.WriteLine(jazz);` | nem a koncerteket, hanem a sorozat típusának nevét írja ki: `System.Linq.Enumerable+ListWhereIterator…` Bejárni kell, nem kiírni |
| `Console.WriteLine(jazz[0].Performer);` | fordítási hiba: a sorozat nem indexelhető. `ToList()` után vagy a `jazz.First()` hívással megy |
| `Console.WriteLine(big[0].Performer);` | Kék Bolygó: a `big` valódi lista |

**Továbbfejlesztési lehetőségek:**

- Írd ki a vasárnapi koncerteket (`c.Day == new DateTime(2026, 7, 19)`), és számold meg őket.
- Írd ki a legalább 90 perces koncerteket az előadó nevével és a hosszal.
- Kérj be egy műfajt, és listázd ki a koncertjeit; ha nincs ilyen műfaj, a program ezt írja ki (`Any`).

---

## 14.2 Összetett feltételek

**Cél:** a szervezők kérdései ritkán ilyen egyszerűek. A program hat összetett feltételre válogat: külföldi előadó a Nagyszínpadon; rock- vagy popkoncert szombaton; 60 és 75 perc közötti koncertek; szombaton 20:00 és 22:00 között kezdődő koncertek; „DJ”, „Banda” vagy „Kvartett” nevű előadók; nem magyar és nem pop.

**Minta kimenet:**

```text
1. Külföldi előadó a Nagyszínpadon: 4 koncert
   07. 19. Kaltwasser (DE)
   07. 19. Static Garden (DE)
   07. 17. Static Garden (DE)
   07. 18. Kaltwasser (DE)
2. Rock- vagy popkoncert szombaton: 8
3. 60 és 75 perc közötti koncertek: 22
4. Szombaton 20:00 és 22:00 között kezdődik: 5
   20:00 Los Girasoles (Akusztik sátor)
   22:00 Hajnali Járat (Tóparti színpad)
   20:30 Rozsda (Tóparti színpad)
   20:00 Neon Liget (Nagyszínpad)
   21:45 Ötödik Évszak (Nagyszínpad)
5. DJ, Banda vagy Kvartett: 6 koncert
6. Nem magyar és nem pop: 6
```

> **Új elem: összetett feltétel a lambdában**
>
> A lambda feltétele ugyanolyan logikai kifejezés, mint amit az `if` zárójelébe írsz: `&&` (és), `||` (vagy), `!` (nem).
>
> ```csharp
> var foreignMain = concerts.Where(c => c.Country != "HU" && c.Stage == "Nagyszínpad");
> ```
>
> Három dologra figyelj.
>
> Az első a **műveletek sorrendje**: az `&&` erősebb, mint a `||`. Ahogy a szorzás megelőzi az összeadást, az „és” megelőzi a „vagy”-ot. A „rock vagy pop, és szombaton” feltételhez zárójel kell:
>
> ```csharp
> c => (c.Genre == "rock" || c.Genre == "pop") && c.Day == saturday      // jó
> c => c.Genre == "rock" || c.Genre == "pop" && c.Day == saturday        // mást jelent!
> ```
>
> A második azt jelenti: „minden rockkoncert, továbbá a szombati popkoncertek”. Hibaüzenetet nem kapsz, csak más számot. Ha `&&` és `||` is van egy feltételben, mindig zárójelezz.
>
> A második az **intervallum**: ez mindig két feltétel. A „60 és 75 között” C#-ban nem írható le egyben: `c.Minutes >= 60 && c.Minutes <= 75`. Döntsd el, hogy a határok beleszámítanak-e (`>=` vagy `>`); ha a feladat szövege nem mondja meg, a „között” többnyire a határokkal együtt értendő, de olvasd el a mintát.
>
> A harmadik a **tagadás**. A „nem magyar és nem pop” kétféleképpen is leírható, a kettő ugyanazt jelenti:
>
> ```csharp
> c => c.Country != "HU" && c.Genre != "pop"
> c => !(c.Country == "HU" || c.Genre == "pop")
> ```
>
> Szövegre a `StartsWith`, az `EndsWith` és a `Contains` is feltétel lehet (04. fejezet).
>
> Bővebben: [logikai operátorok](https://learn.microsoft.com/dotnet/csharp/language-reference/operators/boolean-logical-operators)

**Működés:**

1. Új projekt, a szokásos kezdéssel. A szombati napot tedd változóba: `DateTime saturday = new(2026, 7, 18);`.
2. Oldd meg a hat kérdést. Az 1. és a 4. kérdésnél a koncerteket is listázd, a többinél elég a darabszám.
3. A 4. kérdés határai beleszámítanak: a pontosan 20:00-kor és a pontosan 22:00-kor kezdődő koncert is kell.
4. Az 5. kérdés: az előadó neve `DJ ` szöveggel kezdődik, vagy `Banda` szóra végződik, vagy tartalmazza a `Kvartett` szót.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| 1. kérdés | 4 koncert: a Kaltwasser és a Static Garden kétszer-kétszer |
| 2. kérdés zárójellel és zárójel nélkül | 8, illetve 12 |
| 3. kérdés | 22; a határok nélkül (`>` és `<`) 0, mert a koncertek 45, 50, 60, 75, 90 vagy 105 percesek |
| 4. kérdés | 5; a határok nélkül 2 |
| 5. kérdés | 6 koncert |
| 6. kérdés a két írásmóddal | mindkettő 6 |
| 6. kérdés, az első írásmódban az `&&` helyett „vagy” jellel | 38: ez a „nem magyar **vagy** nem pop”, vagyis minden, ami nem magyar pop |

**Továbbfejlesztési lehetőségek:**

- Mely koncertek kezdődnek 16:00 előtt vagy 23:00 után?
- Mely magyar előadók léptek fel 5000-nél több néző előtt a Nagyszínpadon kívül?
- Kérj be egy legkisebb és egy legnagyobb nézőszámot, és listázd a két érték közé eső koncerteket. Ha a felhasználó fordítva adja meg a két számot, a program cserélje fel őket.

---

## 14.3 Előadók és műfajok

**Cél:** a fesztivál honlapjára összesítő kell: hány fellépés és hány különböző előadó volt, milyen műfajok és országok szerepeltek, kik a külföldi előadók, mennyi az Akusztik sátor teljes műsorideje órában, és milyen hosszú koncertek fordultak elő.

**Minta kimenet:**

```text
1. Fellépések száma: 45, különböző előadók: 26
2. Műfajok: elektronikus, hiphop, jazz, népzene, pop, rock
3. Országok: HU, ES, DE, IT, UK
4. Külföldi előadók:
   Kaltwasser (DE)
   Los Girasoles (ES)
   Mare Blu (IT)
   Northern Lanterns (UK)
   Piccola Luna (IT)
   Static Garden (DE)
   Velvet Harbour (UK)
5. Az Akusztik sátor műsorideje: 15,50 óra
6. Előforduló koncerthosszak (perc): 45 50 60 75 90 105
```

> **Új elem: leképezés (`Select`)**
>
> A `Where` kevesebb elemet ad, de az elemek ugyanazok maradnak (koncertek). A `Select` fordítva: **ugyanannyi** elemet ad, de mindegyikből mást készít. A lambda azt mondja meg, mi legyen egy elemből:
>
> ```csharp
> var performers = concerts.Select(c => c.Performer);              // 45 szöveg: csak a nevek
> var hours = concerts.Select(c => c.Minutes / 60.0);              // 45 szám: a hossz órában
> var labels = concerts.Select(c => $"{c.Performer} ({c.Country})"); // 45 szöveg, összerakva
> ```
>
> Ez a **másolás** tétele (6.5): az eredmény annyi elemű, mint a bemenet, csak minden elem átalakítva.
>
> A `Select` után már nem koncertekkel dolgozol. A `concerts.Select(c => c.Performer)` eredménye szövegek sorozata; ezután `c.Audience` már nincs. Ezért a szűrés (`Where`) a lánc **elejére**, a leképezés a **végére** kerül.
>
> Bővebben: [Enumerable.Select](https://learn.microsoft.com/dotnet/api/system.linq.enumerable.select), [leképezés](https://learn.microsoft.com/dotnet/csharp/linq/standard-query-operators/projection-operations)

> **Új elem: különböző értékek (`Distinct`)**
>
> A `Distinct` minden értékből csak az első előfordulást tartja meg:
>
> ```csharp
> var genres = concerts.Select(c => c.Genre).Distinct();    // 6 szöveg a 45 helyett
> ```
>
> Előtte mindig `Select` áll. A `concerts.Distinct()` nem tenne semmit: két koncert objektum akkor sem „ugyanaz”, ha a műfajuk megegyezik (az objektumok egyenlőségéről a 11.2, a kulcs szerinti `DistinctBy` metódusról a 15.3 feladat szól).
>
> A `string.Join` (3.3 feladat) nemcsak listát és tömböt, hanem bármilyen sorozatot egy szöveggé fűz. A lekérdezés eredményét így ciklus nélkül, egy sorban írhatod ki, és nem marad fölösleges vessző a végén:
>
> ```csharp
> Console.WriteLine(string.Join(", ", genres));     // népzene, pop, elektronikus, …
> ```
>
> Az egyszerű értékek (szövegek, számok) sorozatát az `Order()` rendezi növekvő sorrendbe; a rendezésről a következő feladat szól.
>
> Bővebben: [Enumerable.Distinct](https://learn.microsoft.com/dotnet/api/system.linq.enumerable.distinct), [String.Join](https://learn.microsoft.com/dotnet/api/system.string.join)

**Működés:**

1. Új projekt, a szokásos kezdéssel.
2. Írd ki a fellépések számát és a különböző előadók számát.
3. Írd ki a műfajokat ábécérendben, vesszővel elválasztva, egy sorban (`Select`, `Distinct`, `Order`, `string.Join`).
4. Írd ki az országkódokat abban a sorrendben, ahogy a fájlban először előfordulnak.
5. Írd ki a külföldi előadókat névsorban, zárójelben az országkóddal. Minden előadó egyszer szerepeljen.
6. Számold ki az Akusztik sátor összes műsoridejét órában, két tizedesjegyre.
7. Írd ki, milyen hosszúságú koncertek fordultak elő, növekvő sorrendben, szóközzel elválasztva.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Fellépések és előadók | 45 és 26 |
| Műfajok | 6 műfaj, ábécérendben |
| Országok `Order()` nélkül | `HU, ES, DE, IT, UK`: az első előfordulás sorrendje |
| Külföldi előadók | 7 név; `Distinct` nélkül 12 sor lenne, mert többen kétszer vagy háromszor léptek fel |
| A 6. lépésben `c.Minutes / 60` (egész osztás) | 11 a helyes 15,50 helyett: koncertenként elveszett a tört rész |
| `concerts.Distinct().Count()` | 45: az objektumok mind különbözők |
| `concerts.Select(c => c.Genre).Where(c => c.Audience > 1000)` | fordítási hiba: a `Select` után a `c` már szöveg, nincs `Audience` tulajdonsága |

**Továbbfejlesztési lehetőségek:**

- Milyen műfajok szólaltak meg a Nagyszínpadon? És melyek **nem**?
- Hány különböző kezdési időpont van a műsorban?
- Írd ki a jazzelőadók nevét csupa nagybetűvel, egy sorban, ` | ` jellel elválasztva.

> **Háttér: honnan ismerős a `Select` és a `Where`?**
>
> Aki tanult adatbázis-kezelést, annak a LINQ metódusnevei ismerősek: `Select`, `Where`, `Distinct`, `OrderBy`. Nem véletlenül: a LINQ tervezői az SQL szavait vették át.
>
> Az SQL története 1970-ben kezdődik. Edgar F. Codd, az IBM kutatója ekkor írta le a **relációs modellt**: az adatok táblákban állnak, és a lekérdezés azt mondja meg, **mit** kérünk, nem azt, hogyan kell megkeresni. Erre a modellre épült az IBM-nél 1974-ben Donald Chamberlin és Raymond Boyce nyelve, a SEQUEL (Structured English Query Language), amelynek a neve később SQL-re rövidült. Szabvány 1986 óta van belőle; ma szinte minden adatbázis-kezelő érti.
>
> A LINQ ugyanezt az ötletet hozta át a listákra. Ezért áll a LINQ-fejezetek végén a „Tétel, LINQ, SQL” táblázat: a három oszlop ugyanazt a kérdést háromféleképpen írja le. Az adatbázisokról a 26. fejezet szól.

---

## 14.4 Műsorfüzet

**Cél:** a fájl nincs időrendben, a műsorfüzet viszont csak rendezve használható. A program négy rendezett listát készít: a pénteki program időrendben; az Akusztik sátor koncertjei a közönség nagysága szerint csökkenő sorrendben; az előadók névsora; a teljes program műfaj szerint, azon belül a leghosszabb koncerttel az élen.

**Minta kimenet (részlet):**

```text
1. A pénteki program időrendben:
   15:00 Akusztik sátor  Szélkakas
   16:00 Tóparti színpad Ötödik Évszak
   16:15 Akusztik sátor  Holdvilág Kvartett
   17:00 Nagyszínpad     Static Garden
   17:30 Akusztik sátor  Búzavirág Banda
   17:30 Tóparti színpad Los Girasoles
   ...
2. Az Akusztik sátor koncertjei a közönség nagysága szerint:
     800 fő  Cserebogár (07. 17.)
     786 fő  Mákvirág (07. 19.)
     708 fő  Los Girasoles (07. 18.)
   ...
3. Előadók ábécérendben:
   Árnyékbokszoló, Búzavirág Banda, Cserebogár, DJ Tücsök, Éjjeli Őrjárat, Hajnali Járat, …
4. Műfaj szerint, azon belül a leghosszabb koncert elöl (első 8 sor):
   elektronikus  105 perc  Villanyfény
   elektronikus   90 perc  Static Garden
   elektronikus   90 perc  Villanyfény
   elektronikus   75 perc  DJ Tücsök
   ...
```

> **Új elem: rendezés (`OrderBy`, `OrderByDescending`, `ThenBy`)**
>
> <!-- pdf-breakable -->
>
> A lambda azt mondja meg, **mi szerint** rendezel:
>
> ```csharp
> var byStart = concerts.OrderBy(c => c.Start);                  // növekvő: a legkorábbi elöl
> var byAudience = concerts.OrderByDescending(c => c.Audience);  // csökkenő: a legnagyobb elöl
> ```
>
> A rendezés **új sorozatot** ad; a `concerts` lista sorrendje nem változik meg.
>
> Gyakran **több szempont** kell: ha az első szempont szerint két elem egyforma (két koncert is 17:30-kor kezdődik), a második szempont dönt. Ezt a `ThenBy` (vagy `ThenByDescending`) adja meg:
>
> ```csharp
> var program = concerts
>     .OrderBy(c => c.Day)
>     .ThenBy(c => c.Start)
>     .ThenBy(c => c.Stage);
> ```
>
> Két `OrderBy` hívást **soha ne írj egymás után**. A második `OrderBy` nem „azon belül” rendez, hanem az egészet újrarendezi, és az első szempont elvész. A második szemponttól kezdve mindig `ThenBy` kell.
>
> Rendezni számot, szöveget, dátumot és időpontot lehet. A szövegeket a .NET a gép nyelve szerinti ábécérendbe teszi: magyar gépen az `Árnyékbokszoló` az `A` betűsök között áll, az `Öreg Híd` az `O` betűsök után, nem a lista legvégén.
>
> Egyszerű értékek sorozatánál nincs mit megadni: `names.Order()` és `names.OrderDescending()`.
>
> A rendezés a lánc közepére kerül: a szűrés **után** (kevesebb elemet kell rendezni), a `Select` **előtt** (amíg megvan az a tulajdonság, ami szerint rendezel).
>
> Bővebben: [Enumerable.OrderBy](https://learn.microsoft.com/dotnet/api/system.linq.enumerable.orderby), [Enumerable.ThenBy](https://learn.microsoft.com/dotnet/api/system.linq.enumerable.thenby), [rendezés](https://learn.microsoft.com/dotnet/csharp/linq/standard-query-operators/sorting-data)

**Működés:**

1. Új projekt, a szokásos kezdéssel.
2. A pénteki (07. 17.) koncertek kezdés szerint; azonos kezdésnél a színpad neve szerint. A színpad neve 16 karakter széles oszlopban álljon: `{c.Stage,-16}`.
3. Az Akusztik sátor koncertjei nézőszám szerint csökkenő sorrendben.
4. Az előadók névsora: minden előadó egyszer, ábécérendben, egy sorban.
5. A teljes program műfaj szerint növekvő, azon belül hossz szerint csökkenő, azon belül az előadó neve szerint növekvő sorrendben. Elég az első 8 sort kiírnod (számlálóval; a következő feladatban erre jobb eszközt kapsz).

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A pénteki program | 15 koncert, 15:00-tól 23:30-ig; a két 17:30-as közül az Akusztik sátor áll elöl |
| A rendezés után kiírod a `concerts[0].Performer` értékét | Szélkakas (07. 18.): az eredeti lista nem változott |
| Az Akusztik sátor listája | az első a Cserebogár (800 fő), az utolsó a Mákvirág (205 fő) |
| Az előadók névsora | 26 név; az első az Árnyékbokszoló, az Éjjeli Őrjárat a DJ Tücsök után, az Öreg Híd és az Ötödik Évszak a Northern Lanterns után áll |
| A 4. lista első sora | elektronikus, 105 perc, Villanyfény |
| A 4. listában `ThenByDescending` helyett második `OrderByDescending` | a műfajok összekeverednek: az első sorok a 105 perces koncertek, műfajtól függetlenül |

**Továbbfejlesztési lehetőségek:**

- Készítsd el a teljes, háromnapos programot nap, azon belül kezdés szerint rendezve; minden nap előtt álljon egy fejlécsor a nap nevével (`{day:dddd}`).
- Rendezd az előadókat a nevük hossza szerint, azonos hossznál ábécérendben.
- Írd ki a külföldi előadók koncertjeit ország, azon belül nézőszám szerint csökkenő sorrendben.

> **Háttér: kinek az ábécéje?**
>
> A gép a betűket számként tárolja (4.1 feladat, Unicode). Ha a rendezés egyszerűen ezeket a számokat hasonlítaná össze, furcsa névsort kapnál: minden nagybetű megelőzné a kisbetűket, az ékezetes betűk pedig a lista végére kerülnének (`Zebra`, `alma`, `zebra`, `Ádám`).
>
> A .NET ezért a szövegeket alapértelmezés szerint a gép nyelvének szabályai szerint rendezi. Magyar beállításnál az `Ádám` az a betűs szavak közé kerül, az `Ödön` az o betűsök után áll, és a kettős betűk külön betűnek számítanak: a `cukor` megelőzi a `csoda` szót, mert a magyar ábécében a c után jön a cs. Más nyelv, más sorrend: az angol szabályok szerint a `csoda` áll elöl, a svéd ábécében pedig az ö az utolsó betű, a z után következik.
>
> „Az” ábécérend tehát nem létezik, csak egy adott nyelvé. Egy dologra viszont minden nyelven figyelni kell: a szövegként tárolt számok is betűrendbe kerülnek, ezért a `"10"` megelőzi a `"9"` szöveget. A számokat rendezés előtt számmá kell alakítani.

---

## 14.5 Toplista

**Cél:** a sajtóközleményhez toplisták kellenek: a három legnagyobb közönséget vonzó koncert (holtversennyel is), az öt legkisebb közönségű koncert, és a teljes program „lapozva”, oldalanként 10 sorral.

**Minta kimenet:**

```text
1. A három legnagyobb közönség:
   11 996 fő  Villanyfény (07. 17.)
   11 270 fő  Éjjeli Őrjárat (07. 18.)
   10 751 fő  Kék Bolygó (07. 17.)
2. Dobogósok holtversennyel együtt (legalább 10 751 fő):
   11 996 fő  Villanyfény (07. 17.)
   11 270 fő  Éjjeli Őrjárat (07. 18.)
   10 751 fő  Kék Bolygó (07. 17.)
   10 751 fő  Ötödik Évszak (07. 18.)
3. Az öt legkisebb közönség:
      205 fő  Mákvirág (Akusztik sátor)
      211 fő  Szélkakas (Akusztik sátor)
      255 fő  Holdvilág Kvartett (Akusztik sátor)
      256 fő  Holdvilág Kvartett (Akusztik sátor)
      260 fő  Los Girasoles (Akusztik sátor)
4. A teljes program 2. oldala (oldalanként 10 sor):
   07. 17. 20:00 Mákvirág
   07. 17. 20:30 Árnyékbokszoló
   ...
```

> **Új elem: az első n elem (`Take`) és a kihagyás (`Skip`)**
>
> <!-- pdf-breakable -->
>
> ```csharp
> var top3 = concerts.OrderByDescending(c => c.Audience).Take(3);    // az első három
> var page2 = program.Skip(10).Take(10);                             // a 11–20. elem
> ```
>
> - A `Take(n)` az első n elemet adja; ha nincs annyi, akkor annyit, amennyi van, hiba nélkül.
> - A `Skip(n)` az első n elemet kihagyja, a többit adja.
> - A kettő együtt a **lapozás**: a k. oldal `Skip((k - 1) * pageSize).Take(pageSize)`.
>
> A `Take` rendezés nélkül csak annyit jelent: „a fájl első három sora”. A „három legnagyobb” két lépés: előbb csökkenő rendezés, utána `Take(3)`. **A sorrend számít:**
>
> ```csharp
> concerts.OrderByDescending(c => c.Audience).Take(3)    // a három legnagyobb közönség
> concerts.Take(3).OrderByDescending(c => c.Audience)    // a fájl első három sora, rendezve
> ```
>
> Mi van **holtversenynél**? A `Take(3)` pontosan három elemet ad, akkor is, ha a negyedik ugyanannyi, mint a harmadik. Ha a holtversenyben állók mind kellenek: állapítsd meg a harmadik értékét, és válogasd ki mindazt, ami legalább ennyi.
>
> A csökkenő rendezés utáni `First()` ugyanazt az elemet adja, mint a `MaxBy` (12.3 feladat). Ha csak a legnagyobb kell, a `MaxBy` a rövidebb és a gyorsabb; a rendezés akkor éri meg, ha a második, harmadik helyezett is kell.
>
> Bővebben: [Enumerable.Take](https://learn.microsoft.com/dotnet/api/system.linq.enumerable.take), [Enumerable.Skip](https://learn.microsoft.com/dotnet/api/system.linq.enumerable.skip)

**Működés:**

1. Új projekt, a szokásos kezdéssel.
2. Írd ki a három legnagyobb közönségű koncertet.
3. Állapítsd meg a harmadik helyezett nézőszámát, és írd ki az összes koncertet, amelynek legalább ennyi nézője volt, csökkenő sorrendben.
4. Írd ki az öt legkisebb közönségű koncertet a színpad nevével.
5. Rendezd a teljes programot nap, kezdés, majd színpad szerint, és írd ki a 2. oldalát (a 11–20. sort).
6. Számold ki, hány sor jut az utolsó, 5. oldalra.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A három legnagyobb | Villanyfény (11 996), Éjjeli Őrjárat (11 270), Kék Bolygó (10 751) |
| Holtversennyel | négy koncert: az Ötödik Évszak is 10 751 nézőt vonzott |
| Az öt legkisebb | mind az Akusztik sátorban volt, 205 és 260 fő között |
| `concerts.Take(3)` rendezés nélkül | a fájl első három sora: Szélkakas, Los Girasoles, Kaltwasser |
| A 2. oldal | a pénteki 20:00-s Mákvirág-koncerttől a szombati 17:30-as Szélkakasig |
| Az 5. oldal | 5 sor: a 45 koncertből az utolsó öt |
| `concerts.Take(100).Count()` és `concerts.Skip(100).Count()` | 45 és 0, hiba nélkül |

**Továbbfejlesztési lehetőségek:**

- Írd ki színpadonként a legnagyobb közönségű koncertet (három lekérdezés; a 16. fejezetben egy lesz).
- A felhasználó megadja, hányadik oldalt kéri; hibás oldalszámra a program szóljon.
- Írd ki a második legnagyobb közönségű koncertet a Tóparti színpadon (`Skip(1).First()`).

---

## 14.6 Napi műsor fájlba

**Cél:** a nyomdának naponként külön műsorfájl kell. A felhasználó megadja, melyik nap műsorát kéri (17, 18 vagy 19); a program időrendben, oszlopokba igazítva fájlba írja az aznapi koncerteket, a végén összesítő sorral.

**Minta kimenet:**

```text
Melyik nap műsorát kéred (17, 18 vagy 19)? «18»
A műsor elkészült: program-2026-07-18.txt
```

A `program-2026-07-18.txt` eleje és vége:

```text
Tóparti Hangok fesztivál, 2026. július 18., szombat
Kezdés  Színpad          Előadó                Műfaj         Perc
15:00   Akusztik sátor   Holdvilág Kvartett    jazz            45
16:00   Tóparti színpad  Northern Lanterns     rock            75
...
23:30   Nagyszínpad      Árnyékbokszoló        hiphop          75
Összesen 15 koncert, 1000 perc zene.
```

> **Új elem: a lekérdezés recept, nem eredmény (késleltetett végrehajtás)**
>
> Amikor leírod, hogy `var program = concerts.Where(…).OrderBy(…);`, még **semmi nem történik**: a `program` változó nem a koncerteket tartalmazza, hanem a lekérdezés leírását. A szűrés és a rendezés akkor fut le, amikor az eredményre szükség van: `foreach` ciklusnál, vagy ha `Count()`, `Sum()`, `First()`, `ToList()` hívás követi. Ezt hívják **késleltetett végrehajtásnak** (deferred execution).
>
> Ennek két következménye van.
>
> Az egyik: a lekérdezés **minden használatkor újra lefut**. Ha a `program` sorozatot bejárod, utána megszámolod, majd összegzed, a szűrés és a rendezés háromszor történik meg. 45 koncertnél ez nem számít; nagy adatnál vagy fájlműveletnél igen.
>
> A másik: a lekérdezés a lista **pillanatnyi állapotát** látja, nem azt, ami a leírásakor volt:
>
> ```csharp
> List<int> numbers = [3, 8, 5];
> var big = numbers.Where(n => n > 4);                    // recept
> List<int> bigList = numbers.Where(n => n > 4).ToList(); // eredmény, most
> numbers.Add(10);
> Console.WriteLine($"{big.Count()} {bigList.Count}");    // 3 2
> ```
>
> A `ToList()` „lefényképezi” az eredményt: a lekérdezés egyszer lefut, és az elemek listába kerülnek. Szabály a jegyzetben: ha egy lekérdezés eredményét **többször** használod, vagy közben az eredeti lista változhat, a végére `ToList()` kerül.
>
> Bővebben: [késleltetett végrehajtás](https://learn.microsoft.com/dotnet/standard/linq/deferred-execution-lazy-evaluation)

**Működés:**

1. Új projekt, a szokásos kezdéssel. A mappa útvonala külön konstans (9.6 feladat).
2. Kérd be a nap számát. Ha nem szám, vagy nem 17, 18 vagy 19, írd ki: `Ilyen napja nincs a fesztiválnak.`; a többi lépés az `else` ágba kerül.
3. Válogasd ki az aznapi koncerteket, rendezd kezdés, azon belül színpad szerint, és tedd listába.
4. A fájl neve tartalmazza a dátumot: `$"program-{day:yyyy-MM-dd}.txt"`.
5. Írd a fájlba a címsort (a dátum hosszú alakban: `{day:yyyy. MMMM d., dddd}`), a fejlécet, a koncerteket oszlopokba igazítva, végül az összesítő sort a koncertek számával és az összes perccel.
6. Az oszlopszélességek: kezdés 8, színpad 17, előadó 22, műfaj 14 karakter balra igazítva; a perc 4 karakter jobbra igazítva.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| `18` | a `program-2026-07-18.txt` létrejön a `data` mappában: címsor, fejléc, 15 koncert, összesítő (18 sor) |
| A fájl első és utolsó koncertje | 15:00 Holdvilág Kvartett, 23:30 Árnyékbokszoló |
| Az összesítő sor | 15 koncert, 1000 perc |
| `17` és `19` | két másik fájl, mindkettőben 15 koncert |
| `20` vagy `szombat` | `Ilyen napja nincs a fesztiválnak.`; fájl nem készül |
| A fájlt Jegyzettömbben megnyitod | az oszlopok egymás alatt állnak |

**Továbbfejlesztési lehetőségek:**

- A program egy futással készítse el mind a három nap fájlját (ciklus a három napon).
- A fájlban minden koncert sorában álljon a befejezés időpontja is (`c.Start.AddMinutes(c.Minutes)`).
- Készíts színpadonkénti műsorfájlt is; a fájlnévben a színpad neve szóközök nélkül, kisbetűvel szerepeljen.

> **Háttér: a lusta kiértékelés**
>
> A késleltetett végrehajtás tágabb neve **lusta kiértékelés** (lazy evaluation): a program semmit nem számol ki addig, amíg az eredményre nincs szükség. Az ötlet az 1970-es években született a programozási nyelvek kutatásában; az 1990-ben megjelent Haskell nyelv minden kifejezést így kezel. A C#-ba 2005-ben került be az a nyelvi elem (az iterátor), amelyre két évvel később a LINQ épült.
>
> A lustaság itt erény. Az étterem sem főzi meg reggel az étlap minden ételét, csak azt, amit megrendelnek. A `concerts.Where(…).First()` sem válogatja végig mind a 45 koncertet: megáll az első találatnál, a többit meg sem nézi. Nagy fájlnál vagy adatbázisnál ez sok időt takarít meg.
>
> Az ára az, amit a fenti doboz leír: a „recept” minden használatkor újra elkészül, mindig a lista pillanatnyi állapotából.

---

## 14.7 Használtautó-kereskedés

**Cél:** záró feladat. Egy használtautó-kereskedés négy telephelyének készlete a `used-cars.csv` fájlban van. Készíts programot, amely az értékesítők tíz kérésére válaszol.

A fájl eleje:

```text
Marka,Modell,Evjarat,Km,Uzemanyag,Ar_Ft,Telephely
Suzuki,Swift,2010,231254,dízel,1240000,Szeged
Opel,Astra,2009,280255,benzin,890000,Szeged
```

Az üzemanyag `benzin`, `dízel` vagy `hibrid`; a telephely `Debrecen`, `Győr`, `Pécs` vagy `Szeged`.

**Minta kimenet:**

```text
1. feladat: 34 autó
2. feladat: márkák: Dacia, Ford, Kia, Opel, Skoda, Suzuki, Toyota, Volkswagen
3. feladat: 2020 utáni hibridek:
    Suzuki Swift (2024, 29 280 km, hibrid) 8 330 000 Ft, Győr
    Toyota Yaris (2024, 23 842 km, hibrid) 7 030 000 Ft, Pécs
    Toyota Corolla (2025, 12 975 km, hibrid) 9 060 000 Ft, Győr
4. feladat: a győri autók ár szerint növekvő sorrendben:
     1 280 000 Ft  Suzuki Swift (2010)
     1 740 000 Ft  Volkswagen Golf (2013)
    ...
5. feladat: a három legkevesebbet futott autó:
     12 975 km  Toyota Corolla
     13 554 km  Suzuki Swift
     21 061 km  Dacia Duster
6. feladat: legfeljebb 3 millió Ft és legfeljebb 100 000 km: 3 autó
7. feladat: benzines vagy hibrid Toyoták évjárat szerint csökkenő sorrendben:
    Toyota Corolla (2025, 12 975 km, hibrid) 9 060 000 Ft, Győr
    Toyota Yaris (2024, 23 842 km, hibrid) 7 030 000 Ft, Pécs
    Toyota Corolla (2016, 154 693 km, benzin) 2 650 000 Ft, Debrecen
8. feladat: a legolcsóbb ár 890 000 Ft: Opel Astra (Szeged); Skoda Octavia (Debrecen)
9. feladat: legfeljebb mennyit költenél (Ft)? «2500000»
    Volkswagen Golf (2015, 99 033 km, benzin) 2 090 000 Ft, Szeged
    Suzuki Vitara (2015, 169 502 km, benzin) 2 290 000 Ft, Szeged
    Skoda Octavia (2015, 110 759 km, benzin) 2 340 000 Ft, Győr
    Volkswagen Golf (2014, 172 278 km, benzin) 2 070 000 Ft, Pécs
    Kia Ceed (2013, 220 722 km, benzin) 1 630 000 Ft, Pécs
10. feladat: 9 dízelautó mentve: diesel.csv
```

**Működés:**

1. Készíts `Car` osztályt: `Brand`, `Model`, `Year`, `Km`, `Fuel`, `Price`, `Site`. A `ToString()` a mintában látható alakot adja. Olvasd be a fájlt, és írd ki az autók számát.
2. Írd ki a márkákat ábécérendben, egy sorban; minden márka egyszer szerepeljen.
3. Listázd a 2020 **utáni** évjáratú hibrideket.
4. Listázd a győri telephely autóit ár szerint növekvő sorrendben (azonos árnál a kevesebbet futott álljon elöl).
5. Írd ki a három legkevesebbet futott autót.
6. Hány autó kerül **legfeljebb** 3 000 000 Ft-ba úgy, hogy **legfeljebb** 100 000 km van benne?
7. Listázd a benzines vagy hibrid Toyotákat évjárat szerint csökkenő sorrendben.
8. Mennyi a legolcsóbb ár, és mely autók kerülnek ennyibe? (Lehet, hogy több is van.)
9. Kérd be, legfeljebb mennyit költene a vevő. Ajánld fel a keretbe férő autók közül az öt legfiatalabbat (azonos évjáratnál az olcsóbb álljon elöl). Ha egy sincs: `Ennyiért nincs autónk.`
10. Mentsd a dízelautókat a `diesel.csv` fájlba márka, modell, majd évjárat szerint rendezve, fejléccel: `Marka,Modell,Evjarat,Km,Ar_Ft`.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| 1–2. feladat | 34 autó, 8 márka |
| 3. feladat | 3 autó; összesen 4 hibrid van, de egy régebbi |
| 4. feladat | 11 győri autó, 1 280 000 Ft-tól 9 060 000 Ft-ig |
| 6. feladat | 3 autó; köztük egy Opel Astra pontosan 100 000 km-rel. `<` jelekkel 2 lenne |
| 6. feladat: a pontosan 3 000 000 Ft-os Ford Focus | nincs a három között: 104 977 km van benne |
| 7. feladat zárójel nélkül | más lista: minden benzines Toyota és **minden** hibrid, márkától függetlenül |
| 8. feladat | 890 000 Ft, két autó: Opel Astra (Szeged), Skoda Octavia (Debrecen) |
| 9. feladat: `2500000` | öt autó, az első három 2015-ös, ár szerint növekvő sorrendben |
| 9. feladat: `500000` | `Ennyiért nincs autónk.` |
| 10. feladat | a `diesel.csv` 10 soros (fejléc és 9 autó); az első autó: `Ford,Focus,2020,59395,4570000` |

**Továbbfejlesztési lehetőségek:**

- A vevő a márkát és a legnagyobb futásteljesítményt is megadhatja; üres válasz azt jelenti, hogy az a szempont nem számít.
- Írd ki telephelyenként a legdrágább autót (négy lekérdezés).
- Írd ki márkánként, hány autó van a készletben (ciklus a márkák névsorán, benne egy `Count`; a 16. fejezetben egy lekérdezés lesz).

---

## Tétel, LINQ, SQL

| A kérdés | Tétel (ciklus) | LINQ | SQL |
|---|---|---|---|
| Melyek azok, amelyek…? | kiválogatás: üres lista, feltétel esetén `Add` | `concerts.Where(c => …)` | `SELECT * FROM concerts WHERE …` |
| Minden elemnek csak egy adata | másolás | `concerts.Select(c => c.Performer)` | `SELECT performer FROM concerts` |
| Milyen különböző értékek vannak? | különböző értékek: `Add`, ha még nincs benne | `….Select(c => c.Genre).Distinct()` | `SELECT DISTINCT genre FROM concerts` |
| Milyen sorrendben? | rendezés: `Sort` (6.8) vagy saját ciklus (7.4) | `….OrderBy(c => c.Day).ThenBy(c => c.Start)` | `… ORDER BY day, start` |
| Csökkenő sorrendben | rendezés | `….OrderByDescending(c => c.Audience)` | `… ORDER BY audience DESC` |
| Az első n | ciklus számlálóval | `….Take(3)` | `… LIMIT 3` |
| Lapozás | ciklus két határ között | `….Skip(10).Take(10)` | `… LIMIT 10 OFFSET 10` |

Egy teljes lánc és SQL megfelelője. A LINQ-ban abban a sorrendben írod a lépéseket, ahogy végrehajtódnak; az SQL-ben a `SELECT` áll elöl, pedig utoljára hajtódik végre.

```csharp
var top = concerts
    .Where(c => c.Stage == "Nagyszínpad")      // 1. szűrés
    .OrderByDescending(c => c.Audience)        // 2. rendezés
    .Take(5)                                   // 3. levágás
    .Select(c => c.Performer);                 // 4. leképezés
```

```sql
SELECT performer FROM concerts
WHERE stage = 'Nagyszínpad'
ORDER BY audience DESC
LIMIT 5;
```

*Más nyelvben:* a JavaScriptben a `Where`, a `Select` és az `OrderBy` párja a tömbök `filter`, `map` és `sort` metódusa. Két különbségre figyelj:

- A `filter` és a `map` azonnal lefut, és kész tömböt ad vissza. A `Where` és a `Select` csak „recept”, amely a használatakor fut le (14.6 feladat).
- A `sort` magát a tömböt rendezi át, ahogy itt a lista `Sort` metódusa (6.8 feladat), és ha nem adsz meg szempontot, a számokat is szövegként hasonlítja össze: `[10, 9, 1].sort()` eredménye `1, 10, 9`. Az `OrderBy` új sorozatot ad, a számokat pedig számként rendezi.

## Összefoglalás

- A `Where` eredménye sorozat: bejárható, tovább szűrhető, de nem indexelhető. Ha lista kell, vagy többször használod: `ToList()`.
- Lekérdezésnél `var` áll a változó típusa helyén.
- Összetett feltétel: ha `&&` és `||` is van benne, zárójelezz. Intervallum: két feltétel `&&` jellel; a határokról a feladat szövege dönt.
- `Select`: minden elemből más lesz (egy tulajdonsága, egy számított érték, egy szöveg). Utána az eredeti tulajdonságok már nem érhetők el.
- `Distinct`: különböző értékek; előtte `Select`. `string.Join(", ", sorozat)`: kiírás egy sorban.
- Rendezés: `OrderBy` vagy `OrderByDescending`, a további szempontok `ThenBy` vagy `ThenByDescending`. Két `OrderBy` egymás után hiba.
- `Take(n)`: az első n; `Skip(n)`: az első n nélkül. Rendezés nélkül a „legnagyobb három” nem értelmezhető.
- A lánc szokásos sorrendje: `Where` → `OrderBy` → `Take` → `Select`.
- A lekérdezés csak akkor fut le, amikor az eredményét használod, és minden használatkor újra.

A fejezet mintái egy programban:

```csharp
#nullable disable
List<Student> students =
[
    new() { Name = "Antal Lili", Group = "A", Points = 72 },
    new() { Name = "Bodó Máté", Group = "B", Points = 38 },
    new() { Name = "Cseh Anna", Group = "A", Points = 91 },
    new() { Name = "Dudás Bence", Group = "B", Points = 55 },
    new() { Name = "Erdős Dóra", Group = "A", Points = 91 },
];

List<Student> groupA = students.Where(s => s.Group == "A").ToList();         // kiválogatás
Console.WriteLine($"A csoport: {groupA.Count} fő");

List<string> names = students.Select(s => s.Name).ToList();                  // leképezés: csak a nevek
Console.WriteLine(string.Join(", ", names));

var groups = students.Select(s => s.Group).Distinct().Order();               // különböző értékek, rendezve
Console.WriteLine($"Csoportok: {string.Join(", ", groups)}");

var ranking = students                                                       // rendezés két szempont szerint
    .OrderByDescending(s => s.Points)
    .ThenBy(s => s.Name);
foreach (Student student in ranking)
{
    Console.WriteLine($"{student.Points,3}  {student.Name}");
}

var topTwoOfB = students                                                     // láncolás: szűr, rendez, levág, leképez
    .Where(s => s.Group == "B")
    .OrderByDescending(s => s.Points)
    .Take(2)
    .Select(s => $"{s.Name} ({s.Points})");
Console.WriteLine($"B csoport legjobbjai: {string.Join(", ", topTwoOfB)}");

class Student          // a rövidség kedvéért itt egy fájlban
{
    public string Name { get; set; }
    public string Group { get; set; }
    public int Points { get; set; }
}
```

A kimenete:

```text
A csoport: 3 fő
Antal Lili, Bodó Máté, Cseh Anna, Dudás Bence, Erdős Dóra
Csoportok: A, B
 91  Cseh Anna
 91  Erdős Dóra
 72  Antal Lili
 55  Dudás Bence
 38  Bodó Máté
B csoport legjobbjai: Dudás Bence (55), Bodó Máté (38)
```

## Mit ír ki?

Előbb gondold végig papíron, utána futtasd le.

**1.** Egyszerű tömbökön:

```csharp
int[] numbers = [4, 9, 2, 9, 5];
string[] words = ["alma", "szilva", "dió", "barack", "meggy"];

Console.WriteLine($"A: {string.Join(" ", numbers.Where(n => n > 4))}");
Console.WriteLine($"B: {string.Join(" ", numbers.Distinct().OrderDescending())}");
Console.WriteLine($"C: {string.Join(" ", words.Select(w => w.Length))}");
Console.WriteLine($"D: {string.Join(" ", words.OrderBy(w => w.Length).ThenBy(w => w))}");
Console.WriteLine($"E: {string.Join(" ", words.Where(w => w.Length > 4).Select(w => w.ToUpper()).Take(2))}");
Console.WriteLine($"F: {string.Join(" ", numbers.OrderBy(n => n).Skip(1).Take(3))}");
Console.WriteLine($"G: {words.OrderByDescending(w => w.Length).First()} {words.Select(w => w[0]).Distinct().Count()}");
Console.WriteLine($"H: {numbers.Select(n => n * 2).Where(n => n > 9).Count()}");
```

**2.** Objektumok listáján. A H sor előtt a lista egy elemmel bővül: számít ez a két korábban leírt lekérdezésnek?

```csharp
List<Dish> menu =
[
    new() { Name = "gulyás", Kind = "leves", Price = 1900 },
    new() { Name = "rántott sajt", Kind = "főétel", Price = 3200 },
    new() { Name = "húsleves", Kind = "leves", Price = 1500 },
    new() { Name = "palacsinta", Kind = "desszert", Price = 1200 },
    new() { Name = "pörkölt", Kind = "főétel", Price = 3600 },
    new() { Name = "somlói", Kind = "desszert", Price = 1500 },
];

var cheap = menu.Where(d => d.Price < 2000);
var byPrice = menu.OrderBy(d => d.Price).ThenBy(d => d.Name);
Console.WriteLine($"A: {string.Join(", ", cheap.Select(d => d.Name))}");
Console.WriteLine($"B: {string.Join(", ", menu.Select(d => d.Kind).Distinct())}");
Console.WriteLine($"C: {string.Join(", ", byPrice.Take(3).Select(d => d.Name))}");
Console.WriteLine($"D: {menu.OrderByDescending(d => d.Price).Skip(1).First().Name}");
Console.WriteLine($"E: {string.Join(" ", menu.Where(d => d.Kind == "leves").Select(d => d.Price / 1000))}");
Console.WriteLine($"F: {menu.Take(2).Count(d => d.Kind == "leves")}");
Console.WriteLine($"G: {menu.Where(d => d.Kind == "leves").Take(2).Count()}");
menu.Add(new() { Name = "tea", Kind = "ital", Price = 600 });
Console.WriteLine($"H: {cheap.Count()} {byPrice.First().Name}");

class Dish
{
    public string Name { get; set; }
    public string Kind { get; set; }
    public int Price { get; set; }
}
```

## Kapott program: a Nagyszínpad toplistája

A `ch14-top-list.cs` fájl a jegyzet `given-programs` mappájában van. Készíts új projektet a `Concert` osztállyal, a program szövegét másold a `Program.cs` fájlba, és futtasd le. A program eleje a szokásos beolvasás, itt csak az utána következő részt látod.

```csharp
var top = concerts
    .Where(c => c.Stage == "Nagyszínpad")
    .OrderByDescending(c => c.Audience)
    .Take(5)
    .Select(c => $"{c.Performer} ({c.Audience} néző)");

Console.WriteLine("A Nagyszínpad öt legnézettebb koncertje:");
foreach (string line in top)
{
    Console.WriteLine($"  {line}");
}
```

**A második és a harmadik lekérdezés:**

```csharp
var firstFive = concerts
    .Take(5)
    .Where(c => c.Stage == "Nagyszínpad")
    .OrderByDescending(c => c.Audience)
    .Select(c => $"{c.Performer} ({c.Audience} néző)");

Console.WriteLine("Ez mi lehet?");
foreach (string line in firstFive)
{
    Console.WriteLine($"  {line}");
}

var performers = concerts
    .Where(c => c.Stage == "Nagyszínpad")
    .Select(c => c.Performer)
    .Distinct()
    .Order();
Console.WriteLine($"A Nagyszínpad előadói ({performers.Count()}): {string.Join(", ", performers)}");
```

**Előbb értsd meg:**

1. A `top` és a `firstFive` lekérdezés ugyanazt a négy-öt metódust tartalmazza, mégis mást ír ki. Fogalmazd meg egy-egy mondatban, mit ad az egyik, és mit a másik. Miért csak két sora van a másodiknak?
2. Mi történne, ha a `top` lekérdezésben a `Select` sort a `Where` után, az `OrderByDescending` elé tennéd? Próbáld ki, és olvasd el a fordító üzenetét.
3. Hányszor fut le a `performers` lekérdezés az utolsó sorban?

**Módosítsd:**

1. A színpad nevét a felhasználó adja meg. A színpad koncertjeit egyszer válogasd ki listába (`ToList`), és a többi lekérdezés ebből a listából dolgozzon. Ha ilyen színpad nincs, a program írja ki; a többi rész az `else` ágba kerül.
2. A toplista soraiban a nap is szerepeljen (`07. 17.`); azonos nézőszámnál az előadó neve szerinti sorrend döntsön.
3. A `firstFive` lekérdezés helyett írd ki a színpad három **legkevésbé** nézett koncertjét egy sorban, vesszővel elválasztva.
4. Írd ki a színpad külföldi előadóit névsorban, vagy azt, hogy külföldi előadó nem volt.
5. A toplistát írd a `top.txt` fájlba is.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Az eredeti program első listája | Villanyfény (11996), Éjjeli Őrjárat (11270), Kék Bolygó (10751), Ötödik Évszak (10751), Static Garden (10170) |
| Az eredeti program második listája | Éjjeli Őrjárat (9940), Kaltwasser (6506): a fájl első öt sorából ez a kettő nagyszínpados |
| Az eredeti program utolsó sora | 11 előadó, az első az Árnyékbokszoló |
| A módosított program, `Tóparti színpad` | az első sor: 07. 17. Árnyékbokszoló (4150 néző); 14 előadó |
| Ugyanott a három legkevésbé nézett | Los Girasoles (1766), Velvet Harbour (1839), Neon Liget (1970) |
| Ugyanott a külföldi előadók | Los Girasoles, Northern Lanterns, Piccola Luna, Velvet Harbour |
| `Akusztik sátor` | az első sor: 07. 17. Cserebogár (800 néző); külföldiek: Los Girasoles, Mare Blu, Piccola Luna |
| `Kisszínpad` | `Ilyen színpad nincs.` |
| A `top.txt` | 5 sor |

## Gyakorló feladatok

Az 1–6. feladat a `concerts.csv`, a 7–9. a korábbi fejezetek fájljaival dolgozik (az osztályokat és a beolvasást onnan veheted át). A hosszabb láncokat tördeld több sorba, soronként egy metódussal.

1. **Esti program.** Listázd a 21:00-kor vagy később kezdődő koncerteket nap, azon belül kezdés szerint.
2. **Legrövidebbek.** Írd ki az öt legrövidebb koncertet; azonos hossznál a kisebb közönségű álljon elöl.
3. **Ütközések.** Kérj be egy előadót; listázd azokat a koncerteket, amelyek ugyanazon a napon, ugyanabban az időpontban kezdődnek, mint az ő valamelyik koncertje, de másik színpadon.
4. **Befejezés.** Melyik három koncert ér véget a legkésőbb az első napon? (A befejezés a kezdés és a hossz összege; az éjfél utáni befejezésre figyelj.)
5. **Országok.** Írd ki országkódonként egy sorban az onnan érkezett előadók nevét (előbb a különböző országkódok, utána ciklusban egy-egy lekérdezés).
6. **Műsorfüzet-oldal.** A felhasználó megadja az oldalméretet és az oldalszámot; a program a nap és kezdés szerint rendezett teljes program megfelelő oldalát írja ki, vagy jelzi, hogy nincs ilyen oldal.
7. **Vonatok.** A `trains.csv` alapján: az öt legtöbbet késő járat; a célállomások névsora; a délutáni InterCity járatok jegyár szerint csökkenő sorrendben.
8. **Mérkőzések.** A `matches.csv` alapján: a csapatok névsora; a három legnézettebb mérkőzés; egy bekért csapat összes mérkőzése időrendben, az eredménnyel.
9. **Kölcsönző.** A `rentals.csv` alapján: az eszközfajták névsora; a három leghosszabb kölcsönzés; a novemberi kölcsönzések mentése a `november.csv` fájlba díj szerint csökkenő sorrendben.
10. **Keresd meg!** Keresd meg a Microsoft Learn oldalán a `TakeLast` és a `SkipLast` metódust: mit adnak? Miben más a `TakeLast(3)`, mint a csökkenő rendezés utáni `Take(3)`? Nézd meg a `Chunk` metódust is: hogyan írnád meg vele a 14.5 feladat lapozását? Mindkettőt próbáld ki a `concerts` listán.

> **Vizsgaszemmel.** A listázós részfeladatoknál három dolog szokott elcsúszni.
>
> - **A sorrend:** ha a feladat rendezést kér, a szempontot és az irányt is add meg pontosan (növekvő vagy csökkenő; mi dönt egyezésnél). Ha nem kér, hagyd az eredeti sorrendet.
> - **A határ:** „legalább”, „legfeljebb”, „több mint”, „között”. Próbáld ki olyan adattal, amely pontosan a határra esik.
> - **A kiírás:** a sorozatot be kell járni, vagy `string.Join` hívással összefűzni. Ha a képernyőn `System.Linq.Enumerable…` jelenik meg, a lekérdezést írtad ki az elemei helyett.
>
> Hosszabb láncot tördelj több sorba, soronként egy metódussal: így a hibás lépést megjegyzésbe téve gyorsan megtalálod, hol romlik el az eredmény.

<!-- pdf-page-break -->

# 15 – LINQ: több sorozatból egy (halmazműveletek)

| | |
|---|---|
| **Témakör** | két sorozatból egy: metszet (`Intersect`), különbség (`Except`), unió (`Union`); szimmetrikus különbség; a halmaz mint típus (`HashSet<T>`); halmazműveletek objektumokon: kulcs szerint (`DistinctBy`, `ExceptBy`, `IntersectBy`, `UnionBy`) és rekorddal; összefűzés (`Concat`), párosítás (`Zip`) |
| **Előfeltétel** | 14. fejezet: `Where`, `Select`, `Distinct`, `OrderBy`, `ToList`; 11. fejezet: egyenlőség (11.2), rekord (11.3); 7.2 feladat: metszet, unió és különbség ciklussal; 5.4 feladat: tuple |
| **Törzsfeladatok** | 15.1, 15.2, 15.3, 15.5 |
| **Becsült idő** | kb. 8 tanóra |

Az előző három fejezetben minden lekérdezés **egy** sorozatból indult. Most kettőből: „kik szerepelnek mindkét névsorban?”, „ki hiányzik az egyikből?”, „mi változott a tavaszi állapothoz képest?”. Két lista összevetése a hétköznapi programozás egyik leggyakoribb feladata. Ilyenkor a sorozatot **halmaznak** tekinted: csak az számít, mi van benne, az nem, hogy hányadik helyen áll és hányszor szerepel.

A 7.2 feladatban ugyanezt ciklussal oldottad meg: három saját metódust írtál a metszetre, az unióra és a különbségre. A LINQ mindháromra kész metódust ad, és mindegyik **két sorozatból készít egy harmadikat**.

A 15.1–15.4 feladat a 14. fejezet `concerts.csv` fájljával és `Concert` osztályával dolgozik, a 15.5 feladat két új fájllal.

**Olvasnivaló a fejezethez** (csharptutorial.hu, *Helló C#! Helló Világ!*): [LINQ halmazműveletek, összefűzés, szeletelés](https://csharptutorial.hu/docs/hellovilag-hellocsharp/8-nyelvi-szolgaltatasok/linq-halmaz-muveletek-osszefuzes-szeleteles/).

---

## 15.1 Ki lép fel többször?

**Cél:** a szervezők tudni szeretnék, mely előadók lépnek fel pénteken és szombaton is, kik csak pénteken, hányan lépnek fel a két nap valamelyikén, és kik állnak színpadra mindhárom napon. Mindegyik kérdés két névsort vet össze.

**Minta kimenet:**

```text
Pénteken és szombaton is fellép (7):
  Árnyékbokszoló, Hajnali Járat, Holdvilág Kvartett, Los Girasoles, Mákvirág, Ötödik Évszak, Szélkakas
Pénteken igen, szombaton nem (8):
  Búzavirág Banda, Cserebogár, Kék Bolygó, Kontraszt, Piccola Luna, Static Garden, Tengerszem, Villanyfény
Pénteken vagy szombaton fellép: 23 előadó
Ellenőrzés: 15 + 15 − 7 = 23
Mindhárom napon fellép: Los Girasoles, Mákvirág
Csak vasárnap lép fel: Parázs, Velvet Harbour, Zápor
```

> **Új elem: metszet, különbség, unió (`Intersect`, `Except`, `Union`)**
>
> <!-- pdf-breakable -->
>
> ![Négy kis ábra két-két körrel. Metszet: a két kör közös része. Különbség: az egyik kör a közös rész nélkül, kétféle irányban. Unió: a két kör együtt.](img/fig-15-set-operations.svg)
>
> | Metódus | Mit ad? | A 7.2 feladatban |
> |---|---|---|
> | `a.Intersect(b)` | ami mindkét sorozatban benne van | `Intersection` |
> | `a.Except(b)` | ami `a`-ban benne van, de `b`-ben nincs | `Difference` |
> | `a.Union(b)` | ami legalább az egyikben benne van | `Union` |
>
> ```csharp
> var friday = concerts.Where(c => c.Day == new DateTime(2026, 7, 17)).Select(c => c.Performer);
> var saturday = concerts.Where(c => c.Day == new DateTime(2026, 7, 18)).Select(c => c.Performer);
> var both = friday.Intersect(saturday);          // mindkét napon
> var onlyFriday = friday.Except(saturday);       // pénteken igen, szombaton nem
> var any = friday.Union(saturday);               // legalább az egyik napon
> ```
>
> - Mindhárom **új sorozatot** ad, a két eredeti nem változik. Az eredmény ugyanolyan lekérdezés, mint a `Where` eredménye: megszámolható, rendezhető, és újabb halmazművelet is követheti (`friday.Intersect(saturday).Intersect(sunday)`).
> - Az eredményben **minden érték egyszer** szerepel, akkor is, ha az eredeti sorozatokban többször állt. Ettől halmazművelet: a halmazban egy elem vagy benne van, vagy nincs; „kétszer benne lenni” nem lehet.
> - A különbségnél **számít a sorrend**: a `friday.Except(saturday)` a csak pénteken, a `saturday.Except(friday)` a csak szombaton fellépőket adja. A metszetnél és az uniónál a két sorozat felcserélhető, legfeljebb az elemek sorrendje lesz más.
> - Az elemek az első sorozat sorrendjében következnek, az uniónál utánuk a második sorozat új elemei. Ha névsor kell, a végére `Order()` kerül.
> - Az összehasonlítás **egyszerű értékeken** (szöveg, szám) működik úgy, ahogy várod: ezért áll a két lekérdezés végén `Select`. Hogy teljes `Concert` objektumokkal mi történik, az a 15.3 feladat témája.
> - Ellenőrzés, ahogy a 7.2 feladatban: az unió elemszáma a két névsor elemszámának összege, mínusz a metszet elemszáma.
>
> Bővebben: [halmazműveletek](https://learn.microsoft.com/dotnet/csharp/linq/standard-query-operators/set-operations), [LINQ halmazműveletek](https://csharptutorial.hu/docs/hellovilag-hellocsharp/8-nyelvi-szolgaltatasok/linq-halmaz-muveletek-osszefuzes-szeleteles/)

**Működés:**

1. Új projekt, a szokásos kezdéssel: a `Concert` osztály és a beolvasás a 14. fejezetből.
2. Készítsd el a három nap előadóinak névsorát: három lekérdezés, mindegyik végén `Select(c => c.Performer)`.
3. A péntek és a szombat metszetét, különbségét és unióját tedd egy-egy változóba (`both`, `onlyFriday`, `any`): a létszámukat és az elemeiket is kiírod.
4. A neveket névsorban, vesszővel elválasztva írd ki (`string.Join`, 3.3 feladat). A hosszú névsor a címsor alá, külön sorba kerüljön.
5. Az ellenőrző sor a két névsor és a metszet létszámából számolja ki az unió létszámát.
6. A mindhárom napon fellépőkhöz két metszet kell egymás után, a csak vasárnap fellépőkhöz két különbség.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Pénteken és szombaton is | 7 előadó, névsorban az első az Árnyékbokszoló |
| Pénteken igen, szombaton nem | 8 előadó |
| Felcseréled: `saturday.Except(friday)` | szintén 8 előadó, de mások: DJ Tücsök, Éjjeli Őrjárat, Kaltwasser, Mare Blu, Neon Liget, Northern Lanterns, Öreg Híd, Rozsda |
| Az unió és az ellenőrző sor | 23 előadó; `15 + 15 − 7 = 23` |
| Mindhárom napon | Los Girasoles, Mákvirág |
| Csak vasárnap | Parázs, Velvet Harbour, Zápor |
| A csak vasárnap fellépőket így számolod: `sunday.Except(friday.Union(saturday))` | ugyanaz a három név: „se pénteken, se szombaton” annyi, mint „a kettő uniójában nincs benne” |
| A metszet kiírásából elhagyod az `Order()` hívást | ugyanaz a 7 név a fájl sorrendjében: az első a Holdvilág Kvartett |

**Továbbfejlesztési lehetőségek:**

- Mely műfajok szólalnak meg a Nagyszínpadon, de az Akusztik sátorban nem? (Három ilyen van.)
- Van-e olyan előadó, aki mindhárom színpadon fellép? Ha nincs, a program ezt írja ki (`Any`, 13.1).
- Kérj be egy előadót, és írd ki, mely napokon lép fel; ha egyiken sem, azt.

> **Háttér: körök, amelyekkel gondolkodni lehet**
>
> A doboz ábráin két egymást metsző kör látható: ez a **Venn-diagram**. John Venn angol logikus vezette be 1880-ban. Minden halmaznak egy kör felel meg, és a körök úgy metszik egymást, hogy **minden lehetséges eset** külön tartományt kapjon. Két körnél négy tartomány van: csak az egyik, csak a másik, mindkettő, és egyik sem (ez a körökön kívüli rész).
>
> Venn nem a semmiből indult: Leonhard Euler svájci matematikus már 1768-ban körökkel magyarázta a logikai következtetéseket, és Venn a saját ábráit még „Euler-köröknek” nevezte.
>
> Ha egy halmazos feladatban elakadsz, rajzold le a köröket, satírozd be, ami kell, és csak utána írd le a metódusokat. Három halmazhoz három kör és nyolc tartomány tartozik.

---

## 15.2 Vagy az egyik, vagy a másik

**Cél:** két színpad műsorát hasonlítod össze. Mely műfajok szólnak a Nagyszínpad és az Akusztik sátor közül **pontosan az egyiken**? Hány előadó lép fel a Nagyszínpad és a Tóparti színpad közül pontosan az egyiken? Ez a **szimmetrikus különbség**. Kész LINQ-metódus nincs rá: a meglévő háromból kell összerakni, és ez kétféleképpen is megtehető.

**Minta kimenet:**

```text
Műfajok
  Nagyszínpad: elektronikus, hiphop, pop, rock
  Akusztik sátor: jazz, népzene, pop
  Mindkét színpadon: pop
  Csak az egyiken: elektronikus, hiphop, jazz, népzene, rock

Előadók
  Nagyszínpad: 11, Tóparti színpad: 14, mindkettőn: 5
  Csak a Nagyszínpadon: 6, csak a Tóparti színpadon: 9
  Pontosan az egyiken: 15 (a másik képlettel is 15)
  Névsorban az első három: DJ Tücsök, Éjjeli Őrjárat, Kaltwasser
  Ellenőrzés: 11 + 14 − 2 · 5 = 15
  Halmazzal (HashSet): 15
```

> **Új elem: szimmetrikus különbség**
>
> <!-- pdf-breakable -->
>
> ![Két sor, mindkettőben három kis ábra. Felül: az egyik különbség és a másik különbség együtt. Alul: az unió a metszet nélkül. Mindkét sor eredménye ugyanaz: a két kör a közös rész nélkül.](img/fig-15-symmetric-difference.svg)
>
> ```csharp
> var onlyOne = a.Except(b).Union(b.Except(a));            // a két különbség együtt
> var onlyOneAgain = a.Union(b).Except(a.Intersect(b));    // az unió a metszet nélkül
> ```
>
> - A szimmetrikus különbség azokat az elemeket adja, amelyek a két sorozat közül **pontosan az egyikben** szerepelnek: vagy az egyikben, vagy a másikban, de nem mindkettőben.
> - A két képlet ugyanazt a sorozatot adja; az ábra két sora mutatja, miért. Azt használd, amelyiket könnyebben elolvasod.
> - Azért **szimmetrikus**, mert a két sorozat felcserélhető: `a` és `b` cseréje után ugyanazok az elemek maradnak. Az `Except` önmagában nem ilyen.
> - Az elemszáma az unió elemszáma mínusz a metszeté. Másképp: a két sorozat elemszámának összege mínusz a metszet elemszámának **kétszerese**, mert a közös elemek mindkét sorozatból kiesnek.
> - Ha elemszámokkal számolsz, a névsorokban ne legyen ismétlődés. Egy előadó ugyanazon a színpadon kétszer is felléphet, ezért áll a `Select` után `Distinct`.

> **Jó tudni: a halmaz mint típus (`HashSet<T>`)**
>
> A lista sorszámozott, és ugyanaz az érték többször is szerepelhet benne. A **halmaz** (`HashSet<T>`) olyan gyűjtemény, amelyben minden érték legfeljebb egyszer szerepel, és nincs sorszámozás (nincs `[0]`).
>
> ```csharp
> HashSet<string> genres = ["rock", "pop"];
> bool added = genres.Add("jazz");                  // True: bekerült
> added = genres.Add("pop");                        // False: már benne volt, a halmaz nem változik
> Console.WriteLine(genres.Count);                  // 3
>
> HashSet<string> mainSet = mainActs.ToHashSet();   // lekérdezésből halmaz
> mainSet.SymmetricExceptWith(lakeActs);            // a mainSet tartalma megváltozik
> ```
>
> - Az `Add` logikai értéket ad vissza: bekerült-e az elem. A „hozzáadás, ha még nincs benne” így egyetlen hívás.
> - A halmaznak saját halmazműveletei vannak: `UnionWith`, `IntersectWith`, `ExceptWith`, `SymmetricExceptWith`. A szimmetrikus különbségre itt van kész metódus.
> - A nagy különbség a LINQ-hoz képest: ezek a metódusok **nem adnak vissza semmit**, hanem azt a halmazt módosítják, amelyiken meghívod őket. A LINQ metódusai új sorozatot adnak, az eredetihez nem nyúlnak.
> - A `ToHashSet()` ugyanúgy „lefényképezi” a lekérdezés eredményét, mint a `ToList()` (14.6), csak halmazba.
> - A halmazban a `Contains` nagy adatmennyiségnél is gyors. Hogy miért, azt a 28. fejezet mutatja meg.
>
> Bővebben: [HashSet&lt;T&gt;](https://learn.microsoft.com/dotnet/api/system.collections.generic.hashset-1)

**Működés:**

1. Új projekt, a szokásos kezdéssel.
2. Készítsd el a Nagyszínpad és az Akusztik sátor műfajainak sorozatát (`Where`, `Select`, `Distinct`). Írd ki mindkettőt, a közös műfajokat, végül a csak az egyiken megszólalókat; az utóbbihoz az első képletet használd.
3. Készítsd el ugyanígy a Nagyszínpad és a Tóparti színpad előadóinak névsorát, a végén `Distinct` hívással.
4. Tedd külön változóba a metszetet és a két különbséget. Ezekből rakd össze a szimmetrikus különbséget mindkét képlettel, és írd ki mindkettő elemszámát.
5. Írd ki névsorban az első három nevet (`Order`, `Take`).
6. Az ellenőrző sor a létszámokból számol: a két névsor létszámának összege mínusz a közös létszám kétszerese.
7. Végül ugyanez halmazzal: a két névsorból `ToHashSet`, az egyiken `SymmetricExceptWith`, és a halmaz `Count` tulajdonsága.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Műfajok csak az egyik színpadon | öt műfaj; a pop hiányzik, mert az mindkettőn szól |
| Előadók pontosan az egyik színpadon | 15, mindkét képlettel |
| Az ellenőrző sor | `11 + 14 − 2 · 5 = 15` |
| A `mainSet.Count` értéke a `SymmetricExceptWith` előtt és után | előtte 11, utána 15: a hívás magát a halmazt alakította át |
| Az első képletben felcseréled a két színpadot | ugyanaz a 15 előadó; névsorba rendezve ugyanaz a lista |
| Az előadók névsorából elhagyod a `Distinct` hívást | `Nagyszínpad: 15`, az ellenőrző sor `15 + 15 − 2 · 5 = 20`, pedig a helyes érték 15: létszámokkal csak ismétlődés nélküli névsoron lehet számolni |
| Egy sorozat szimmetrikus különbsége önmagával | üres sorozat |

**Továbbfejlesztési lehetőségek:**

- Írd meg a szimmetrikus különbséget harmadik módon is, egyetlen `Where` hívással: az unió elemei közül az kell, amelyre a két `Contains` eredménye **különbözik** (`a.Contains(x) != b.Contains(x)`). Két logikai érték akkor különbözik, ha pontosan az egyik igaz: ez a „kizáró vagy”.
- Mely előadók lépnek fel a három nap közül **pontosan egy** napon? Vigyázz: ha a péntek és a szombat szimmetrikus különbségét a vasárnappal újra szimmetrikus különbségbe vonod, 11 nevet kapsz, pedig a helyes válasz 9. Rajzold le három körrel, mit ad a kétszeres szimmetrikus különbség, és kik a fölösleges ketten.
- A program kérje be a két színpad nevét.

---

## 15.3 Egy előadó, egy sor

**Cél:** eddig névsorokat hasonlítottál össze, és neveket kaptál vissza. A műsorfüzetbe most több kell: az előadók listája műfajjal és országgal (minden előadó egyszer), és azoknak a szombati koncerteknek minden adata, amelyek előadója pénteken még nem lépett fel. Ehhez a halmazműveleteket **objektumokon** kell elvégezni.

**Minta kimenet:**

```text
Koncertek: 45; Distinct után: 45
Előadók: 26; névsorban az első öt:
  Árnyékbokszoló (hiphop, HU)
  Búzavirág Banda (népzene, HU)
  Cserebogár (népzene, HU)
  DJ Tücsök (elektronikus, HU)
  Éjjeli Őrjárat (rock, HU)
Szombaton fellép, pénteken nem lépett fel (8 koncert):
  16:00 Northern Lanterns (rock, UK), Tóparti színpad
  17:00 Kaltwasser (elektronikus, DE), Nagyszínpad
  17:30 Öreg Híd (rock, HU), Tóparti színpad
  18:30 Éjjeli Őrjárat (rock, HU), Nagyszínpad
  18:45 Mare Blu (jazz, IT), Akusztik sátor
  19:00 DJ Tücsök (elektronikus, HU), Tóparti színpad
  20:00 Neon Liget (elektronikus, HU), Nagyszínpad
  20:30 Rozsda (rock, HU), Tóparti színpad
Szombaton és pénteken is fellép: 7 koncert
Rekorddal: mindkét napon 7, a két napon összesen 23 előadó
  például: Act { Name = Árnyékbokszoló, Genre = hiphop, Country = HU }
```

> **Új elem: halmazművelet kulcs szerint (`DistinctBy`, `ExceptBy`, `IntersectBy`, `UnionBy`)**
>
> <!-- pdf-breakable -->
>
> A `concerts.Distinct()` mind a 45 koncertet visszaadja: két `Concert` objektum csak akkor egyenlő, ha ugyanaz az objektum (11.2), ilyen pedig a listában nincs. Ugyanezért üres a pénteki és a szombati koncertek metszete: egy koncert csak az egyik napon van. Meg kell mondanod, **mi szerint** számít két koncert azonosnak: ez a kulcs.
>
> ```csharp
> var acts = concerts.DistinctBy(c => c.Performer);        // előadónként egy koncert: az első
>
> var fridayNames = fridayConcerts.Select(c => c.Performer);
> var newcomers = saturdayConcerts.ExceptBy(fridayNames, c => c.Performer);
> var returning = saturdayConcerts.IntersectBy(fridayNames, c => c.Performer);
> ```
>
> | Metódus | Mit ad? |
> |---|---|
> | `a.DistinctBy(kulcs)` | kulcsonként az első elem |
> | `a.ExceptBy(kulcsok, kulcs)` | `a` azon elemei, amelyek kulcsa nincs a megadott kulcsok között |
> | `a.IntersectBy(kulcsok, kulcs)` | `a` azon elemei, amelyek kulcsa a megadott kulcsok között van |
> | `a.UnionBy(b, kulcs)` | `a` és `b` elemei együtt, kulcsonként az első |
>
> - Az eredmény **teljes objektumok** sorozata: a `newcomers` elemeinek megvan a kezdése, a színpada, a műfaja. Ez a nyereség a 15.1 feladat névsoraihoz képest.
> - Az `ExceptBy` és az `IntersectBy` második sorozata nem koncertekből, hanem **kulcsokból** áll (itt nevekből): ezért kell előbb a `fridayNames`. Az `UnionBy` kivétel, ott mindkét sorozat objektumokból áll.
> - A sima `Intersect` és `Except` objektumokon akkor működik, ha a két sorozat **ugyanazokból az objektumokból** válogat: a pénteki és a nagyszínpadi koncertek metszete öt koncert, mert mindkét szűrés ugyanabból a listából dolgozik. Két külön beolvasott lista vagy két `new` hívás objektumai viszont sosem azonosak.
> - Ezek is halmazműveletek: **kulcsonként egy** elem marad. Ha egy előadónak a sorozatban több koncertje van, csak az elsőt kapod vissza. Ha mindegyik kell, szűrj: `Where(c => !fridayNames.Contains(c.Performer))`.
>
> Bővebben: [Enumerable.DistinctBy](https://learn.microsoft.com/dotnet/api/system.linq.enumerable.distinctby), [Enumerable.ExceptBy](https://learn.microsoft.com/dotnet/api/system.linq.enumerable.exceptby)

> **Jó tudni: rekorddal a sima halmazműveletek is működnek**
>
> A rekord (11.3) adat szerint egyenlő: két rekord azonos, ha minden adatuk megegyezik. Rekordok sorozatán ezért a `Distinct`, az `Intersect`, az `Except` és az `Union` kulcs megadása nélkül is azt teszi, amit vársz.
>
> ```csharp
> record Act(string Name, string Genre, string Country);
> ```
>
> ```csharp
> var fridayActs = fridayConcerts.Select(c => new Act(c.Performer, c.Genre, c.Country));
> var saturdayActs = saturdayConcerts.Select(c => new Act(c.Performer, c.Genre, c.Country));
> var bothDays = fridayActs.Intersect(saturdayActs);       // 7 előadó
> ```
>
> A `Select` minden koncertből kis rekordot készít, csak azokkal az adatokkal, amelyek az összehasonlításban számítanak. A koncert napja és kezdése szándékosan marad ki: azokkal együtt két különböző napi fellépés sosem lenne egyenlő.
>
> Egyenlőséget a rekord tud, sorrendet nem: rekordok sorozatán az `Order()` futási hibát ad. Rendezni az `OrderBy(a => a.Name)` hívással lehet.
>
> Melyiket válaszd? Ha az eredményben az eredeti objektumok kellenek minden adatukkal, a kulcs szerinti metódust. Ha elég néhány adat, és ezeket több helyen is össze kell hasonlítanod, a rekordot.

**Működés:**

1. Új projekt, a szokásos kezdéssel.
2. Írd ki a koncertek számát és a `concerts.Distinct()` elemszámát: a kettő megegyezik.
3. `DistinctBy` hívással készíts előadónként egy koncertből álló sorozatot. Írd ki az elemszámát, és névsorban az első öt előadót műfajjal és országgal.
4. Készítsd el a pénteki és a szombati koncertek sorozatát (most `Select` nélkül, teljes objektumokkal), és külön a pénteki nevekét.
5. `ExceptBy` hívással válogasd ki a szombati koncertek közül azokat, amelyek előadója pénteken nem lépett fel. Írd ki őket kezdés szerint, a színpaddal együtt.
6. `IntersectBy` hívással számold meg, hány szombati koncert előadója lépett fel pénteken is.
7. Készíts `Act` rekordot külön fájlban, és a két nap koncertjeiből készíts rekordok sorozatát. Írd ki a metszet és az unió elemszámát, és névsorban az első közös előadót a rekord szöveges alakjával.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| `concerts.Distinct().Count()` | 45: az objektumok mind különbözők |
| `DistinctBy` az előadó szerint | 26 előadó; névsorban az első az Árnyékbokszoló |
| Szombaton fellép, pénteken nem | 8 koncert; az első 16:00-kor a Northern Lanterns |
| Szombaton és pénteken is | 7 koncert; 8 + 7 = 15, ennyi koncert van szombaton |
| Rekorddal | mindkét napon 7, a két napon összesen 23 előadó: ugyanaz, mint a 15.1 feladatban |
| Az `Act` rekord helyett ugyanilyen tulajdonságú osztályt használsz | a metszet 0, az unió 30 elemű: az osztály példányai nem adat szerint egyenlők |
| A közös előadókat `Order()` hívással rendezed | futási hiba: a rekordnak nincs sorrendje, `OrderBy(a => a.Name)` kell |
| A pénteki és a nagyszínpadi koncertek metszete sima `Intersect` hívással | 5 koncert: itt működik, mert mindkét sorozat ugyanannak a listának az objektumaiból áll |
| A teljes `concerts` listán: `ExceptBy(fridayNames, c => c.Performer)`, illetve `Where(c => !fridayNames.Contains(c.Performer))` | 11, illetve 16 koncert: az `ExceptBy` előadónként csak egyet ad vissza |

**Továbbfejlesztési lehetőségek:**

- Írd ki országonként az első koncertet (`DistinctBy` az ország szerint). Miért éppen ezek kerültek a listába?
- Hány külföldi előadó lép fel a fesztiválon? (Szűrés, utána `DistinctBy`.)
- A péntek és a szombat összes előadója egy sorozatban, teljes koncertadatokkal: `fridayConcerts.UnionBy(saturdayConcerts, c => c.Performer)`. Hány eleme van, és melyik napi koncertje marad meg annak, aki mindkét napon fellép?

---

## 15.4 Fellépések és szünetek

**Cél:** két olyan művelet, amely szintén két sorozatból készít egyet, de nem halmazművelet. Az **összefűzés** egymás után teszi a két sorozatot, ismétlődésekkel együtt: ebből derül ki, hány fellépés van pénteken és szombaton összesen. A **párosítás** a két sorozat azonos sorszámú elemeit teszi egymás mellé: ezzel nézed meg, mennyi idő marad a Nagyszínpadon két egymást követő koncert között az átszerelésre, és hol csúszik egymásra kettő.

**Minta kimenet:**

<!-- színek: 11:3-43 piros -->
```text
Péntek és szombat együtt: 30 fellépés, 23 előadó

Nagyszínpad, július 17.
  17:00–18:00 Static Garden
  18:30–20:15 Villanyfény
  20:00–21:30 Mákvirág
  21:45–23:30 Hajnali Járat
  23:30–00:45 Kék Bolygó
Váltások:
  Static Garden és Villanyfény: 30 perc szünet
  Villanyfény és Mákvirág: 15 perc átfedés!
  Mákvirág és Hajnali Járat: 15 perc szünet
  Hajnali Járat és Kék Bolygó: 0 perc szünet
```

A piros sor átfedést jelez: a következő koncert előbb kezdődik, mint ahogy az előző véget ér.

> **Új elem: összefűzés (`Concat`)**
>
> ```csharp
> var appearances = friday.Concat(saturday);      // 30 név: a pénteki 15, utána a szombati 15
> var performers = friday.Union(saturday);        // 23 név: mindenki egyszer
> ```
>
> A `Concat` semmit nem vizsgál: a második sorozat elemeit az első után fűzi. Aki mindkét napon fellép, kétszer szerepel benne. Az unió ugyanez ismétlődések nélkül: a `friday.Concat(saturday).Distinct()` és a `friday.Union(saturday)` ugyanazt adja.
>
> Mikor melyik kell? Ha az a kérdés, **kik**, akkor `Union`. Ha az, hogy **hány alkalom**, vagy egyszerűen két listát kell egymás után tenni (két fájl sorait, két hónap adatait), akkor `Concat`.
>
> Bővebben: [Enumerable.Concat](https://learn.microsoft.com/dotnet/api/system.linq.enumerable.concat)

> **Új elem: párosítás (`Zip`)**
>
> <!-- pdf-breakable -->
>
> ```csharp
> string[] names = ["Anna", "Bence", "Csilla"];
> int[] points = [42, 37, 45];
> var lines = names.Zip(points, (name, point) => $"{name}: {point} pont");
> // Anna: 42 pont, Bence: 37 pont, Csilla: 45 pont
> ```
>
> - A `Zip` az első sorozat első elemét a második sorozat első elemével párosítja, a másodikat a másodikkal, és így tovább. A lambda **két paramétert** kap, a pár két tagját, és azt adja meg, mi legyen a párból.
> - Ha a két sorozat nem egyforma hosszú, a **rövidebb dönt**: a hosszabb maradék elemei kimaradnak, hiba nincs.
> - Lambda nélkül a `Zip` eredménye párok (tuple, 5.4) sorozata; a `foreach` fejében a pár rögtön két változóra bontható.
>
> Gyakori fogás, hogy a sorozatot **önmaga eggyel eltolt másolatával** párosítod: így minden elem a rákövetkezőjével kerül párba.
>
> ```csharp
> foreach ((Concert previous, Concert next) in evening.Zip(evening.Skip(1)))
> ```
>
> Öt koncertből négy pár lesz, mert az utolsónak már nincs párja:
>
> | `evening` | `evening.Skip(1)` |
> |---|---|
> | Static Garden | Villanyfény |
> | Villanyfény | Mákvirág |
> | Mákvirág | Hajnali Járat |
> | Hajnali Járat | Kék Bolygó |
> | Kék Bolygó | (nincs párja, kimarad) |
>
> Bővebben: [Enumerable.Zip](https://learn.microsoft.com/dotnet/api/system.linq.enumerable.zip)

**Működés:**

1. Új projekt, a szokásos kezdéssel; a `WriteLineColored` metódust az 5.1 feladatból veheted át.
2. Készítsd el a pénteki és a szombati előadók névsorát (15.1), és írd ki az összefűzött sorozat és az unió elemszámát.
3. Válogasd ki a Nagyszínpad pénteki koncertjeit, rendezd kezdés szerint, és tedd **listába** (`ToList`), mert többször használod.
4. Írd ki a koncerteket a kezdés és a befejezés időpontjával. A befejezés: `c.Start.AddMinutes(c.Minutes)`.
5. Párosítsd a listát az eggyel eltolt önmagával, és járd be a párokat.
6. A szünet hossza percben: a két kezdés különbsége (a későbbiből a korábbit, 9.8), mínusz az első koncert hossza. Egy sorban: `(int)(next.Start - previous.Start).TotalMinutes - previous.Minutes`.
7. Ha a szünet negatív, piros sor az átfedés hosszával (a szám ellentettjével); különben a szünet hossza.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Az első sor | 30 fellépés, 23 előadó |
| A `friday.Concat(saturday).Distinct()` elemszáma | 23, mint az unióé |
| A váltások száma | 4 sor: öt koncert, négy pár |
| Villanyfény és Mákvirág | piros sor, 15 perc átfedés: a Villanyfény 20:15-ig játszik, a Mákvirág 20:00-kor kezd |
| Hajnali Járat és Kék Bolygó | 0 perc szünet; ez nem átfedés, a sor nem piros |
| A szünetet így számolod: `(next.Start - previous.Start.AddMinutes(previous.Minutes)).TotalMinutes` | az átfedésnél −15 helyett 1425 percet kapsz: két `TimeOnly` különbsége sosem negatív, „átfordul” az éjfélen |
| A Tóparti színpad, július 19. | négy szünet: 40, 30, 45 és 40 perc; átfedés nincs |
| Az Akusztik sátor, július 18. | 30 és 15 perc szünet, 15 perc átfedés (Szélkakas és Mare Blu), majd 15 perc szünet |

**Továbbfejlesztési lehetőségek:**

- A program vizsgálja végig mind a három színpad mind a három napját (két egymásba ágyazott ciklus a színpadok és a napok különböző értékein), és csak az átfedéseket írja ki. A teljes műsorban négy van.
- Írd ki a leghosszabb szünetet is: a `Zip` lambdás alakjával készíts a szünetek hosszából számsorozatot, és vedd a legnagyobbat (`Max`, 12.3).
- A három legnézettebb koncert kapjon érmet: párosítsd a nézőszám szerint csökkenően rendezett előadóneveket az `["arany", "ezüst", "bronz"]` tömbbel. Miért nem kell hozzá `Take(3)`?

> **Háttér: a cipzár**
>
> A `Zip` név a cipzárból jön (angolul *zipper*): annak a két fogsora is úgy kapcsolódik össze, hogy az egyik oldal első foga a másik oldal első fogával találkozik, a második a másodikkal. A művelet a funkcionális programozási nyelvekből került a C#-ba, és ott is így hívják. A tömörített `.zip` fájlokhoz nincs köze, csak a nevük egyezik.

---

## 15.5 Tavaszi és őszi leltár

**Cél:** záró feladat. Az iskola eszközeit évente kétszer leltározzák, a két leltár két fájlban van. A program megmondja, mi tűnt el, mi új, és mi változott (másik terembe került, vagy más lett az állapota), a változásokat pedig fájlba is írja. Két állapot összehasonlítása a halmazműveletek leggyakoribb gyakorlati haszna.

Az `inventory-spring.csv` eleje; az `inventory-autumn.csv` felépítése ugyanilyen:

```text
Leltari_szam,Megnevezes,Terem,Allapot
E-1001,laptop,Informatika 1,jó
E-1002,laptop,Informatika 1,jó
E-1003,laptop,Informatika 1,javítandó
```

A leltári szám egyedi: ez azonosítja az eszközt. Az állapot `jó`, `javítandó` vagy `selejt`. A tavaszi fájl leltári szám szerint, az őszi termenként rendezett: **a két fájl sorrendje nem egyezik**, sorról sorra összehasonlítani nem lehet.

**Minta kimenet:**

```text
Tavaszi leltár: 24 tétel, őszi leltár: 25 tétel
A két leltárban együtt 28 különböző leltári szám szerepel.
Hiányzik (tavasszal megvolt, ősszel nincs): 3
  E-1010 nyomtató (Könyvtár, javítandó)
  E-1021 írásvetítő (Raktár, selejt)
  E-1023 monitor (Raktár, selejt)
Új (csak az őszi leltárban): 4
  E-1025 laptop (Informatika 1, jó)
  E-1026 laptop (Informatika 2, jó)
  E-1027 mikrofon (Stúdió, jó)
  E-1028 kamera (Stúdió, jó)
Mindkét leltárban szerepel: 21, ebből változatlan: 14, megváltozott: 7
  E-1003 laptop | tavasz: Informatika 1, javítandó | ősz: Informatika 1, jó
  E-1007 projektor | tavasz: Informatika 2, javítandó | ősz: Informatika 2, selejt
  E-1012 mikroszkóp | tavasz: Fizika szertár, jó | ősz: Fizika szertár, javítandó
  E-1016 keverőpult | tavasz: Díszterem, jó | ősz: Stúdió, jó
  E-1017 mikrofon | tavasz: Díszterem, javítandó | ősz: Stúdió, jó
  E-1018 táblagép | tavasz: Könyvtár, jó | ősz: Fizika szertár, jó
  E-1022 monitor | tavasz: Raktár, jó | ősz: Informatika 1, jó
Csak az egyik leltárban szereplő terem: Raktár, Stúdió
A változások listája elkészült: inventory-changes.csv (14 sor)
```

> **Kapaszkodó: melyik kérdéshez melyik művelet?**
>
> Az eszköz rekord: `record Item(string Id, string Name, string Room, string Condition);`. Így a feladatban mindkét összehasonlítás előkerül: **kulcs szerint** (ugyanaz az eszköz-e?) és **adat szerint** (ugyanúgy szerepel-e?).
>
> | A kérdés | Mit hasonlítasz össze? | Művelet |
> |---|---|---|
> | Mi tűnt el? | a leltári számokat | `spring.ExceptBy(autumnIds, i => i.Id)` |
> | Mi új? | a leltári számokat, fordítva | `autumn.ExceptBy(springIds, i => i.Id)` |
> | Mi maradt meg? | a leltári számokat | `spring.IntersectBy(autumnIds, i => i.Id)` |
> | Mi maradt változatlan? | a teljes rekordot | `spring.Intersect(autumn)` |
> | Mi változott? | előbb a számot, utána a rekordot | a megmaradtak közül az, ami ősszel nem ugyanúgy szerepel: `kept.Except(autumn)` |

**Működés:**

1. Új projekt. Az `Item` rekord külön fájlba kerül, a mappa útvonala konstans.
2. Írj `static List<Item> Load(string path)` metódust: beolvas egy leltárfájlt (a fejlécet átugorja), és a tételek listáját adja vissza. Kétszer hívod meg.
3. Készítsd el a két leltár leltári számainak sorozatát (`springIds`, `autumnIds`). Írd ki a két darabszámot, és azt, hány különböző leltári szám van összesen (`Union`).
4. A hiányzó tételek: `ExceptBy`. Tedd listába, írd ki a darabszámot, utána a tételeket.
5. Az új tételek: ugyanez fordítva, leltári szám szerint rendezve.
6. A megmaradt tételek (`kept`), közülük a változatlanok és a megváltozottak a kapaszkodó szerint. A megváltozottak listájában a tavaszi adatok állnak; az őszit keresd meg hozzá: `autumn.First(i => i.Id == before.Id)` (13.2).
7. A termek: mindkét leltárból a különböző teremnevek, és a kettő szimmetrikus különbsége (15.2).
8. A változások fájlba: három `Select` készíti el a sorokat (`hiányzik,…`, `új,…`, `változott,…`), a `Concat` egymás után fűzi őket, és egy `StreamWriter` (9.6) kiírja az `inventory-changes.csv` fájlba.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A két darabszám és az unió | 24, 25 és 28 |
| Hiányzik | 3 tétel: E-1010, E-1021, E-1023 |
| Új | 4 tétel: E-1025, E-1026, E-1027, E-1028 |
| Megmaradt, változatlan, megváltozott | 21, 14 és 7 |
| Számvetés | 24 − 3 = 21 és 25 − 4 = 21: a megmaradt tételek száma mindkét leltárból kijön; 14 + 7 = 21 |
| A megváltozott tételek | négy másik terembe került (E-1016, E-1017, E-1018, E-1022), négynek az állapota változott (E-1003, E-1007, E-1012, E-1017); az E-1017 mindkét csoportban benne van |
| Csak az egyik leltárban szereplő terem | Raktár (kiürült) és Stúdió (új) |
| Az `inventory-changes.csv` | 14 sor: 3 `hiányzik`, 4 `új`, 7 `változott` |
| `spring.Except(autumn).Count()` | 10: a 3 hiányzó és a 7 megváltozott együtt; az adat szerinti különbség egyedül nem tudja szétválasztani a kettőt |
| Az `Item` rekord helyett ugyanilyen adatú osztályt használsz | `változatlan: 0, megváltozott: 21`: az osztály példányai nem adat szerint egyenlők |

**Továbbfejlesztési lehetőségek:**

- Írd ki külön a másik terembe került, és külön a megváltozott állapotú tételeket.
- Hány javítandó eszköz volt tavasszal, és hány ősszel? Melyeket javították meg (tavasszal `javítandó`, ősszel `jó`)?
- Melyik megnevezés szerepel csak az egyik leltárban?
- A program kérje be a két fájl nevét: így bármelyik két leltárt össze tudja hasonlítani.

> **Háttér: a `diff`, avagy mi változott?**
>
> Amit ebben a feladatban csináltál, azt a programozók naponta használják, csak szövegfájlokon: két változat közül mi tűnt el, mi új, mi maradt. A Git is ezt mutatja meg, amikor a *Git Changes* ablakban egy módosított fájlra kattintasz: a törölt sor piros, az új zöld.
>
> Az ős a Unix rendszer `diff` nevű programja (a *difference*, vagyis különbség szóból). Az 1970-es évek elején készült a Bell Labs kutatóintézetben, Douglas McIlroy és James Hunt munkájaként, és 1974-ben került a rendszerbe. A feladata nehezebb, mint a leltáré: a sorok sorrendje is számít, ezért nem elég halmazként kezelni őket. A „diff” szó azóta köznév lett: a fejlesztők így hívják két változat különbségét.

---

## Tétel, LINQ, SQL

| A kérdés | Tétel (ciklus) | LINQ | SQL |
|---|---|---|---|
| Mi van meg mindkettőben? | metszet: kiválogatás, a feltétel `Contains` a másik sorozaton (7.2) | `a.Intersect(b)` | `INTERSECT` |
| Mi van meg az elsőben, de a másodikban nem? | különbség: ugyanaz tagadott feltétellel (7.2) | `a.Except(b)` | `EXCEPT` |
| Mi van meg legalább az egyikben? | unió: az első másolata, utána ami még nincs benne (7.2) | `a.Union(b)` | `UNION` |
| A kettő egymás után, ismétlődésekkel | két ciklus egymás után | `a.Concat(b)` | `UNION ALL` |
| Mi van meg pontosan az egyikben? | a két különbség uniója | `a.Except(b).Union(b.Except(a))` | két `EXCEPT` eredménye `UNION` kapcsolattal |

Az SQL-ben a halmazművelet két teljes lekérdezés közé kerül:

```sql
SELECT performer FROM concerts WHERE day = '2026-07-17'
INTERSECT
SELECT performer FROM concerts WHERE day = '2026-07-18';
```

Az SQLite mind a négy szót ismeri; a MySQL az `INTERSECT` és az `EXCEPT` szót csak a 8.0.31-es változattól. A kulcs szerinti változatoknak (`DistinctBy`, `ExceptBy`) és a `Zip` metódusnak nincs ilyen egyszerű SQL megfelelője.

## Összefoglalás

- `a.Intersect(b)`: metszet; `a.Except(b)`: különbség, itt számít a sorrend; `a.Union(b)`: unió. Mindhárom új sorozatot ad, benne minden érték egyszer szerepel.
- Szimmetrikus különbség (ami pontosan az egyikben van): `a.Except(b).Union(b.Except(a))` vagy `a.Union(b).Except(a.Intersect(b))`.
- Ellenőrzés elemszámmal: az unió a két elemszám összege mínusz a metszet. Csak ismétlődés nélküli sorozatokra igaz.
- `HashSet<T>`: a halmaz mint típus. Minden érték egyszer szerepel, sorszámozás nincs; az `Add` megmondja, bekerült-e az elem. A saját halmazműveletei (`UnionWith`, `SymmetricExceptWith`) magát a halmazt módosítják.
- Objektumokon a sima halmazműveletek azt nézik, ugyanaz az objektum-e: egy lista két szűrésén ezért működnek, két külön beolvasott listán nem. Erre két megoldás van: kulcs szerinti változat (`DistinctBy`, `ExceptBy`, `IntersectBy`, `UnionBy`), vagy rekord, amely adat szerint egyenlő.
- `Concat`: egymás után fűz, ismétlődésekkel együtt. A `Concat` és utána a `Distinct` ugyanaz, mint az `Union`.
- `Zip`: az azonos sorszámú elemek párosítása; a rövidebb sorozat dönt. A szomszédos elemek párjai: `x.Zip(x.Skip(1))`.
- Mielőtt kódot írsz, rajzold le a köröket.

A fejezet mintái egy programban. Az első fele a 7.2 feladat két névsorával dolgozik: vesd össze az ott megírt három metódussal.

```csharp
#nullable disable
List<string> robotics = ["Anna", "Bence", "Csilla", "Dani", "Emese", "Feri", "Gréta"];
List<string> chess = ["Bence", "Hanna", "Dani", "Imre", "Gréta", "Janka"];

var both = robotics.Intersect(chess);                                        // metszet
Console.WriteLine($"Mindkettőre jár ({both.Count()}): {string.Join(", ", both)}");

var any = robotics.Union(chess);                                             // unió
Console.WriteLine($"Legalább az egyikre jár ({any.Count()}): {string.Join(", ", any)}");

var onlyRobotics = robotics.Except(chess);                                   // különbség
var onlyChess = chess.Except(robotics);                                      // a sorrend számít
Console.WriteLine($"Csak robotikára jár ({onlyRobotics.Count()}): {string.Join(", ", onlyRobotics)}");
Console.WriteLine($"Csak sakkra jár ({onlyChess.Count()}): {string.Join(", ", onlyChess)}");

var exactlyOne = onlyRobotics.Union(onlyChess);                              // szimmetrikus különbség
Console.WriteLine($"Pontosan az egyikre jár ({exactlyOne.Count()}): {string.Join(", ", exactlyOne)}");

Console.WriteLine($"Jelentkezések: {robotics.Concat(chess).Count()}");       // összefűzés: ismétlődésekkel

List<Member> members = [new("Anna", "9.a"), new("Bence", "9.b"), new("Csilla", "9.a"), new("Dani", "10.a")];
var onePerClass = members.DistinctBy(m => m.Class);                          // kulcsonként az első
Console.WriteLine($"Osztályonként egy: {string.Join(", ", onePerClass.Select(m => m.Name))}");

var notInChess = members.ExceptBy(chess, m => m.Name);                       // különbség kulcs szerint
Console.WriteLine($"Nem sakkozik: {string.Join(", ", notInChess.Select(m => $"{m.Name} ({m.Class})"))}");

Console.WriteLine(members.Contains(new Member("Dani", "10.a")));             // rekord: adat szerint egyenlő

string[] clubs = ["robotika", "sakk", "rajz"];
string[] days = ["hétfő", "szerda"];
var timetable = clubs.Zip(days, (club, day) => $"{club}: {day}");            // párosítás: a rövidebb dönt
Console.WriteLine(string.Join("; ", timetable));

record Member(string Name, string Class);        // a rövidség kedvéért itt egy fájlban
```

A kimenete:

```text
Mindkettőre jár (3): Bence, Dani, Gréta
Legalább az egyikre jár (10): Anna, Bence, Csilla, Dani, Emese, Feri, Gréta, Hanna, Imre, Janka
Csak robotikára jár (4): Anna, Csilla, Emese, Feri
Csak sakkra jár (3): Hanna, Imre, Janka
Pontosan az egyikre jár (7): Anna, Csilla, Emese, Feri, Hanna, Imre, Janka
Jelentkezések: 13
Osztályonként egy: Anna, Bence, Dani
Nem sakkozik: Anna (9.a), Csilla (9.a)
True
robotika: hétfő; sakk: szerda
```

## Mit ír ki?

Előbb gondold végig papíron, utána futtasd le.

**1.** Egyszerű tömbökön:

```csharp
int[] a = [1, 2, 3, 4, 5, 6];
int[] b = [4, 5, 6, 7, 8];
int[] c = [3, 3, 9, 4, 9];

Console.WriteLine($"A: {string.Join(" ", a.Intersect(b))}");
Console.WriteLine($"B: {string.Join(" ", a.Except(b))} | {string.Join(" ", b.Except(a))}");
Console.WriteLine($"C: {string.Join(" ", b.Union(a))}");
Console.WriteLine($"D: {a.Concat(b).Count()} {a.Union(b).Count()}");
Console.WriteLine($"E: {string.Join(" ", c.Distinct())}");
Console.WriteLine($"F: {string.Join(" ", c.Except(a))}");
Console.WriteLine($"G: {string.Join(" ", c.Intersect(a))}");
Console.WriteLine($"H: {string.Join(" ", a.Except(b).Union(b.Except(a)))}");
Console.WriteLine($"I: {string.Join(" ", a.Zip(b, (x, y) => x + y))}");
Console.WriteLine($"J: {a.Intersect(b).Intersect(c).Count()} {a.Except(a).Any()}");
```

**2.** Rekordok listáján. Ha a tíz sorral megvagy: melyik sorok eredménye változna, ha a `Pet` rekord helyett ugyanilyen adatú osztály lenne?

```csharp
List<Pet> shelter = [new("Bodri", "kutya"), new("Cirmi", "macska"), new("Morzsi", "kutya"), new("Füles", "nyúl")];
List<Pet> adopted = [new("Cirmi", "macska"), new("Bodri", "macska"), new("Pamacs", "nyúl")];
var adoptedNames = adopted.Select(p => p.Name);

Console.WriteLine($"A: {shelter.Intersect(adopted).Count()}");
Console.WriteLine($"B: {string.Join(", ", shelter.Select(p => p.Name).Intersect(adoptedNames))}");
Console.WriteLine($"C: {string.Join(", ", shelter.ExceptBy(adoptedNames, p => p.Name).Select(p => p.Name))}");
Console.WriteLine($"D: {shelter.Union(adopted).Count()}");
Console.WriteLine($"E: {shelter.UnionBy(adopted, p => p.Name).Count()}");
Console.WriteLine($"F: {string.Join(", ", shelter.DistinctBy(p => p.Kind).Select(p => p.Name))}");
Console.WriteLine($"G: {shelter.Concat(adopted).Select(p => p.Kind).Distinct().Count()}");
Console.WriteLine($"H: {string.Join(", ", shelter.Zip(adopted, (s, a) => $"{s.Name}-{a.Name}"))}");
Console.WriteLine($"I: {shelter.Contains(new Pet("Füles", "nyúl"))}");

record Pet(string Name, string Kind);
```

## Kapott program: jelenléti ív

A `ch15-attendance.cs` fájl a jegyzet `given-programs` mappájában van. Egy szakkör névsora és két alkalom jelenléti íve áll benne; az íveket abban a sorrendben vitték fel, ahogy az aláírások következtek. Készíts új projektet, a program szövegét másold a `Program.cs` fájlba, és futtasd le.

```csharp
#nullable disable
List<string> group =
    ["Antal Lili", "Bodó Máté", "Cseh Anna", "Dudás Bence", "Erdős Dóra", "Fodor Gergő", "Gál Hanna", "Halmai Zsolt"];
List<string> monday =
    ["Cseh Anna", "Antal Lili", "Gál Hanna", "Bodó Máté", "Halmai Zsolt", "Cseh Anna", "Vendég Viktor"];
List<string> tuesday =
    ["Dudás Bence", "Antal Lili", "Erdős Dóra", "Halmai Zsolt", "Cseh Anna", "Gál Hanna "];

Console.WriteLine($"Hétfő: {monday.Count} aláírás, {monday.Distinct().Count()} név");
Console.WriteLine($"Hétfőn hiányzott: {string.Join(", ", group.Except(monday))}");
Console.WriteLine($"Kedden hiányzott: {string.Join(", ", group.Except(tuesday))}");

var bothDays = monday.Intersect(tuesday);
Console.WriteLine($"Mindkét nap jelen volt: {string.Join(", ", bothDays)}");

var missedSomething = group.Except(bothDays);
Console.WriteLine($"Legalább egyszer hiányzott: {string.Join(", ", missedSomething)}");

var neverCame = group.Except(monday.Union(tuesday));
Console.WriteLine($"Egyszer sem volt jelen: {string.Join(", ", neverCame)}");

var strangers = monday.Union(tuesday).Except(group);
Console.WriteLine($"Nem a csoport tagja: {string.Join(", ", strangers)}");
```

**Előbb értsd meg:**

1. Hétfőn hét aláírás van, mégis csak hat név. Kié szerepel kétszer? A „Mindkét nap jelen volt” sorban `Distinct` hívás nélkül is csak egyszer látod: miért?
2. Gál Hanna kedden is aláírta az ívet, a program szerint mégis hiányzott, sőt a „Nem a csoport tagja” sorban is megjelenik. Keresd meg az okát az adatokban. (A képernyőn nem látszik.)
3. A „Legalább egyszer hiányzott” sor a névsorból azokat hagyja el, akik mindkét nap jelen voltak. Írd fel ugyanezt a két hiányzólistából kiindulva: melyik művelet kell hozzá?
4. Mit ad a `monday.Except(group)`, és mit a `group.Except(monday)`? Melyik melyik kérdésre válaszol?

**Módosítsd:**

1. Javítsd a 2. kérdés hibáját az adatok tisztításával: a jelenléti ívek minden nevéről vágd le a fölösleges szóközt (`Select`, `Trim`, `ToList`).
2. Minden névsort névsorban írj ki (`Order`).
3. Új sor: a hétfő és a kedd közül kik voltak jelen **pontosan az egyik** napon? Csak a csoport tagjai számítanak.
4. Vedd fel a szerdai ívet: `List<string> wednesday = ["Antal Lili", "Fodor Gergő", "Cseh Anna", "Erdős Dóra", "Bodó Máté"];`. Írd ki a szerdai hiányzókat; a „Mindkét nap jelen volt” sor helyett azt, ki volt jelen mindhárom nap; az „Egyszer sem volt jelen” sor is három napra vonatkozzon. Ha ilyen tag nincs, a program ezt írja ki: `Mindenki volt legalább egyszer.`
5. A program végén jelenjen meg a jelenléti táblázat: minden tag neve mellett naponként egy `X` (jelen volt) vagy `-` (hiányzott).

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Az eredeti program hiányzói | hétfőn Dudás Bence, Erdős Dóra, Fodor Gergő; kedden Bodó Máté, Fodor Gergő, Gál Hanna |
| Az eredeti program utolsó két sora | egyszer sem volt jelen: Fodor Gergő; nem a csoport tagja: Vendég Viktor, Gál Hanna |
| Az 1. módosítás után | kedden hiányzott: Bodó Máté, Fodor Gergő; nem a csoport tagja: Vendég Viktor |
| Pontosan az egyik napon | Bodó Máté, Dudás Bence, Erdős Dóra |
| Szerdán hiányzott | Dudás Bence, Gál Hanna, Halmai Zsolt |
| Mindhárom nap jelen volt | Antal Lili, Cseh Anna |
| Egyszer sem volt jelen, három napra | `Mindenki volt legalább egyszer.` |
| A táblázat első és negyedik sora | Antal Lili: `X X X`; Dudás Bence: `- X -` |

## Gyakorló feladatok

Az 1–5. feladat a `concerts.csv`, a 6–9. a korábbi fejezetek fájljaival dolgozik (az osztályokat és a beolvasást onnan veheted át). Mielőtt nekikezdesz, rajzold le a köröket.

1. **Két műfaj.** Mely országokból érkezett rock- és popelőadó is? Melyekből csak az egyik műfaj előadója?
2. **Délután és este.** Mely előadók léptek fel 20:00 előtt, és 20:00-kor vagy később is? Kik léptek fel csak este?
3. **Pontosan egy napon.** Mely előadók lépnek fel a három nap közül pontosan egyen? (Három „csak ezen a napon” névsor uniója; a buktatót a 15.2 feladat második továbbfejlesztése mutatja meg.)
4. **Két színpad.** Kérj be két színpadnevet. Írd ki a közös előadókat, a csak az elsőn és a csak a másodikon fellépőket, mindhárom csoportot létszámmal. Ha valamelyik színpad nem létezik, jelezd.
5. **Átfedések.** Vizsgáld végig a teljes műsort (mindhárom színpad, mindhárom nap), és listázd azokat a koncertpárokat, amelyek ugyanazon a színpadon egymásra csúsznak (15.4).
6. **Vonatok.** A `trains.csv` alapján: mely célállomásokra megy InterCity és gyorsvonat is? Mely célállomásokra indul vonat csak délelőtt, és melyekre csak délután?
7. **Bajnokság.** A `matches.csv` alapján: mely csapatok nyertek otthon is és idegenben is? Melyik csapat nem nyert otthon egyszer sem? (A csapatok névsora a hazai és a vendégcsapatok uniója.)
8. **Használt autók.** A `used-cars.csv` alapján: mely márkákból van dízel és benzines autó is a készletben? Melyekből csak benzines? Mely márkák kaphatók a szegedi és a győri telephely közül pontosan az egyiken?
9. **Kölcsönző.** A `rentals.csv` alapján: mely eszközöket adták ki szeptemberben és novemberben is? Melyeket adták ki októberben úgy, hogy szeptemberben még nem? Van-e olyan eszköz, amelyet mindhárom hónapban kiadtak?
10. **Keresd meg!** Nézd meg a Microsoft Learn oldalán a `HashSet<T>` típus `IsSubsetOf`, `Overlaps` és `SetEquals` metódusát: mit ad vissza mindegyik, és melyik hétköznapi kérdésnek felel meg? Próbáld ki őket a 15.2 feladat két halmazán. Keresd meg azt is, hogyan mondhatod meg az `Intersect` metódusnak, hogy ne különböztesse meg a kis- és nagybetűt (`StringComparer`).

> **Vizsgaszemmel.** A vizsgafeladatok a halmazműveleteket jellemzően nem nevezik meg, a kérdés mögött viszont ott lehetnek: „mely … szerepel mindkét listában?”, „melyik … hiányzik?”, „van-e olyan …, amely ilyen is, olyan is?”.
>
> - **Előbb a kulcs:** döntsd el, mi szerint azonos két elem (név, azonosító, rendszám), és `Select` hívással ezt emeld ki. Ha a két sorozat külön objektumokból áll (két fájlból, két beolvasásból), teljes objektumokon a sima `Intersect` üres, az `Except` teljes sorozatot ad, hibaüzenet nélkül.
> - **Az irány:** „az elsőben igen, a másodikban nem” nem ugyanaz, mint fordítva. A kész sort olvasd össze a feladat szövegével.
> - **Az ellenőrzés:** számold össze a darabszámokat (a két rész és a közös rész), ahogy a 15.1 feladat ellenőrző sora teszi. Ha nem jön ki, valamelyik névsorban ismétlődés van, vagy rossz irányba vontál ki.
>
> Ha a halmazművelet neve nem jut eszedbe, a `Where` és a `Contains` párosa is célhoz ér: `a.Where(x => b.Contains(x))` a közös elemeket, `a.Where(x => !b.Contains(x))` a csak az elsőben szereplőket adja (ismétlődésekkel együtt).

<!-- pdf-page-break -->

# 16 – LINQ: sorozatból csoportok (csoportosítás és szótár)

| | |
|---|---|
| **Témakör** | megszámlálás szótárral (ismétlés), `TryGetValue`; csoportosítás (`GroupBy`), a csoport kulcsa (`Key`) és elemei; összesítés csoportonként; csoportok rendezése és szűrése; névtelen típus (`new { … }`); számított és összetett kulcs; két fájl összekapcsolása (`ToDictionary`) |
| **Előfeltétel** | 14. fejezet: `Where`, `Select`, `OrderBy`, `Take`, `var`, `ToList`; 12. fejezet: `Count`, `Sum`, `Average`, `MaxBy`; 3.7 és 6.7 feladat: szótár, megszámlálás szótárral; 09. fejezet: fájlba írás |
| **Törzsfeladatok** | 16.1, 16.2, 16.3, 16.4, 16.5, 16.8 |
| **Becsült idő** | kb. 14 tanóra |
| **Forrás** | a 16.8 feladat Molnár Judit Zita feladata alapján készült |

Eddig egy-egy kategóriára kérdeztél rá: „hány jazzkoncert volt?”. Ha mind a hat műfajra kíváncsi vagy, hat `Count` hívást írhatnál, de ehhez előre tudnod kellene, milyen műfajok vannak, és ha jövőre hetedik is lesz, a programot át kellene írni. A **csoportosítás** ezt oldja meg: a program maga deríti ki, milyen kategóriák vannak, és mindegyikre elvégzi ugyanazt a számítást.

A kérdésben erről a **-nként** végződésről ismered fel: műfaj**onként**, nap**onként**, színpad**onként**, csapat**onként**. Ha ilyet látsz, csoportosítás kell.

Ez a LINQ legnehezebb része, mert két szinten kell gondolkodnod: a csoportok sorozata a külső szint, egy-egy csoport elemei a belső. Ezért a fejezet lassan halad: előbb a 6.7 feladatból ismert módon, szótárral számolsz, hogy lásd, mi történik; utána jön a `GroupBy`, amely ugyanezt egy lépésben adja.

A fejezet a 14. fejezet `concerts.csv` fájljával és `Concert` osztályával dolgozik.

**Olvasnivaló a fejezethez** (csharptutorial.hu, *Helló C#! Helló Világ!*): [Asszociatív tömb (Dictionary)](https://csharptutorial.hu/docs/hellovilag-hellocsharp/6-adatstrukturak/asszociativ-tomb-dictionary/), [LINQ join, csoportosítás](https://csharptutorial.hu/docs/hellovilag-hellocsharp/8-nyelvi-szolgaltatasok/linq-join-csoportositas/), [Elemek előfordulásainak megszámolása](https://csharptutorial.hu/docs/hellovilag-hellocsharp/7-algoritmusok/elemek-elofordulasainak-megszamolasa/).

---

## 16.1 Műfajok számlálása szótárral

**Cél:** hány koncert volt az egyes műfajokban? A program nem tudja előre, milyen műfajok vannak: menet közben deríti ki, és mindegyikhez számlálót vezet. Utána a felhasználó rákérdezhet egy műfajra.

**Minta kimenet:**

```text
Műfajok száma: 6
Koncertek műfajonként:
  népzene: 5
  pop: 13
  elektronikus: 10
  rock: 9
  jazz: 5
  hiphop: 3
Melyik műfaj érdekel? «jazz»
5 jazz koncert volt.
```

> **Kapaszkodó: megszámlálás szótárral (ismétlés)**
>
> A szótárat a 3.7, a szótáras megszámlálást a 6.7 feladatban ismerted meg. Most a kulcs a műfaj, az érték a darabszám. A minta kétágú, mert nem létező kulcs értékét növelni nem lehet:
>
> ```csharp
> Dictionary<string, int> counts = [];     // a kulcs szöveg (a műfaj), az érték egész (a darabszám)
> foreach (Concert concert in concerts)
> {
>     if (counts.ContainsKey(concert.Genre))
>     {
>         counts[concert.Genre]++;         // volt már ilyen műfaj: eggyel több
>     }
>     else
>     {
>         counts[concert.Genre] = 1;       // új műfaj: ez az első koncertje
>     }
> }
> ```
>
> - A `counts.Count` a **különböző** műfajok száma, nem a koncerteké.
> - Bejárás: `foreach (KeyValuePair<string, int> pair in counts)`; a pár két része a `pair.Key` és a `pair.Value`.
> - A `counts.Keys` a kulcsok, a `counts.Values` az értékek sorozata. Mindkettőre működik, amit a LINQ-ról eddig tanultál: a `counts.Values.Sum()` az összes koncert száma.

> **Új elem: kérdezés és olvasás egy lépésben (`TryGetValue`)**
>
> Nem létező kulcs olvasása leállítja a programot (`KeyNotFoundException`). Ezért eddig előbb rákérdeztél a kulcsra (`ContainsKey`), és csak utána olvastál. A `TryGetValue` a kettőt egy lépésben végzi el. A `TryParse` (1.6) rokona: igazat ad, ha a kulcs megvan, és az értéket az `out` változóba teszi.
>
> ```csharp
> if (counts.TryGetValue(genre, out int count))
> {
>     Console.WriteLine($"{count} {genre} koncert volt.");
> }
> else
> {
>     Console.WriteLine("Ilyen műfaj nem volt a fesztiválon.");
> }
> ```
>
> Ha a kulcs nincs meg, a `count` értéke 0 lesz, de ez nem darabszám: a hamis eredmény azt jelzi, hogy nincs mit kiolvasni. A szótár közben nem változik, a hiányzó kulcs nem kerül bele.
>
> *Más nyelvben:* a hiányzó kulcs olvasása a Pythonban is hiba (`KeyError`). A JavaScript objektuma ilyenkor `undefined` értéket ad, a `counts["pop"]++` pedig hiba nélkül `NaN` értéket tesz a kulcs alá: ott a rossz számlálás csendben marad.
>
> Bővebben: [Dictionary](https://learn.microsoft.com/dotnet/api/system.collections.generic.dictionary-2), [Asszociatív tömb (Dictionary)](https://csharptutorial.hu/docs/hellovilag-hellocsharp/6-adatstrukturak/asszociativ-tomb-dictionary/)

**Működés:**

1. Új projekt a `Concert` osztállyal és a beolvasással.
2. Hozz létre egy `Dictionary<string, int>` szótárat, és a kétágú mintával számold meg, melyik műfajban hány koncert volt.
3. Írd ki a műfajok számát (a szótár `Count` tulajdonsága), majd a párokat.
4. Kérj be egy műfajt. Ha van ilyen, írd ki a koncertek számát; ha nincs: `Ilyen műfaj nem volt a fesztiválon.` Használd a `TryGetValue` metódust.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A hat darabszám összege (`counts.Values.Sum()`) | 45, az összes koncert |
| A műfajok sorrendje | ahogy a fájlban először előfordulnak: népzene, pop, elektronikus, … (a szótár ezt nem ígéri, 3.7; a következő feladat `GroupBy` metódusa igen) |
| `jazz` | `5 jazz koncert volt.` |
| `metál` | `Ilyen műfaj nem volt a fesztiválon.` |
| `Jazz` (nagy kezdőbetűvel) | `Ilyen műfaj nem volt…`: a kulcs betűre pontos |
| A számlálásból kihagyod az `else` ágat és a `ContainsKey` vizsgálatot (csak `counts[concert.Genre]++;`) | `KeyNotFoundException` már az első koncertnél |
| `Console.WriteLine(counts["metál"]);` | `KeyNotFoundException: The given key 'metál' was not present in the dictionary.` |

**Továbbfejlesztési lehetőségek:**

- Írd ki a párokat darabszám szerint csökkenő sorrendben: `counts.OrderByDescending(pair => pair.Value)`.
- Készíts másik szótárat, amely műfajonként a nézők **összegét** tárolja.
- Számold meg szótárral, hány koncert volt az egyes színpadokon és az egyes napokon (a nap kulcsa `DateTime`).
- Megszámlálás elágazás nélkül: a ciklus magja `counts.TryGetValue(concert.Genre, out int n);`, utána `counts[concert.Genre] = n + 1;`. Miért működik új műfajnál is? Mennyi az `n`, ha a kulcs még nincs meg?

---

## 16.2 Csoportok

**Cél:** ugyanaz a kérdés, mint az előbb, de most a LINQ csoportosít: koncertek száma műfajonként, színpadonként, országonként. A külföldi országoknál a program a fellépéseket is felsorolja.

**Minta kimenet:**

```text
Koncertek műfajonként:
  népzene: 5
  pop: 13
  elektronikus: 10
  rock: 9
  jazz: 5
  hiphop: 3
Koncertek színpadonként, ábécérendben:
  Akusztik sátor: 15
  Nagyszínpad: 15
  Tóparti színpad: 15
Előadók országonként:
  HU: 33 fellépés
  DE: 4 fellépés
      07. 19. Kaltwasser
      07. 19. Static Garden
      07. 17. Static Garden
      07. 18. Kaltwasser
  ES: 3 fellépés
      ...
```

> **Új elem: csoportosítás (`GroupBy`)**
>
> ```csharp
> var byGenre = concerts.GroupBy(c => c.Genre);
> ```
>
> A lambda azt mondja meg, **mi szerint** csoportosítasz: ez a csoport **kulcsa**. A `GroupBy` végigmegy a koncerteken, és az azonos kulcsúakat egy csoportba teszi. Az eredmény **csoportok sorozata**: a teljes listán hat csoport, mert hatféle műfaj van. Az ábra a lista első nyolc koncertjén mutatja meg, mi történik:
>
> ![A GroupBy a kulcsuk szerint csoportokba rendezi az elemeket. Bal oldalon nyolc koncert a fájl sorrendjében, jobb oldalon ugyanezek műfaj szerint öt csoportban; minden csoportnak kulcsa és elemei vannak.](img/fig-16-groupby.svg)
>
> Egy csoportnak két oldala van:
>
> - van **kulcsa**: `group.Key` (itt a műfaj neve);
> - és ő maga egy **sorozat**: a csoportba került koncertek. Mindent meg lehet vele tenni, amit eddig a `concerts` listával: `group.Count()`, `group.Sum(…)`, `group.Where(…)`, bejárás `foreach` ciklussal.
>
> ```csharp
> foreach (var group in byGenre)                       // külső szint: a csoportok
> {
>     Console.WriteLine($"{group.Key}: {group.Count()}");
>     foreach (Concert concert in group)               // belső szint: egy csoport koncertjei
>     {
>         Console.WriteLine($"    {concert.Performer}");
>     }
> }
> ```
>
> A csoportok abban a sorrendben követik egymást, ahogy a kulcsuk először előfordult; a csoporton belül az elemek az eredeti sorrendben maradnak. Ha más sorrend kell, a csoportokat is rendezheted: `concerts.GroupBy(c => c.Stage).OrderBy(g => g.Key)`. Itt a lambda paramétere már nem koncert, hanem **csoport**, ezért a neve `g`.
>
> A `group.Count()` metódus, zárójellel: a csoport sorozat, nem lista, `Count` tulajdonsága nincs.
>
> Bővebben: [Enumerable.GroupBy](https://learn.microsoft.com/dotnet/api/system.linq.enumerable.groupby), [csoportosítás](https://learn.microsoft.com/dotnet/csharp/linq/standard-query-operators/grouping-data), [LINQ join, csoportosítás](https://csharptutorial.hu/docs/hellovilag-hellocsharp/8-nyelvi-szolgaltatasok/linq-join-csoportositas/)

**Működés:**

1. Új projekt, a szokásos kezdéssel.
2. Csoportosítsd a koncerteket műfaj szerint, és írd ki csoportonként a kulcsot és az elemszámot.
3. Csoportosítsd színpad szerint; a csoportokat a kulcsuk szerint rendezd ábécérendbe.
4. Csoportosítsd ország szerint; a csoportokat az elemszámuk szerint csökkenő sorrendbe rendezd. A **nem** magyar csoportoknál a fellépéseket is sorold fel (nap és előadó): ehhez a belső ciklus kell.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Az első lista | ugyanaz a hat sor, mint a 16.1 feladatban, a szótárral |
| A színpadok | három csoport, mindegyikben 15 koncert |
| Az országok | HU 33, DE 4, ES 3, IT 3, UK 2 (összesen 45) |
| A DE csoport elemei | négy fellépés, a fájl sorrendjében |
| `Console.WriteLine(group);` a ciklusban | a típus nevét írja ki (`System.Linq.Grouping…`): a kulcsot és az elemeket külön kell kiírni |
| `concerts.GroupBy(c => c.Genre).Count()` | 6: a csoportok száma, nem a koncerteké |

**Továbbfejlesztési lehetőségek:**

- Csoportosítsd a koncerteket nap szerint, és minden nap alatt sorold fel az előadókat időrendben (`group.OrderBy(c => c.Start)`).
- Írd ki műfajonként az előadók nevét egy sorban, ismétlődés nélkül (`group.Select(…).Distinct()`, `string.Join`).
- Ha csak darabszám kell, a .NET újabb változataiban a `CountBy` is használható: `concerts.CountBy(c => c.Genre)` kulcs–darabszám párokat ad. Próbáld ki.

> **Háttér: negyven számláló**
>
> A csoportonkénti megszámlálás régebbi, mint a számítógép. Az Egyesült Államok 1880-as népszámlálásának feldolgozása nyolc évig tartott. A következőhöz, 1890-re Herman Hollerith (7.3 feladat) gépet épített. Az adatok lyukkártyára kerültek; egy-egy lyuk egy tulajdonságot jelölt (nem, életkor, állampolgárság). Ahol a gép tűje lyukat talált, áramkör záródott, és a hozzá tartozó számláló eggyel előrelépett. Negyven számlálója volt: ugyanazt tette, amit a 16.1 feladat szótára, kulcsonként egy számlálóval. A gép mellett rekeszes láda állt, abba kerültek a kártyák a tulajdonságaik szerint szétválogatva: ez a `GroupBy`.
>
> Az eredmény hónapokkal a határidő előtt elkészült. Hollerith 1896-ban céget alapított a gépeire; ebből lett több cég egyesülése után, 1924-től, az IBM.

---

## 16.3 Összesítés csoportonként

**Cél:** a szervezők zárójelentése: színpadonként a koncertek száma, az összes és az átlagos nézőszám és a leghosszabb koncert; a műfajok az átlagos közönségük szerint rangsorolva; a legtöbb nézőt vonzó műfaj; naponként a legnagyobb koncert és a zenével töltött idő.

**Minta kimenet:**

```text
1. Színpadok:
   Akusztik sátor   15 koncert    6 674 néző, átlag     445, leghosszabb: 90 perc
   Nagyszínpad      15 koncert  125 868 néző, átlag   8 391, leghosszabb: 105 perc
   Tóparti színpad  15 koncert   38 324 néző, átlag   2 555, leghosszabb: 90 perc
2. Műfajok az átlagos közönség szerint:
   elektronikus   5 926 fő
   rock           5 587 fő
   hiphop         5 097 fő
   pop            3 087 fő
   jazz             739 fő
   népzene          441 fő
3. A legtöbb nézőt vonzó műfaj: elektronikus (59 261 fő)
4. A nap legnagyobb koncertje:
   07. 17. (péntek): Villanyfény, 11 996 fő
   07. 18. (szombat): Éjjeli Őrjárat, 11 270 fő
   07. 19. (vasárnap): Static Garden, 10 170 fő
5. Zenével töltött idő naponta:
   07. 17.: 17 óra 35 perc
   07. 18.: 16 óra 40 perc
   07. 19.: 15 óra 55 perc
```

> **Új elem: a csoport is sorozat**
>
> Minden, amit a 12. fejezetben a teljes listára megtanultál, egy csoportra is működik:
>
> ```csharp
> foreach (var g in concerts.GroupBy(c => c.Stage))
> {
>     int total = g.Sum(c => c.Audience);            // a csoport nézőinek összege
>     double average = g.Average(c => c.Audience);   // a csoport átlaga
>     Concert best = g.MaxBy(c => c.Audience);       // a csoport legnagyobb koncertje
> }
> ```
>
> Figyeld a két szintet: a `g` a **csoport**, a `c` a csoport **egy koncertje**.
>
> A csoportok sorozatára pedig az működik, amit a 12–14. fejezetben a koncertek sorozatára használtál, csak a lambda paramétere csoport:
>
> | Mit szeretnél? | Hogyan? |
> |---|---|
> | a csoportok rendezése egy összesített érték szerint | `.OrderByDescending(g => g.Average(c => c.Audience))` |
> | a „legnagyobb” csoport | `.MaxBy(g => g.Sum(c => c.Audience))` |
> | a csoportok száma | `.Count()` |
>
> A `MaxBy` eredménye itt egy **csoport**: van `Key` tulajdonsága, és tovább összesíthető.
>
> ```csharp
> var popular = concerts.GroupBy(c => c.Genre).MaxBy(g => g.Sum(c => c.Audience));
> Console.WriteLine($"{popular.Key}: {popular.Sum(c => c.Audience)} fő");
> ```
>
> Üres csoport nincs: egy csoport attól jön létre, hogy legalább egy elem tartozik a kulcsához. A csoporton belül ezért az `Average` és a `Max` biztonságos.

**Működés:**

1. Új projekt, a szokásos kezdéssel.
2. Színpadonként (névsorban) írd ki a koncertek számát, az összes nézőt, az átlagos nézőszámot egészre kerekítve és a leghosszabb koncert hosszát.
3. Írd ki a műfajokat az átlagos nézőszámuk szerint csökkenő sorrendben.
4. Írd ki, melyik műfaj vonzotta **összesen** a legtöbb nézőt, és mennyit.
5. Naponként (időrendben) írd ki a legnagyobb közönségű koncert előadóját és nézőszámát. A nap neve is szerepeljen: `{g.Key:MM. dd. (dddd)}`.
6. Naponként írd ki, összesen mennyi ideig szólt a zene (órában és percben).

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A három színpad nézőinek összege | 6 674 + 125 868 + 38 324 = 170 866, ugyanannyi, mint `concerts.Sum(c => c.Audience)` |
| A legnagyobb átlagú műfaj és a legtöbb nézőt vonzó műfaj | most mindkettő az elektronikus; a kettő nem mindig esik egybe (a popnak 13 koncertje volt, de kisebb átlaggal) |
| A műfajok átlagainak átlaga és az összes koncert átlaga | 3 479, illetve 3 797: nem ugyanaz, mert a műfajoknak nem ugyanannyi koncertjük volt |
| A nap legnagyobb koncertje | Villanyfény, Éjjeli Őrjárat, Static Garden |
| A napok rendezés (`OrderBy(g => g.Key)`) nélkül | szombat, vasárnap, péntek: a fájl első sora szombati |
| Zenével töltött idő | 17 óra 35 perc, 16 óra 40 perc, 15 óra 55 perc |

**Továbbfejlesztési lehetőségek:**

- Írd ki országonként az előadók (nem a fellépések!) számát.
- Melyik napon volt a legnagyobb az átlagos közönség az Akusztik sátorban?
- Írd ki színpadonként a legkorábbi kezdést és a legkésőbbi befejezést.

---

## 16.4 Csoportok szűrése

**Cél:** szűrni kétféleképpen lehet: a csoportosítás **előtt** az elemeket, vagy a csoportosítás **után** a csoportokat. A program hat kérdésen mutatja meg a különbséget.

**Minta kimenet:**

```text
1. Műfajok száma: 6
2. Műfajok legalább 6 koncerttel:
   pop: 13
   elektronikus: 10
   rock: 9
3. A Nagyszínpad koncertjei műfajonként:
   elektronikus: 7
   hiphop: 1
   pop: 3
   rock: 4
4. Többször fellépő előadók (17):
   Los Girasoles: 3 fellépés
   Mákvirág: 3 fellépés
   Árnyékbokszoló: 2 fellépés
   ...
5. Pontosan egyszer lépett fel: 9 előadó
6. Műfajok, amelyeknek az esti (20:00 utáni) koncertjeire összesen több mint 20 000 néző jutott:
   pop: 32 821 fő, 6 koncert
   elektronikus: 27 953 fő, 4 koncert
   rock: 22 030 fő, 4 koncert
```

> **Új elem: szűrés a csoportosítás előtt és után**
>
> A `Where` helye dönti el, mit szűr:
>
> ```csharp
> concerts
>     .Where(c => c.Stage == "Nagyszínpad")     // ELŐTTE: mely koncertek kerüljenek csoportba
>     .GroupBy(c => c.Genre)
>     .Where(g => g.Count() >= 3)               // UTÁNA: mely csoportok maradjanak
> ```
>
> | A `Where` helye | Mit szűr? | A lambda paramétere | Példa kérdés |
> |---|---|---|---|
> | a `GroupBy` előtt | elemeket | koncert (`c`) | „A **Nagyszínpadon** műfajonként hány koncert volt?” |
> | a `GroupBy` után | csoportokat | csoport (`g`) | „Mely műfajokban volt **legalább 6** koncert?” |
>
> A második fajta feltétel mindig egy **összesített** értékre vonatkozik (`g.Count()`, `g.Sum(…)`, `g.Average(…)`): ilyet a csoportosítás előtt még nem lehet kérdezni, mert az egyes koncertek nem tudják, hányan vannak a csoportjukban.
>
> Az SQL-ben ugyanez a kettő: az első a `WHERE`, a második a `HAVING`.
>
> A „hány olyan csoport van, amely…” kérdésre a csoportok sorozatán hívott `Count` felel, feltétellel: `concerts.GroupBy(c => c.Performer).Count(g => g.Count() == 1)`. A külső `Count` csoportokat számol, a belső egy csoport elemeit.

**Működés:**

1. Új projekt, a szokásos kezdéssel.
2. Válaszolj a hat kérdésre; a számozás a minta kimenetét követi:
   - **1.** Hány műfaj van?
   - **2.** Mely műfajokban volt legalább 6 koncert? Darabszám szerint csökkenő sorrendben.
   - **3.** A Nagyszínpadon műfajonként hány koncert volt? A műfajok névsorban.
   - **4.** Kik léptek fel többször? A fellépések száma szerint csökkenő, azon belül névsorban; a fejlécben az ilyen előadók száma.
   - **5.** Hány előadó lépett fel pontosan egyszer?
   - **6.** A 20:00-kor vagy később kezdődő koncerteket nézve: mely műfajokra jutott összesen több mint 20 000 néző? Írd ki a nézők és a koncertek számát.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| 2. kérdés | pop 13, elektronikus 10, rock 9 |
| 3. kérdés | négy műfaj; jazz és népzene a Nagyszínpadon nem volt, ezért ilyen csoport **nincs** (nem 0-val szerepel) |
| 4. és 5. kérdés együtt | 17 + 9 = 26, az összes előadó (14.3 feladat) |
| 6. kérdés | pop 32 821 fő (6 koncert), elektronikus 27 953 fő (4), rock 22 030 fő (4) |
| A 6. kérdésből kihagyod az első `Where` hívást | más számok: a napközbeni koncertek is beleszámítanak |
| A 2. kérdésben `Where(g => g.Count >= 6)` zárójel nélkül | fordítási hiba: a csoportnak nincs `Count` tulajdonsága, csak `Count()` metódusa |

**Továbbfejlesztési lehetőségek:**

- Mely előadók léptek fel legalább két **különböző** színpadon? (`g.Select(c => c.Stage).Distinct().Count()`)
- Mely napokon volt 55 000-nél több néző összesen?
- Mely országokból érkezett egynél több előadó?

---

## 16.5 Minden egyben

**Cél:** a fesztivál honlapjára műfajonként egy-egy „kártya” készül: a koncertek száma, az előadók névsora, az átlagos közönség és a legnagyobb koncert. A műfajok a koncertek száma szerint csökkenő sorrendben állnak.

**Minta kimenet:**

```text
A fesztivál műfajai:
pop (13 koncert)
    előadók: Kék Bolygó, Los Girasoles, Mákvirág, Ötödik Évszak, Piccola Luna, Velvet Harbour, Zápor
    átlagos közönség: 3 087 fő
    a legnagyobb koncert: Kék Bolygó, 07. 17., 10 751 fő
elektronikus (10 koncert)
    előadók: DJ Tücsök, Kaltwasser, Neon Liget, Static Garden, Villanyfény
    átlagos közönség: 5 926 fő
    a legnagyobb koncert: Villanyfény, 07. 17., 11 996 fő
...
```

> **Új elem: névtelen típus (`new { … }`)**
>
> Az előző feladatokban az összesítéseket a `foreach` ciklusban, kiírás közben számoltad ki. Ha egy csoportról több adat is kell, és ezek szerint rendezni is szeretnél, érdemes a csoportokat előbb **átalakítani** olyan objektumokká, amelyek pontosan a kellő adatokat tartalmazzák. Ehhez nem kell osztályt írnod: a `Select` lambdájában helyben felsorolod a tulajdonságokat. Ez a **névtelen típus** (anonymous type).
>
> ```csharp
> var stats = concerts
>     .GroupBy(c => c.Genre)
>     .Select(g => new
>     {
>         Genre = g.Key,
>         Count = g.Count(),
>         AverageAudience = g.Average(c => c.Audience),
>         Best = g.MaxBy(c => c.Audience),
>     })
>     .OrderByDescending(s => s.Count)
>     .ThenBy(s => s.Genre);
>
> foreach (var s in stats)
> {
>     Console.WriteLine($"{s.Genre}: {s.Count} koncert, a legnagyobb: {s.Best.Performer}");
> }
> ```
>
> - A `new { … }` után nincs típusnév. A tulajdonságok nevét te adod, a típusukat a fordító állapítja meg.
> - Névtelen típusú értéket csak `var` változóban lehet tartani; a `foreach` ciklusváltozója is `var`.
> - A tulajdonságai csak olvashatók.
> - A `Select` után a sorozat elemei már nem csoportok: `s.Key` nincs, helyette `s.Genre` van. A rendezés ezért az új tulajdonságnevekkel történik.
>
> Ez a minta (csoportosítás, átalakítás, rendezés) a „mindent egyben” lekérdezés: a vizsgaszintű feladatok legnehezebb kérdései rendszerint ilyenek. Ha az eredményt a programban távolabb is használnád, vagy metódusból adnád vissza, írj hozzá rendes osztályt.
>
> Bővebben: [névtelen típusok](https://learn.microsoft.com/dotnet/csharp/fundamentals/types/anonymous-types)

**Működés:**

1. Új projekt, a szokásos kezdéssel.
2. Csoportosítsd a koncerteket műfaj szerint, és minden csoportból készíts névtelen típusú objektumot a következő tulajdonságokkal: a műfaj neve; a koncertek száma; az előadók neve egyetlen szövegben, névsorban, ismétlődés nélkül (`string.Join`); az átlagos nézőszám; a legnagyobb közönségű koncert (maga a `Concert` objektum).
3. Rendezd az eredményt a koncertek száma szerint csökkenő, azon belül a műfaj neve szerint növekvő sorrendbe.
4. Írd ki a kártyákat a minta szerint.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A műfajok sorrendje | pop (13), elektronikus (10), rock (9), jazz (5), népzene (5), hiphop (3) |
| A jazz és a népzene sorrendje | mindkettő 5 koncert; a névsor dönt (`ThenBy`), a jazz áll elöl |
| A hiphop kártyája | előadók: Árnyékbokszoló, Kontraszt; átlag 5 097 fő; a legnagyobb: Árnyékbokszoló, 07. 18., 8 802 fő |
| `Console.WriteLine(stats.First());` | a névtelen típus kiírja magát: `{ Genre = pop, Count = 13, … }` (hibakereséshez hasznos). A `Best` után a koncert `ToString` szövege áll; ha a `Concert` osztálynak nincs saját `ToString` metódusa (8.2), csak a `Concert` szó |
| A cikluson belül `s.Count = 0;` | fordítási hiba: a névtelen típus tulajdonságai csak olvashatók |
| A rendezésben `s.Key` | fordítási hiba: a `Select` után már nincs `Key`, csak az általad adott nevek |

**Továbbfejlesztési lehetőségek:**

- Bővítsd a kártyát: a műfaj összes műsorideje órában és percben; hány különböző színpadon szólt.
- Készítsd el ugyanezt színpadonként, és mentsd fájlba (`stage-cards.txt`).
- Írd át úgy, hogy névtelen típus helyett saját `GenreStats` osztályt használsz. Melyik változat mikor előnyösebb?

> **Háttér: ugyanez a táblázatkezelőben**
>
> Amit ebben a feladatban írtál (csoportosítás, csoportonként darabszám és átlag, a végén rendezés), azt a táblázatkezelők **kimutatás** (pivot table) néven ismerik: megvan az Excelben, a LibreOffice Calcban és a Google Táblázatokban is. Ott egérrel húzod a helyére, mi legyen a csoport kulcsa, és mit kell összesíteni.
>
> A mintát a Lotus cég 1991-ben megjelent Improv nevű programja adta. Tervezője, Pito Salas azt vette észre, hogy a táblázatok adataiban minták ismétlődnek, és olyan eszközt akart, amely ezeket láthatóvá teszi. Az Excelbe 1994-ben került be, PivotTable néven.
>
> Ha bizonytalan vagy egy csoportosító lekérdezés eredményében, így ellenőrizheted: nyisd meg a CSV-fájlt táblázatkezelőben, és készíts belőle kimutatást.

---

## 16.6 Számított kulcs

**Cél:** a kulcs nem csak egy tulajdonság lehet, hanem bármi, ami egy elemből kiszámolható. A program öt ilyen csoportosítást készít: kezdési óra szerint; hazai és külföldi; a közönség mérete szerinti három sáv; nap **és** színpad szerint; az előadók kezdőbetűje szerint.

**Minta kimenet:**

```text
1. Hány koncert kezdődik az egyes órákban?
   15 óra:  3 ###
   16 óra:  6 ######
   17 óra:  9 #########
   18 óra:  6 ######
   19 óra:  3 ###
   20 óra:  9 #########
   21 óra:  3 ###
   22 óra:  3 ###
   23 óra:  3 ###
2. Hazai és külföldi fellépések:
   hazai: 33 fellépés, átlagosan 4 090 néző
   külföldi: 12 fellépés, átlagosan 2 990 néző
3. A koncertek mérete:
   kicsi (1000 fő alatt): 15
   közepes (1000–4999 fő): 16
   nagy (legalább 5000 fő): 14
4. Naponta és színpadonként:
   07. 17. Akusztik sátor    2 300 néző
   07. 17. Nagyszínpad      43 100 néző
   07. 17. Tóparti színpad  13 074 néző
   07. 18. Akusztik sátor    2 045 néző
   ...
5. Az előadók kezdőbetűi:
   K: Kaltwasser, Kék Bolygó, Kontraszt
   H: Hajnali Járat, Holdvilág Kvartett
   M: Mákvirág, Mare Blu
```

> **Új elem: számított és összetett kulcs**
>
> A `GroupBy` lambdája bármilyen kifejezés lehet. A kulcs típusa az lesz, amit a kifejezés ad:
>
> | Kulcs | A `Key` típusa | Hány csoport lesz? |
> |---|---|---|
> | `c => c.Start.Hour` | `int` | ahány különböző óra |
> | `c => c.Country == "HU"` | `bool` | legfeljebb kettő: `true` és `false` |
> | `c => c.Performer[0]` | `char` | ahány különböző kezdőbetű |
> | `c => c.Day.DayOfWeek` | `DayOfWeek` | ahány különböző nap |
>
> Sávok: ha számértékeket sávokba sorolnál, a kulcsot `switch` kifejezés (2.1) adhatja:
>
> ```csharp
> var bySize = concerts.GroupBy(c => c.Audience switch
> {
>     < 1000 => "kicsi",
>     < 5000 => "közepes",
>     _ => "nagy",
> });
> ```
>
> Két szempont egyszerre: a „naponta és színpadonként” azt jelenti: egy csoportba azok kerülnek, amelyeknek a napja **és** a színpada is egyezik. A kulcs ilyenkor névtelen típus, két tulajdonsággal:
>
> ```csharp
> var byDayAndStage = concerts.GroupBy(c => new { c.Day, c.Stage });
> foreach (var g in byDayAndStage)
> {
>     Console.WriteLine($"{g.Key.Day:MM. dd.} {g.Key.Stage}: {g.Sum(c => c.Audience)}");
> }
> ```
>
> A `new { c.Day, c.Stage }` rövid írásmód: a tulajdonságok neve ugyanaz lesz, mint az eredetié (`Day`, `Stage`). A kulcs részeit így éred el: `g.Key.Day`, `g.Key.Stage`.

**Működés:**

1. Új projekt, a szokásos kezdéssel. A következő öt lépés a minta öt kérdése, ugyanabban a sorrendben.
2. Csoportosíts a kezdés órája szerint; órák szerint növekvő sorrendben írd ki a darabszámot és ugyanannyi `#` jelet (`new string('#', darab)`).
3. Csoportosíts aszerint, hogy az előadó magyar-e; írd ki a fellépések számát és az átlagos nézőszámot. A `true` és a `false` helyett `hazai` és `külföldi` álljon.
4. Sorold a koncerteket három sávba a nézőszám alapján (1000 alatt; 1000–4999; legalább 5000), és írd ki sávonként a darabszámot, a kis koncertektől a nagyok felé. A sávokat a tartalmuk szerint rendezd, például a legkisebb nézőszámuk szerint: `OrderBy(g => g.Min(c => c.Audience))`.
5. Csoportosíts nap és színpad szerint; nap, azon belül színpad szerint rendezve írd ki az összes nézőt.
6. Az előadókat (mindegyiket egyszer!) csoportosítsd a nevük kezdőbetűje szerint, és írd ki a három leggyakoribb kezdőbetűt a hozzájuk tartozó nevekkel.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| 1. kérdés | kilenc sor 15 órától 23 óráig; a legtöbb koncert 17 és 20 órakor kezdődik (9–9) |
| 2. kérdés | hazai 33, külföldi 12; a `g.Key` itt `bool` |
| 3. kérdés | 15 + 16 + 14 = 45 |
| 3. kérdés rendezés nélkül | kicsi, nagy, közepes: a csoportok az első előfordulás sorrendjében állnak. A kulcs szerinti rendezés itt jó sorrendet adna, de csak azért, mert a három szó ábécérendje véletlenül ugyanez |
| 4. kérdés | kilenc csoport (3 nap × 3 színpad) |
| 4. kérdés: a 07. 18-i Nagyszínpad | 43 952 néző, a legnagyobb a kilenc közül |
| 5. kérdés | K (3 előadó), H (2), M (2); a kétnevesek között az ábécérend dönt |
| Az 5. kérdésből kihagyod a `Distinct` hívást | a többször fellépő előadók többször számítanak: a sorrend H, K, M lesz, mindhárom 4 fellépéssel, és a nevek ismétlődnek |

**Továbbfejlesztési lehetőségek:**

- Csoportosíts a koncert hossza szerint (45, 50, 60, … perc), és írd ki hosszonként a darabszámot.
- Melyik nap melyik színpadán volt a legkisebb az átlagos közönség?
- Csoportosítsd az előadókat a nevük szavainak száma szerint.

---

## 16.7 Színpadok befogadóképessége

**Cél:** a tűzoltóság a színpadok befogadóképességét is tudni szeretné, de ez nincs a `concerts.csv` fájlban, hanem egy másikban: a `stages.csv` fájlban. A program a két fájl adatait **összekapcsolja**: megkeresi a túlzsúfolt és a telt házas koncerteket, kiszámolja a színpadok átlagos telítettségét, és megnézi, melyik színpadon nem volt koncert.

A `stages.csv` teljes tartalma:

```text
Szinpad,Befogadokepesseg,Fedett
Nagyszínpad,12000,nem
Tóparti színpad,4000,nem
Akusztik sátor,800,igen
Gyerekszínpad,300,igen
```

**Minta kimenet:**

```text
1. Túlzsúfolt koncertek:
   Árnyékbokszoló (07. 17., Tóparti színpad): 4 150 néző, befogadóképesség: 4 000
2. Telt házas koncertek (legalább 95%):
    103,8%  Árnyékbokszoló (Tóparti színpad)
    100,0%  Cserebogár (Akusztik sátor)
    100,0%  Villanyfény (Nagyszínpad)
     98,3%  Mákvirág (Akusztik sátor)
3. A színpadok átlagos telítettsége:
   Akusztik sátor     56%  (fedett)
   Nagyszínpad        70%
   Tóparti színpad    64%
4. Fedett színpadon 6 674 néző hallgatott koncertet.
5. Színpad, ahol nem volt koncert:
   Gyerekszínpad (300 fő)
```

> **Új elem: listából szótár (`ToDictionary`)**
>
> A koncertnél csak a színpad **neve** van meg; a színpad többi adata a másik listában van. Minden koncerthez meg kell keresni a hozzá tartozó `Stage` objektumot. Név szerinti keresésre a szótár való: a kulcs a színpad neve, az érték maga a `Stage` objektum.
>
> ```csharp
> Dictionary<string, Stage> stageByName = stages.ToDictionary(s => s.Name);
>
> Stage stage = stageByName["Nagyszínpad"];
> Console.WriteLine(stage.Capacity);            // 12000
> ```
>
> A `ToDictionary` lambdája azt mondja meg, mi legyen a kulcs. A kulcsnak **egyedinek** kell lennie: ha két elemnek ugyanaz a kulcsa, a program leáll (`ArgumentException`). Ezért a koncertekből előadónév szerint nem lehet így szótárat készíteni (egy előadó többször is fellép), a színpadokból viszont igen.
>
> A szótár a lambdákban is használható:
>
> ```csharp
> var crowded = concerts.Where(c => c.Audience > stageByName[c.Stage].Capacity);
> ```
>
> Ez az, amit az SQL-ben a `JOIN` végez: a két tábla összetartozó sorait a közös mező (a színpad neve) kapcsolja össze. A LINQ-nak is van `Join` metódusa; a szótáras megoldás egyszerűbb, és a vizsgaszintű feladatokhoz elég.
>
> Bővebben: [Enumerable.ToDictionary](https://learn.microsoft.com/dotnet/api/system.linq.enumerable.todictionary)

**Működés:**

1. Új projekt a `Concert` osztállyal. Készíts `Stage` osztályt (`Name`, `Capacity`, `IsCovered`), és olvasd be mindkét fájlt. A két olvasó neve különbözzön (`concertReader`, `stageReader`): a blokk nélküli `using` változója a program végéig él, ezért egy második `reader` nevű változót a fordító nem enged (`CS0128`).
2. Készíts szótárat a színpadokból a nevük szerint.
3. Listázd azokat a koncerteket, amelyeken több néző volt, mint a színpad befogadóképessége.
4. Listázd a legalább 95%-os telítettségű koncerteket telítettség szerint csökkenő sorrendben. A százalék kiírása: `{arány,7:P1}` (az arány 0 és 1 közötti tört, a `P1` formátum szorozza meg százzal).
5. Írd ki színpadonként az átlagos telítettséget (az átlagos nézőszám osztva a befogadóképességgel); a fedett színpadok mellé kerüljön `(fedett)` felirat.
6. Hány néző hallgatott koncertet fedett színpadon?
7. Melyik színpadon nem volt egyetlen koncert sem? (`Where` és `Any`, a színpadok listájából indulva.)

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Túlzsúfolt koncert | egy: Árnyékbokszoló a Tóparti színpadon, 4 150 néző 4 000 helyre |
| Telt házas koncertek | négy; a Cserebogár 800 nézője pontosan megtöltötte a sátrat |
| A Villanyfény 100,0%-a | kerekítés: 11 996 néző 12 000 helyre 99,97%. Nem volt túlzsúfolt, az 1. listán nem szerepel |
| A 4. lépésben `c.Audience / stageByName[c.Stage].Capacity` `(double)` nélkül | egész osztás: a hányados 0 vagy 1, a lista értelmetlen |
| Átlagos telítettség | 56%, 70%, 64% |
| Színpad koncert nélkül | Gyerekszínpad |
| `stageByName["Kisszínpad"]` | `KeyNotFoundException` |
| `concerts.ToDictionary(c => c.Performer)` | `ArgumentException`: a `Holdvilág Kvartett` kulcs kétszer szerepelne |

**Továbbfejlesztési lehetőségek:**

- Írd ki színpadonként, hány koncerten volt a közönség a befogadóképesség felénél kevesebb.
- Mennyi lett volna a fesztivál összes nézőszáma, ha a túlzsúfolt koncertekre csak annyi embert engednek be, amennyi befér?
- Készíts szótárat, amelyben a kulcs az előadó neve, az érték az előadó fellépéseinek **listája** (`GroupBy`, majd `ToDictionary(g => g.Key, g => g.ToList())`).

---

## 16.8 Diákönkormányzati választás

*(a 2013. májusi emelt szintű informatikaérettségi „Választások” feladata alapján, új történettel és adatokkal)*

**Cél:** záró feladat. A város középiskolásai diákönkormányzati képviselőket választottak. A város 8 körzetre oszlik, minden körzetből az az egy jelölt jut a testületbe, aki ott a legtöbb szavazatot kapta. A jelöltek diákszervezetek színeiben vagy függetlenként indultak. A szavazásra jogosult diákok száma 6500. Az eredmények a `election.csv` fájlban vannak.

A fájl eleje:

```text
Korzet,Szavazat,Nev,Csoport
4,146,Oláh Flóra,Kockák
2,197,Oláh Emma,Zöld Suli
```

A csoport a `Zöld Suli`, a `Sportkör`, a `Művészkör` vagy a `Kockák`; a független jelölteknél `-` áll.

**Minta kimenet:**

```text
2. feladat: A választáson 40 jelölt indult.
3. feladat: Kérem a jelölt nevét: «Deák Kende»
    Deák Kende 170 szavazatot kapott.
4. feladat: A választáson 4529 diák, a jogosultak 69,68%-a vett részt.
5. feladat:
    Kockák: 24,24%
    Művészkör: 24,05%
    független: 18,11%
    Sportkör: 16,98%
    Zöld Suli: 16,63%
6. feladat: A legtöbb szavazat: 241
    Pál Zalán (Művészkör), 2. körzet
    Vadász Panna (Sportkör), 7. körzet
7. feladat: representatives.txt
8. feladat:
    Művészkör: 3 képviselő
    Sportkör: 3 képviselő
    Kockák: 2 képviselő
```

A `representatives.txt` tartalma:

```text
1 Gergely Kende Sportkör
2 Pál Zalán Művészkör
...
8 Oláh Dorina Sportkör
```

**Működés:**

1. Készíts `Candidate` osztályt: `District`, `Votes`, `Name`, `Group`; számított tulajdonság: `GroupName`, amely a `-` helyett a `független` szót adja. Olvasd be a fájlt.
2. Hány jelölt indult a választáson?
3. Kérd be egy jelölt nevét, és írd ki, hány szavazatot kapott. Ha ilyen nevű jelölt nincs: `Ilyen nevű jelölt nem indult a választáson!` (Minden név egyszer szerepel.)
4. Hány diák szavazott, és ez a jogosultak hány százaléka? Két tizedesjegyre. (Mindenki egy jelöltre szavazott.) A jogosultak száma konstans.
5. Csoportonként (a függetleneket is egy csoportnak véve) a leadott szavazatok hány százalékát kapták a jelöltek? A szavazatarány szerint csökkenő sorrendben, két tizedesjegyre.
6. Mennyi a legtöbb szavazat, amit egy jelölt kapott, és kik kaptak ennyit? Holtverseny esetén mindegyiküket írd ki, a csoportjukkal és a körzetükkel.
7. Írd a `representatives.txt` fájlba körzetenként a győztest: a körzet sorszáma, a jelölt neve és a csoportja (a függetleneknél `független`), körzetszám szerint növekvő sorrendben.
8. Csoportonként hány képviselő jutott a testületbe? A képviselők száma szerint csökkenő, azon belül névsorban.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| 2. feladat | 40 jelölt |
| 3. feladat: `Deák Kende`, majd egy nem létező név | 170 szavazat; `Ilyen nevű jelölt nem indult a választáson!` |
| 4. feladat | 4529 diák, 69,68% |
| 5. feladat: az öt kiírt százalék összege | 100,01%: a kerekítések miatt egy századdal több, ez nem hiba |
| 6. feladat | 241 szavazat, két jelölt: Pál Zalán és Vadász Panna |
| 7. feladat | 8 sor, körzetenként egy; az 1. körzet győztese Gergely Kende, a 8. körzeté Oláh Dorina |
| 8. feladat | Művészkör 3, Sportkör 3, Kockák 2 (összesen 8) |
| 5. és 8. feladat együtt | a függetlenek a szavazatok 18,11%-át, a Zöld Suli a 16,63%-át kapta, képviselőjük mégsincs: sehol sem ők lettek az elsők |

**Továbbfejlesztési lehetőségek:**

- Írd ki körzetenként a részvételt (a leadott szavazatok számát), és a legszorosabb körzetet: ahol a legkisebb volt a különbség az első és a második helyezett között.
- Írd ki csoportonként a legtöbb szavazatot kapott jelöltet.
- Hány szavazat hiányzott a Zöld Sulinak az első képviselőhöz? Keresd meg azt a körzetet, ahol a jelöltjük a legkevesebbel maradt le az első helyről.

---

## Tétel, LINQ, SQL

| A kérdés | Tétel (ciklus) | LINQ | SQL |
|---|---|---|---|
| Kategóriánként hány? | megszámlálás szótárral (16.1) | `concerts.GroupBy(c => c.Genre)`, majd `g.Key`, `g.Count()` | `SELECT genre, COUNT(*) FROM concerts GROUP BY genre` |
| Kategóriánként mennyi összesen, átlagosan? | összegzés szótárral | `g.Sum(c => c.Audience)`, `g.Average(…)` | `SELECT stage, SUM(audience), AVG(audience) … GROUP BY stage` |
| Hány kategória van? | különböző értékek | `….GroupBy(…).Count()` | `SELECT COUNT(DISTINCT genre) FROM concerts` |
| Csak bizonyos elemekből | `if` a számlálás előtt | `Where(c => …)` a `GroupBy` **előtt** | `WHERE … GROUP BY …` |
| Csak bizonyos csoportok | `if` a kiírásnál | `Where(g => g.Count() >= 6)` a `GroupBy` **után** | `GROUP BY … HAVING COUNT(*) >= 6` |
| Melyik kategória a legnagyobb? | maximumkiválasztás a szótáron | `….GroupBy(…).MaxBy(g => g.Count())` | `… GROUP BY … ORDER BY COUNT(*) DESC LIMIT 1` |
| Két szempont szerint | szótár összetett kulccsal | `GroupBy(c => new { c.Day, c.Stage })` | `GROUP BY day, stage` |
| Két tábla összekapcsolása | keresés a másik listában | `ToDictionary`, majd `stageByName[c.Stage]` | `JOIN stages ON …` |

*Más nyelvben:* a JavaScriptben a `GroupBy` párja az `Object.groupBy(concerts, c => c.genre)`. Objektumot ad vissza, amelyben minden kulcshoz egy tömb tartozik. Új nyelvi elem, régebbi böngészőben hiányozhat.

## Összefoglalás

- Ha a kérdésben „-nként” van (műfajonként, naponként), csoportosítás kell.
- Szótár: kulcshoz érték. Nem létező kulcs olvasása hiba; előtte `ContainsKey`, vagy helyette `TryGetValue`.
- `GroupBy(c => kulcs)`: csoportok sorozata. Egy csoportnak van kulcsa (`g.Key`), és ő maga sorozat: `g.Count()`, `g.Sum(…)`, `g.MaxBy(…)`, bejárás.
- Két szint, két paraméternév: `g` a csoport, `c` a csoport egy eleme.
- A csoportok rendezhetők, szűrhetők, és a „legnagyobb csoport” is kiválasztható: `OrderBy(g => …)`, `Where(g => …)`, `MaxBy(g => …)`.
- `Where` a `GroupBy` előtt: elemeket szűr. Utána: csoportokat.
- Névtelen típus: `Select(g => new { Név = g.Key, Darab = g.Count() })`. Csak `var` változóba kerülhet; utána a saját tulajdonságneveivel dolgozol.
- A kulcs lehet számított érték, logikai érték, és névtelen típussal több szempont együtt.
- Két lista összekapcsolása: az egyikből szótár (`ToDictionary`), a másikból kulcs szerinti lekérdezés.

A fejezet mintái egy programban:

```csharp
#nullable disable
List<Student> students =
[
    new() { Name = "Antal Lili", Group = "A", Points = 72 },
    new() { Name = "Bodó Máté", Group = "B", Points = 38 },
    new() { Name = "Cseh Anna", Group = "A", Points = 91 },
    new() { Name = "Dudás Bence", Group = "B", Points = 55 },
    new() { Name = "Erdős Dóra", Group = "A", Points = 91 },
    new() { Name = "Fehér Zalán", Group = "C", Points = 64 },
];

Dictionary<string, int> headcount = [];                        // szótár: kulcs a csoport, érték a létszám
foreach (Student student in students)
{
    if (headcount.ContainsKey(student.Group))
    {
        headcount[student.Group]++;
    }
    else
    {
        headcount[student.Group] = 1;
    }
}
Console.WriteLine($"A B csoport létszáma: {headcount["B"]}");
if (headcount.TryGetValue("D", out int size))                  // kérdezés és olvasás egy lépésben
{
    Console.WriteLine($"A D csoport létszáma: {size}");
}
else
{
    Console.WriteLine("D csoport nincs.");
}

foreach (var group in students.GroupBy(s => s.Group))          // ugyanez csoportosítással
{
    Console.WriteLine($"{group.Key}: {group.Count()} fő, átlag: {group.Average(s => s.Points):F1}");
}

var best = students                                            // csoportonként egy sor, rendezve
    .GroupBy(s => s.Group)
    .Select(g => new
    {
        Group = g.Key,
        Count = g.Count(),
        Best = g.MaxBy(s => s.Points),
    })
    .OrderByDescending(x => x.Best.Points);
foreach (var item in best)
{
    Console.WriteLine($"{item.Group} csoport ({item.Count} fő) legjobbja: {item.Best.Name}, {item.Best.Points} pont");
}

var largest = students.GroupBy(s => s.Group).MaxBy(g => g.Count());   // melyik csoport a legnagyobb?
Console.WriteLine($"A legnagyobb csoport: {largest.Key}");

class Student          // a rövidség kedvéért itt egy fájlban
{
    public string Name { get; set; }
    public string Group { get; set; }
    public int Points { get; set; }
}
```

A kimenete:

```text
A B csoport létszáma: 2
D csoport nincs.
A: 3 fő, átlag: 84,7
B: 2 fő, átlag: 46,5
C: 1 fő, átlag: 64,0
A csoport (3 fő) legjobbja: Cseh Anna, 91 pont
C csoport (1 fő) legjobbja: Fehér Zalán, 64 pont
B csoport (2 fő) legjobbja: Dudás Bence, 55 pont
A legnagyobb csoport: A
```

## Mit ír ki?

Előbb gondold végig papíron, utána futtasd le. Segít, ha felrajzolod a csoportokat: a kulcsot és mellé az elemeket.

**1.** Szótár és csoportok egyszerű tömbökön:

```csharp
#nullable disable
string[] words = ["alma", "szilva", "dió", "barack", "meggy", "áfonya", "eper", "som"];
int[] numbers = [4, 9, 2, 9, 5, 4, 9];

Dictionary<int, int> counts = [];
foreach (int n in numbers)
{
    if (counts.ContainsKey(n))
    {
        counts[n]++;
    }
    else
    {
        counts[n] = 1;
    }
}
Console.WriteLine($"A: {counts.Count} {counts[9]} {counts.ContainsKey(3)}");
Console.WriteLine($"B: {string.Join(" ", counts.Keys)}");

var byLength = words.GroupBy(w => w.Length);
Console.WriteLine($"C: {byLength.Count()}");
Console.WriteLine($"D: {string.Join(" ", byLength.Select(g => g.Key))}");
Console.WriteLine($"E: {string.Join(" ", byLength.OrderBy(g => g.Key).Select(g => g.Count()))}");
Console.WriteLine($"F: {byLength.MaxBy(g => g.Count()).Key}");
Console.WriteLine($"G: {string.Join(" ", byLength.Where(g => g.Count() >= 2).Select(g => g.First()))}");
Console.WriteLine($"H: {string.Join(" ", numbers.GroupBy(n => n % 2 == 0).Select(g => $"{g.Key}:{g.Sum()}"))}");
var byCount = numbers.GroupBy(n => n).OrderByDescending(g => g.Count()).ThenBy(g => g.Key);
Console.WriteLine($"I: {string.Join(" ", byCount.Select(g => $"{g.Key}x{g.Count()}"))}");
```

**2.** Objektumok listáján. Ha a tíz sorral megvagy: mit írna ki a D sor, ha a `Where` a `GroupBy` után állna, és csoportokat szűrne (`g => g.Count() >= 2`)?

```csharp
#nullable disable
List<Sale> sales =
[
    new() { Shop = "Buda", Item = "kifli", Pieces = 12 },
    new() { Shop = "Pest", Item = "zsemle", Pieces = 20 },
    new() { Shop = "Buda", Item = "zsemle", Pieces = 8 },
    new() { Shop = "Pest", Item = "kifli", Pieces = 5 },
    new() { Shop = "Buda", Item = "kakaós csiga", Pieces = 6 },
    new() { Shop = "Óbuda", Item = "kifli", Pieces = 9 },
];

var byShop = sales.GroupBy(s => s.Shop);
Console.WriteLine($"A: {byShop.Count()} {byShop.First().Key} {byShop.First().Count()}");
Console.WriteLine($"B: {string.Join(" ", byShop.Select(g => g.Sum(s => s.Pieces)))}");
Console.WriteLine($"C: {byShop.MaxBy(g => g.Sum(s => s.Pieces)).Key}");
var bigByShop = sales.Where(s => s.Pieces >= 8).GroupBy(s => s.Shop);
Console.WriteLine($"D: {string.Join(" ", bigByShop.Select(g => g.Count()))}");
Console.WriteLine($"E: {string.Join(" ", byShop.Where(g => g.Count() >= 2).Select(g => g.Key))}");

var stats = sales
    .GroupBy(s => s.Item)
    .Select(g => new { Item = g.Key, Total = g.Sum(s => s.Pieces), Shops = g.Count() })
    .OrderByDescending(x => x.Total);
Console.WriteLine($"F: {stats.First().Item} {stats.First().Total}");
Console.WriteLine($"G: {string.Join(" ", stats.Select(x => x.Shops))}");

var byItem = stats.ToDictionary(x => x.Item);
Console.WriteLine($"H: {byItem["kifli"].Total} {byItem.ContainsKey("perec")}");

Dictionary<string, int> prices = [];
prices["kifli"] = 90;
prices["zsemle"] = 80;
bool known = prices.TryGetValue("perec", out int price);
Console.WriteLine($"I: {known} {price} {prices.Count}");
var byShopAndItem = sales.GroupBy(s => new { s.Shop, s.Item });
Console.WriteLine($"J: {byShopAndItem.Count()} {sales.GroupBy(s => s.Pieces > 8).Count()}");

class Sale          // a rövidség kedvéért itt egy fájlban
{
    public string Shop { get; set; }
    public string Item { get; set; }
    public int Pieces { get; set; }
}
```

## Kapott program: nézőszámok színpadonként

A `ch16-stage-audience.cs` fájl a jegyzet `given-programs` mappájában van. Készíts új projektet a `Concert` osztállyal, a program szövegét másold a `Program.cs` fájlba, és futtasd le. A program eleje a szokásos beolvasás, itt csak az utána következő részt látod.

```csharp
Dictionary<string, int> audienceByStage = [];
Dictionary<string, int> concertsByStage = [];
foreach (Concert concert in concerts)
{
    if (!audienceByStage.ContainsKey(concert.Stage))
    {
        audienceByStage[concert.Stage] = 0;
        concertsByStage[concert.Stage] = 0;
    }
    audienceByStage[concert.Stage] += concert.Audience;
    concertsByStage[concert.Stage]++;
}

foreach (KeyValuePair<string, int> pair in audienceByStage)
{
    double average = (double)pair.Value / concertsByStage[pair.Key];
    Console.WriteLine($"{pair.Key}: {concertsByStage[pair.Key]} koncert, {pair.Value} néző, átlag: {average:F0}");
}

string busiest = "";
int most = -1;
foreach (KeyValuePair<string, int> pair in audienceByStage)
{
    if (pair.Value > most)
    {
        most = pair.Value;
        busiest = pair.Key;
    }
}
Console.WriteLine($"A legtöbb nézőt vonzó színpad: {busiest}");
```

**Előbb értsd meg:**

1. Mit tárol a két szótár? Miért kell kettő?
2. Az első ciklusban az `if` ág mindkét szótárba 0-t tesz, és csak utána jön a növelés. Miben más ez, mint a 16.1 feladat kétágú mintája? Ugyanazt az eredményt adja?
3. Melyik tételt valósítja meg a harmadik ciklus, és miért −1 a `most` kezdőértéke?

**Módosítsd:**

1. Írd át az egész programot `GroupBy` használatával: a két szótár és mindhárom ciklus helyett egy csoportosítás, egy `foreach` és egy `MaxBy`. A kimenetnek betűre ugyanannak kell maradnia.
2. A színpadok az összes nézőszám szerint csökkenő sorrendben jelenjenek meg, és mindegyik mellett szerepeljen a legnézettebb koncert előadója és nézőszáma. Használj névtelen típust.
3. Készítsd el ugyanezt az összesítést (koncertek száma, nézők, átlag) **naponként**, időrendben.
4. Írd ki azokat a nap–színpad párokat, ahol az összes nézőszám meghaladta a 20 000-et, csökkenő sorrendben.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Az eredeti program | Akusztik sátor: 15 koncert, 6674 néző, átlag: 445; Nagyszínpad: 15 koncert, 125868 néző, átlag: 8391; Tóparti színpad: 15 koncert, 38324 néző, átlag: 2555; a legtöbb nézőt vonzó: Nagyszínpad |
| A `GroupBy` használatával átírt program | pontosan ugyanez a négy sor |
| Rendezve, a legnézettebb koncerttel | Nagyszínpad: Villanyfény (11996); Tóparti színpad: Árnyékbokszoló (4150); Akusztik sátor: Cserebogár (800) |
| Naponként | 07. 17.: 15 koncert, 58474 néző, átlag: 3898; 07. 18.: 59456 néző, átlag: 3964; 07. 19.: 52936 néző, átlag: 3529 |
| A három nap nézőinek összege | 170866, ugyanannyi, mint a három színpadé |
| Nap–színpad párok 20 000 felett | három sor, mind Nagyszínpad: 07. 18. (43952), 07. 17. (43100), 07. 19. (38816) |

## Gyakorló feladatok

Mindegyik feladat csoportosítást kér; a fájlok a korábbi fejezetekből ismerősek.

1. **Vonatok típusonként.** A `trains.csv` alapján írd ki típusonként a járatok számát, az összes utast és az átlagos késést, az átlagos késés szerint csökkenő sorrendben.
2. **Célállomások.** Melyik célállomásra indult a legtöbb járat? Hány célállomásra megy pontosan egy járat (13.3 feladat)? Sorold fel a legalább négy járatos célállomásokat az első és az utolsó indulás idejével.
3. **Vágányok és órák.** Írd ki vágányonként, növekvő sorrendben az onnan induló járatok számát. Melyik vágány volt a legforgalmasabb az utasok száma szerint? Hány vonat indult az egyes órákban, és melyik órában volt a legtöbb késő járat?
4. **Tabella.** A `matches.csv` alapján készítsd el a bajnokság tabelláját: csapatonként a lejátszott mérkőzések, a győzelmek, a döntetlenek, a vereségek, a lőtt és kapott gólok száma és a pontszám (győzelem 3, döntetlen 1 pont), pontszám szerint csökkenő sorrendben. (Egy csapat hazaiként és vendégként is szerepel: szótárral, két ágon gyűjtve a legegyszerűbb.)
5. **Fordulók.** Írd ki fordulónként a gólok és a nézők számát. Melyik forduló volt a leggólgazdagabb?
6. **Színház.** A `theatre.csv` alapján: műfajonként az előadások száma, az összes néző és a bevétel; termenként az átlagos kihasználtság; a hét napjai szerint az átlagos nézőszám.
7. **Autók.** A `used-cars.csv` alapján: márkánként a darabszám és az átlagár; telephelyenként a legdrágább autó; üzemanyag és telephely szerint a darabszám (összetett kulcs).
8. **Kölcsönző.** A `rentals.csv` alapján: eszközfajtánként a kölcsönzések száma, az összes nap és a bevétel, bevétel szerint csökkenő sorrendben; havonta a bevétel.
9. **Hívások.** A `calls.csv` alapján: a három legtöbbször hívott szám; naponként a hívások száma és díja; a hívás típusa (mobil, budapesti, vidéki) és a napszak (csúcsidő vagy nem) szerint a hívások száma.
10. **Keresd meg!** Keresd meg a Microsoft Learn oldalán a `GroupBy` kétlambdás változatát: mit ad a `concerts.GroupBy(c => c.Genre, c => c.Performer)`? Nézd meg a `ToLookup` metódust is: miben hasonlít a `GroupBy` eredményére, és mit ad egy nem létező kulcsra (`lookup["metál"]`), szemben a szótárral? Mindkettőt próbáld ki a `concerts` listán.

> **Vizsgaszemmel.** A csoportosítás a vizsgafeladatok legnehezebb része, és többnyire a feladatsor végén áll.
>
> - **Miről ismered fel?** A kérdésben „-nként” szerepel, vagy azt kérdezi, „melyikből van a legtöbb”.
> - **Haladj lépésenként,** és minden lépés után írasd ki, amid van: előbb csak a `GroupBy` és a kulcsok; utána a darabszám vagy az összeg; a végén a rendezés és a levágás.
> - **Ha elakadsz a láncolt lekérdezéssel,** írd meg `foreach` ciklussal a csoportokon, a cikluson belül külön sorokban számolva: az is teljes megoldás.
> - **Ha a `GroupBy` sem megy,** a 16.1 feladat szótáras megszámlálása ugyanazt az eredményt adja, csak hosszabban.
> - **Kiírás előtt nézd meg a mintát:** kell-e rendezés, és mi szerint. Ha a feladat nem kér sorrendet, az első előfordulás sorrendje megfelel.

<!-- pdf-page-break -->

# 17 – LINQ: vizsgaszintű feladatsorok

| | |
|---|---|
| **Témakör** | a 09., a 12–14. és a 16. fejezet eszközei együtt, hosszabb feladatokban: beolvasás saját osztályba, hiányzó adat kezelése, lekérdezések, csoportosítás, szótár, futó összeg, szomszédos elemek vizsgálata, fájlba írás |
| **Előfeltétel** | 09. fejezet: beolvasás, `DateTime`, `TimeSpan`, fájlba írás; 12–14. fejezet: `Count`, `Sum`, `MaxBy`, `FirstOrDefault`, `Where`, `OrderBy`; 16. fejezet: szótár, `TryGetValue`, `GroupBy`, összetett kulcs |
| **Törzsfeladatok** | 17.1, 17.2, 17.4, 17.5 vagy 17.6 |
| **Becsült idő** | kb. 12 tanóra |
| **Forrás** | a 17.1–17.4 feladat Molnár Judit Zita feladatai és gyűjtései alapján készült |

Ebben a fejezetben alig van új eszköz. Ami új, az a **méret**: egy adatfájl, hat–tíz kérdés, és neked kell eldöntened, melyikhez mi kell. Az első négy feladat még a megszokott formában halad, „Kapaszkodó” dobozokkal; az utolsó kettő már úgy szól, mint egy dolgozat vagy egy vizsga: magázó szöveggel, pontokkal, segítség nélkül.

A fejezet az előlapon leírt rövid út utolsó állomása: a feladataihoz nem kell ugróutasítás (07. fejezet), kivételkezelés (10.), rekord (11.) és halmazművelet (15.).

**Milyen sorrendben dolgozz?**

1. **Olvasd végig az összes kérdést**, és csak utána nézd meg az adatfájlt. A kérdésekből derül ki, mire lesz szükséged: ha hónapokról kérdeznek, dátum típus kell, nem szöveg.
2. **Osztály és beolvasás.** Utána rögtön írd ki a lista elemszámát, és hasonlítsd össze a fájl sorainak számával. Amíg ez nem jó, nincs értelme továbbmenni.
3. **Kérdésenként egy lépés, és minden kérdés után futtatás.** Egy hibát tíz sorban könnyebb megtalálni, mint százban.
4. **Ami háromszor kell, azt egyszer válogasd ki**, és adj neki nevet: `var finishers = runners.Where(r => r.HasFinished).ToList();`
5. **Ami nem megy LINQ-val, megy ciklussal.** A 17.1 és a 17.4 feladatban lesz olyan kérdés, amelyre a ciklus a jobb válasz.

**Olvasnivaló a fejezethez** (csharptutorial.hu, *Helló C#! Helló Világ!*): [LINQ join, csoportosítás](https://csharptutorial.hu/docs/hellovilag-hellocsharp/8-nyelvi-szolgaltatasok/linq-join-csoportositas/), [Dátumok kezelése, formázása](https://csharptutorial.hu/docs/hellovilag-hellocsharp/3-alkalmazaskeszites-alapjai/datumok-kezelese-formazasa/).

---

## 17.1 Tankolás

**Cél:** egy benzinkút két hónapnyi tankolását dolgozza fel a program: mennyi fogyott az egyes üzemanyagokból, mikor kellett újat rendelni, és melyik autó tankolt egy napon többször.

**Adatfájl:** `fuel-log.csv` (UTF-8, fejléccel, `,` elválasztóval, a tizedesjel pont), időrendben. A rendszámok között régi (`PDG-206`) és új alakú (`AD ZS-052`) is van; az újban szóköz is áll, ezért a rendszámot egyben, szövegként kezeld.

```text
Idopont,Rendszam,Uzemanyag,Liter
2026-10-01 06:12,AD ZS-052,95-ös benzin,56.4
2026-10-02 05:08,PDG-206,100-as benzin,42.1
2026-10-02 18:10,AA KR-104,95-ös benzin,30.5
```

**Minta kimenet:**

```text
1. Tankolások száma: 90, az első: 2026. 10. 01. 06:12, az utolsó: 2026. 11. 30. 08:47
2. Üzemanyagonként:
   95-ös benzin   1 258,9 liter, 33 tankolás
   gázolaj        1 114,0 liter, 33 tankolás
   100-as benzin    446,7 liter, 11 tankolás
   LPG              395,9 liter, 13 tankolás
3. Havonta:
   2026. október: 43 tankolás, 1 488,1 liter, átlag 34,6 liter
   2026. november: 47 tankolás, 1 727,4 liter, átlag 36,8 liter
4. Rendszám: «ad zs-052»
   10. 01. 06:12  95-ös benzin, 56,4 liter
   11. 03. 22:51  95-ös benzin, 57,8 liter
   11. 14. 23:41  95-ös benzin, 31,0 liter
   11. 15. 00:06  95-ös benzin, 9,5 liter
5. Mikor kellett új üzemanyagot rendelni?
   100-as benzin: nem kellett rendelni, a végén 1 053,3 liter maradt.
   95-ös benzin: 11. 19. 10:07
   gázolaj: 11. 21. 17:43
   LPG: nem kellett rendelni, a végén 1 104,1 liter maradt.
6. Ugyanazon a napon többször tankolt:
   AE MN-640, 10. 08.: 14:30 és 18:04, 214 perc különbséggel
   AG VI-903, 10. 23.: 05:56 és 07:33, 97 perc különbséggel
   SHO-538, 11. 08.: 15:38 és 21:19, 341 perc különbséggel
7. fuel-stats.txt kész
```

> **Kapaszkodó: futó összeg, és két szempont szerinti csoport**
>
> A „mikor fogyott el?” kérdésre a `Sum` nem felel, mert csak a végösszeget adja. Itt végig kell menni az elemeken, és minden lépés után megnézni, hol tart az összeg. Ez a **futó összeg** (running total), és ciklus kell hozzá:
>
> ```csharp
> foreach (var g in refuels.GroupBy(r => r.Fuel).OrderBy(g => g.Key))
> {
>     double level = TankCapacity;
>     Refuel trigger = null;                              // melyik tankolás után kellett rendelni?
>     foreach (Refuel r in g)
>     {
>         level -= r.Liters;
>         if (level < ReorderLevel && trigger is null)    // csak az ELSŐ ilyet jegyzi meg
>         {
>             trigger = r;
>         }
>     }
>     …
> }
> ```
>
> Az „ugyanaz az autó, ugyanazon a napon” két szempont, tehát **összetett kulcs** kell (16.6 feladat): `GroupBy(r => new { r.Plate, r.Time.Date })`. Az időpontból a napot a `Date` adja, 0:00 órával. A csoportok közül azok kellenek, amelyekben egynél több tankolás van.

**Működés:**

1. Készíts `Refuel` osztályt (`Time`, `Plate`, `Fuel`, `Liters`), és olvasd be a fájlt. Írd ki a tankolások számát, az első és az utolsó időpontot.
2. Üzemanyagonként hány liter fogyott, és hány tankolásból? A legtöbbet fogyó legyen elöl.
3. Havonta hány tankolás volt, hány liter fogyott, és mennyi volt egy tankolás átlaga?
4. Kérj be egy rendszámot (kisbetűvel is lehessen), és sorold fel az autó tankolásait. Ha nincs ilyen: `Ez az autó nem tankolt a kútnál.`
5. Minden üzemanyag külön, 1500 literes tartályban van, és október 1-jén reggel mind tele volt. 500 liter alatt rendelni kell. Írd ki üzemanyagonként, névsorban, melyik tankolás után kellett rendelni; ha nem kellett, azt, hogy mennyi maradt a végén.
6. Volt-e olyan autó, amely ugyanazon a napon többször tankolt? Írd ki a napot, a két időpontot, és hogy hány perc telt el közöttük.
7. Írd a `fuel-stats.txt` fájlba rendszámonként, rendszám szerint rendezve a tankolások számát és az összes litert.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A négy üzemanyag literjeinek összege | 3 215,5 liter, ugyanannyi, mint a két hónap összege |
| `ad zs-052`, kisbetűvel | ugyanaz a négy tankolás, mint nagybetűvel |
| `XYZ-999` | `Ez az autó nem tankolt a kútnál.` |
| Az `AD ZS-052` november 14-én 23:41-kor és 15-én 00:06-kor tankolt | a 6. kérdésnél **nincs** a listán: 25 perc telt el, de két külön nap |
| Az 5. kérdésből kihagyod a `trigger is null` feltételt | az utolsó tankolás időpontját kapod, nem azét, amelyiknél a szint a határ alá csökkent |
| A 6. kérdésben a kulcs csak a rendszám | mind a 18 autó a listára kerül |
| A `fuel-stats.txt` | 18 sor, az első: `AA KR-104   3 tankolás   106,4 liter` |

**Továbbfejlesztési lehetőségek:**

- A rendelt üzemanyag a jelzés után két nappal, 8:00-kor érkezik, és teletölti a tartályt. Fogyott-e közben 100 liter alá valamelyik?
- A hét melyik napján tankolnak a legtöbben? (`{g.First().Time:dddd}`)
- Melyik két egymást követő tankolás között telt el a leghosszabb idő, amikor senki sem jött a kúthoz?

---

## 17.2 Programozási verseny

*(a Nemes Tihamér Országos Informatikai Tanulmányi Verseny 2000. évi feladata alapján, új adatokkal)*

**Cél:** egy programozási versenyen mindenki maga választott nyelvet. A program ugyanarra a kérdésre (melyik nyelvet hányan választották) kétféleképpen is felel: szótárral és csoportosítással. A végén te döntöd el, melyik mikor jobb.

**Adatfájl:** `coding-contest.csv` (UTF-8, fejléccel, az elválasztó **pontosvessző**).

```text
Nev;Nyelv;Pont
Vajda Nóra;Python;80
Kelemen Rita;C#;91
```

**Minta kimenet:**

```text
1. 39 versenyző, 7 programozási nyelv
2. Szótárral:
   Python: 13 fő
   C#: 11 fő
   C++: 4 fő
   ...
3. GroupBy használatával:
   Python: 13 fő, átlag 56,2 pont
   C#: 11 fő, átlag 69,1 pont
   Java: 6 fő, átlag 54,8 pont
   C++: 4 fő, átlag 63,8 pont
   JavaScript: 3 fő, átlag 69,7 pont
   Go: 1 fő, átlag 45,0 pont
   Rust: 1 fő, átlag 62,0 pont
4. Melyik nyelv érdekel? «C++»
   Csorba Endre, Lengyel Dalma, Lengyel Tünde, Temesi Simon
5. A legjobbak nyelvenként (legalább 3 versenyző):
   C#: 91 pont, Kelemen Rita, Hajnal Simon, Derzsi Endre
   C++: 82 pont, Lengyel Dalma
   Java: 85 pont, Regős Keve
   JavaScript: 93 pont, Ungvári Csilla
   Python: 90 pont, Hajnal Márk
6. Egyetlen versenyző választotta: Rust (Jánosik Hajna), Go (Csorba Rita)
```

> **Kapaszkodó: szótár, amelynek az értéke lista**
>
> A 16.1 feladatban a szótár értéke darabszám volt. Ha a neveket is meg akarod őrizni, az érték legyen **lista**: `Dictionary<string, List<string>>`. A minta ugyanaz, csak új kulcsnál egy üres lista kerül a szótárba, és utána mindkét ágon hozzáadsz:
>
> ```csharp
> Dictionary<string, List<string>> namesByLanguage = [];
> foreach (Contestant contestant in contestants)
> {
>     if (!namesByLanguage.ContainsKey(contestant.Language))
>     {
>         namesByLanguage[contestant.Language] = [];           // új nyelv: üres lista
>     }
>     namesByLanguage[contestant.Language].Add(contestant.Name);
> }
> ```
>
> Hogy melyiket mikor: ha a csoportokat egyszer kiírod, és kész, a `GroupBy` rövidebb. Ha a program később **többször rákeres** egy-egy kulcsra (4. kérdés), a szótár való rá: a `TryGetValue` azonnal megtalálja a listát, nem kell újra végigmenni az összes versenyzőn.

**Működés:**

1. Készíts `Contestant` osztályt (`Name`, `Language`, `Points`), és olvasd be a fájlt. Hány versenyző és hány különböző nyelv van?
2. Építsd fel a fenti szótárat, és írd ki belőle, melyik nyelvet hányan választották. A sorrend itt nem számít: a szótár bejárása nem ígér sorrendet (3.7 feladat).
3. Készítsd el ugyanezt `GroupBy` használatával, létszám szerint csökkenő, azon belül névsorban; az átlagpontszámmal együtt.
4. Kérj be egy nyelvet, és a **szótárból** írd ki névsorban, kik választották. Ha senki: `Ezt a nyelvet senki sem választotta.`
5. Írd ki nyelvenként a legjobb pontszámot, és mindenkit, aki elérte; csak azokat a nyelveket, amelyeket legalább hárman választottak, a nyelvek névsorában.
6. Mely nyelveket választotta egyetlen versenyző, és ki volt az?

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A 2. és a 3. lista darabszámai | páronként egyeznek; az összegük 39 |
| `C#` | 11 név, az első Derzsi Endre, az utolsó Zentai Gellért |
| `Pascal` | `Ezt a nyelvet senki sem választotta.` |
| `python`, kisbetűvel | `Ezt a nyelvet senki sem választotta.`: a kulcs betűre pontos (17.3 feladat: hogyan lehet elnézőbb) |
| C# az 5. kérdésben | **három** név, mindhárman 91 ponttal; `MaxBy` használatával csak az első látszana |
| Kihagyod az üres lista létrehozását | `KeyNotFoundException` az első versenyzőnél |

**Továbbfejlesztési lehetőségek:**

- Írd ki a verseny első öt helyezettjét a nyelvükkel. Mi történjen, ha az ötödik és a hatodik pontszáma egyenlő?
- Készíts `results-by-language.txt` fájlt: minden nyelv alatt a versenyzői, pontszám szerint csökkenő sorrendben.
- A verseny szervezői a 60 pont alattiakat nem hívják be a döntőbe. Melyik nyelvből jut be a legnagyobb **arányban** a mezőny?

> **Háttér: ki volt Nemes Tihamér?**
>
> A feladat egy versenyről való, amely az ország egyik legismertebb informatikai diákversenye. A névadója, Nemes Tihamér (1895–1960) mérnök volt, és már akkor „gondolkodó” gépeken dolgozott, amikor számítógép még alig létezett. 1938-ban színes televíziós rendszerre nyújtott be szabadalmat, mozgó robotot épített, 1949-ben pedig egy sakkfeladványokat megoldó gép tervét mutatta be. Gondolatait a *Kibernetikai gépek* című könyve foglalja össze: 1962-ben, két évvel a halála után jelent meg, később németül és angolul is kiadták.

---

## 17.3 Névnapok

*(a Nemes Tihamér Országos Informatikai Tanulmányi Verseny 1996. évi feladata alapján)*

**Cél:** egy naptár, amely mindkét irányban keres: megmondja, kinek van névnapja egy adott napon, és azt is, mikor van egy adott név napja.

**Adatfájl:** `name-days.txt` (UTF-8, fejléc nélkül): a három téli hónap fontosabb névnapjai. Egy sor egy nap: a dátum `hh.nn` alakban, szóköz, majd a nevek vesszővel és szóközzel elválasztva.

```text
12.01 Elza
12.02 Melinda, Vivien
12.03 Ferenc, Olívia
```

**Minta kimenet:**

```text
90 nap, 122 különböző név
Több napja is van: Tamás (12.21 és 12.29), Ágota (01.11 és 02.05)
Név vagy nap (hh.nn), kilépés: üres sor: «12.24»
  Ádám, Éva
Név vagy nap (hh.nn), kilépés: üres sor: «Tamás»
  12.21, 12.29
Név vagy nap (hh.nn), kilépés: üres sor: «ágota»
  01.11, 02.05
Név vagy nap (hh.nn), kilépés: üres sor: «Zoltán»
  Nincs ilyen név vagy nap a naptárban.
Név vagy nap (hh.nn), kilépés: üres sor: «»
```

> **Kapaszkodó: két irány, két szótár**
>
> A szótárban a kulcs alapján gyors a keresés, az érték alapján nem. Ha mindkét irányban kérdeznek, készíts **két** szótárat, és a beolvasáskor mindkettőt töltsd:
>
> - `namesByDay`: a nap a kulcs, a nevek (egy szövegben) az érték;
> - `daysByName`: a név a kulcs, az érték **lista**, mert egy névnek több napja is lehet.
>
> A sor eleje mindig öt karakter, ezért itt a tartomány (4.2 feladat) egyszerűbb, mint a `Split`: `line[..5]` a nap, `line[6..]` a nevek.
>
> A kis- és nagybetű ne számítson (két szöveg ilyen összehasonlítása a 13.4 feladatban volt): a szótár létrehozásakor megadhatod, hogyan hasonlítsa össze a kulcsait.
>
> ```csharp
> Dictionary<string, List<string>> daysByName = new(StringComparer.OrdinalIgnoreCase);
> ```
>
> Ettől kezdve a `daysByName.TryGetValue("ágota", out …)` az `Ágota` kulcsot is megtalálja.
>
> Bővebben: [StringComparer](https://learn.microsoft.com/dotnet/api/system.stringcomparer)

**Működés:**

1. Olvasd be a fájlt, és töltsd fel mindkét szótárat.
2. Írd ki a napok és a különböző nevek számát, valamint azokat a neveket, amelyeknek több napjuk is van.
3. Kérj be egy szöveget. Ha napként megtalálod, írd ki a neveket; ha névként, a napokat; ha egyik sem: `Nincs ilyen név vagy nap a naptárban.` Üres sorra a program lépjen ki.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| `12.24`, illetve `Ádám` | `Ádám, Éva`, illetve `12.24` |
| `Tamás` | két nap: `12.21, 12.29` |
| `ÁGOTA`, `ágota`, `Ágota` | mindháromra `01.11, 02.05` |
| `02.29` | `Nincs ilyen név vagy nap a naptárban.`: a fájl 28 napos februárt tartalmaz |
| Kihagyod a `StringComparer.OrdinalIgnoreCase` beállítást | az `ágota` már nincs meg |
| A nevek darabolásakor `Split(',')` a `Split(", ")` helyett | az `Éva` nincs meg, mert a kulcs szóközzel kezdődik: `" Éva"` |

**Továbbfejlesztési lehetőségek:**

- A felhasználó a név elejét is megadhassa: `Gab` → `Gabriella (12.12)`. (Itt a kulcsok bejárása kell, `StartsWith`.)
- Írd ki a mai nap névnapját (`DateTime.Today`, `{today:MM.dd}`), ha a nap szerepel a fájlban.
- Melyik kezdőbetűből van a legtöbb név?

---

## 17.4 Meteorok

**Cél:** egy csillagvizsgáló az augusztusi hullócsillagok idején, 23 és 24 óra között gyűjtötte az észlelések időpontját. A program időrendbe rakja őket, megkeresi a „záporokat” (amikor gyors egymásutánban több meteor jött), a leggazdagabb percet és a leghosszabb szünetet.

**Adatfájl:** `meteors.txt` (UTF-8, fejléc nélkül), soronként egy észlelés, `perc:másodperc` alakban, **rendezetlenül**.

**Minta kimenet:**

```text
1. 62 észlelés, időrendben:
   1. 01:19
   2. 04:31
   3. 04:46
   ...
  62. 58:29
2. Három másodpercen belül újabb két észlelés követte:
   18:47, 41:00, 41:01
3. A legtöbb észlelés egy perc alatt: 4, ekkor: 23:18, 23:41
4. Észlelés nélküli percek száma: 20
5. A leghosszabb szünet: 3:12, 01:19 és 04:31 között
```

> **Kapaszkodó: szomszédos elemek egy rendezett listában**
>
> Az „ezt követte” és a „két észlelés között” kérdések a **szomszédokról** szólnak. A LINQ lambdája egyszerre egy elemet lát, ezért itt az index szerinti `for` ciklus a jó eszköz, és előtte **rendezni kell**: a szomszédság csak rendezett listában jelent valamit.
>
> ```csharp
> var sorted = sightings.Order().ToList();
>
> for (int i = 0; i < sorted.Count - 2; i++)               // két elemmel a vége előtt megáll
> {
>     if (sorted[i + 2] - sorted[i] <= TimeSpan.FromSeconds(3))
>     {
>         …                                                // i. után 3 mp-en belül még kettő jött
>     }
> }
> ```
>
> Mindig nézd meg, mi történik a lista végén: ha a ciklus az `i + 2`. elemet kéri, akkor `Count - 2`-ig mehet.
>
> Figyelj a beolvasásra: a `TimeSpan.Parse("18:47")` 18 **órát** és 47 **percet** jelent. A `perc:másodperc` alakot darabold fel, és add át a részeit: `new TimeSpan(0, perc, másodperc)`.
>
> *Más nyelvben:* a JavaScriptben nincs külön időtartam típus: két `Date` különbsége egy szám, az eltelt ezredmásodpercek száma. A Pythonban a `timedelta` felel meg a `TimeSpan` típusnak.

**Működés:**

1. Olvasd be az időpontokat egy `List<TimeSpan>` listába, rendezd, és írd ki sorszámozva (`{idő:mm\\:ss}`).
2. Mely észleléseket követte 3 másodpercen belül újabb **két** észlelés? Ha nincs ilyen: `Nem volt ilyen észlelés.`
3. Melyik percben volt a legtöbb észlelés? Ha több ilyen perc is van, mindegyiket írd ki.
4. Hány olyan perc volt, amelyben senki nem látott meteort?
5. Mennyi volt a leghosszabb szünet két egymást követő észlelés között, és mettől meddig tartott?

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| 2. kérdés | három időpont: `18:47, 41:00, 41:01`; a két utóbbi hármas átfedi egymást (41:00–41:02 és 41:01–41:03) |
| A feltételben `<` a `<=` helyett | a `18:47` kimarad: ott pontosan 3 másodperc telt el |
| Az `50:10`, `50:12`, `50:14` hármas | nem szerepel: 4 másodperc |
| 3. kérdés | két perc is van, 4-4 észleléssel |
| A rendezés kihagyásával | a 2. kérdésre 32 időpontot kapsz, és egyik sem jelent semmit |
| A ciklus feltétele `i < sorted.Count` | `ArgumentOutOfRangeException` a lista végén |
| `TimeSpan.Parse` a darabolás helyett | a `22:48` 22 óra 48 perc lesz, az `54:29` pedig leállítja a programot (`OverflowException`) |

**Továbbfejlesztési lehetőségek:**

- Az óra melyik negyede volt a leggazdagabb?
- A felhasználó adja meg a záporhoz tartozó másodperceket és darabszámot (nálunk 3 másodperc és 2 újabb észlelés).
- Rajzolj percenként egy sort: `23:18 ****`.

> **Háttér: miért éppen augusztusban?**
>
> Az augusztusi hullócsillagok neve Perseidák. A Föld minden évben ugyanakkor halad át azon a porsávon, amelyet a 109P/Swift–Tuttle üstökös hagyott maga után; a porszemek másodpercenként 59 kilométeres sebességgel érik el a légkört, és ott felizzanak. Az üstököst 1862-ben fedezték fel, és 133 év alatt kerüli meg a Napot. A raj a Perseus csillagképről kapta a nevét, mert a meteorok onnan látszanak kiindulni. A csúcs augusztus 12–13. táján van: ilyenkor sötét égbolton óránként 50–100 meteor látható, vagyis a feladat 62 észlelése egy átlagos óra.

---

<!-- pdf-page-break -->

## 17.5 Feladatsor: Városi futóverseny

*(30 pont, ajánlott idő: 90 perc)*

A városi futóversenyen három távon, 5, 10 és 21 kilométeren lehetett indulni. A `run-results.csv` fájl (UTF-8, fejléccel, az elválasztó vessző) soronként egy futó adatait tartalmazza, rendezetlenül: a rajtszámot, a nevet, a nemet, a születési évet, a klub nevét, a távot kilométerben és a futott időt. Aki nem ért célba, annál az idő helyén a `feladta` szó áll. Akinek nincs klubja, annál a klub helyén `-` szerepel.

```text
Rajtszam,Nev,Nem,SzuletesiEv,Klub,Tav_km,Ido
119,Ungvári Ilka,nő,1990,-,10,0:59:16
163,Ungvári Botond,férfi,2003,Folyópart SE,5,0:22:37
```

Készítsen konzolos alkalmazást `RunningRace` néven, amely megoldja a következő feladatokat! A képernyőre írást igénylő részek előtt írja ki a feladat sorszámát! Egész számot kérő feladatnál feltételezheti, hogy a felhasználó számot ad meg.

1. Hozzon létre `Runner` osztályt a futó adatainak tárolására, és olvassa be a fájlt egy listába! Az osztály legyen képes jelezni, hogy a futó célba ért-e. **(4 pont)**
2. Írja ki, hány futó indult, és hány ért célba! **(2 pont)**
3. Írja ki távonként, a távok szerint növekvő sorrendben, hányan indultak, és hányan értek célba! **(3 pont)**
4. Kérjen be egy rajtszámot, és írja ki a futó nevét, távját és idejét! Ha a futó feladta a versenyt, vagy ilyen rajtszámú futó nem indult, a minta szerinti üzenet jelenjen meg! **(3 pont)**
5. Írja ki távonként és nemenként a győztes nevét és idejét! (Holtverseny egyik távon sem volt az első helyen.) **(4 pont)**
6. A tempó azt mutatja meg, hogy a futó átlagosan hány perc alatt tett meg egy kilométert. Írja ki a 10 kilométeren célba érők tempójának átlagát `perc:másodperc` alakban! **(3 pont)**
7. Írja ki a legfiatalabb célba érő születési évét és nevét! Ha többen is vannak, mindegyikük nevét írja ki, névsorban! **(2 pont)**
8. Mely kluboknak volt **több mint 10** célba érő futója? Írja ki a klub nevét, a célba érők számát és az általuk összesen lefutott kilométereket, a célba érők száma szerint csökkenő sorrendben! A klub nélküli futókat hagyja figyelmen kívül! **(3 pont)**
9. Volt-e olyan táv, amelyen minden induló célba ért? Ha igen, írja ki, melyik! Ha nem volt, azt is írja ki! **(2 pont)**
10. Készítse el a `top3.txt` fájlt a minta szerint: távonként és nemenként az első három helyezett neve és ideje! **(4 pont)**

**Minta kimenet:**

```text
2. feladat: 64 futó indult, 59 ért célba.
3. feladat:
     5 km: 22 induló, 22 célba érő
    10 km: 34 induló, 30 célba érő
    21 km: 8 induló, 7 célba érő
4. feladat: Kérem a rajtszámot: «119»
    Ungvári Ilka, 10 km, ideje: 0:59:16
5. feladat:
     5 km, férfi: Ungvári Botond (0:22:37)
     5 km, nő: Ungvári Liza (0:22:44)
    10 km, férfi: Kelemen Simon (0:46:41)
    10 km, nő: Temesi Flóra (0:50:36)
    21 km, férfi: Nyerges Lóránt (1:49:14)
    21 km, nő: Derzsi Zsófia (1:42:45)
6. feladat: Az átlagos tempó 10 km-en: 5:36 perc/km
7. feladat: A legfiatalabb célba érők (2012): Lengyel Farkas, Lengyel Rita
8. feladat:
    Kék Futócipő: 13 fő, összesen 125 km
    Hegyi Zergék: 11 fő, összesen 107 km
9. feladat: Mindenki célba ért: 5 km
10. feladat: top3.txt
```

A `top3.txt` eleje:

```text
5 km, férfi
1. Ungvári Botond 0:22:37
2. Hajnal Endre 0:25:33
3. Ormos Nándor 0:25:38
5 km, nő
1. Ungvári Liza 0:22:44
```

**Ellenőrizd (ha kész vagy):**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| 4. feladat: `140`, majd `999` | `Zádor Nóra, 10 km, feladta a versenyt`, illetve `Ilyen rajtszámú futó nem indult.` |
| 3. feladat összegei | 22 + 34 + 8 = 64 induló, 22 + 30 + 7 = 59 célba érő |
| Az 5. feladatban az összes futóból választasz, nem a célba érőkből | 10 km-en mindkét nemnél, 21 km-en a férfiaknál `0:00:00` idővel az nyer, aki **feladta**: a be nem állított `TimeSpan` értéke nulla |
| `TimeSpan.Parse` a `feladta` szóra | `FormatException: String 'feladta' was not recognized as a valid TimeSpan.` |
| A `top3.txt` | 24 sor: hat fejléc, mindegyik alatt három név |

---

## 17.6 Feladatsor: Csomagautomata

*(30 pont, ajánlott idő: 90 perc)*

Egy csomagautomatába két hétig érkeztek csomagok. A `parcels.csv` fájl (UTF-8, fejléccel, az elválasztó pontosvessző) soronként egy csomag adatait tartalmazza, az érkezés sorrendjében: az azonosítót, az érkezés és az átvétel időpontját, a méretet (`S`, `M` vagy `L`) és az utánvét összegét. Ha a csomagot még nem vették át, az átvétel mezője **üres**. Ha a csomagért nem kell fizetni, az utánvét 0.

```text
Csomagszam;Erkezett;Atveve;Meret;Utanvet_Ft
CS001;2026-11-02 08:05;2026-11-03 15:28;M;0
CS079;2026-11-14 07:14;;M;24990
```

Készítsen konzolos alkalmazást `ParcelLocker` néven, amely megoldja a következő feladatokat! A képernyőre írást igénylő részek előtt írja ki a feladat sorszámát!

1. Hozzon létre `Parcel` osztályt a csomag adatainak tárolására, és olvassa be a fájlt egy listába! Az osztály tudja megmondani, átvették-e a csomagot, és mennyi ideig várt az átvételre. **(4 pont)**
2. Írja ki a csomagok számát és az első csomag érkezésének időpontját! **(2 pont)**
3. Hány csomag vár még átvételre? **(1 pont)**
4. Átlagosan hány órát vártak az átvett csomagok? Egy tizedesjegyre kerekítve írja ki! **(3 pont)**
5. Melyik csomag várt a legtovább az átvételre, és hány órát? **(2 pont)**
6. Írja ki méretenként, `S`, `M`, `L` sorrendben, a csomagok számát és az utánvétek összegét! **(3 pont)**
7. Kérjen be egy napot `éééé-hh-nn` alakban, és írja ki, aznap hány csomag érkezett, és hányat vettek át! **(3 pont)**
8. A csomagokat 72 órán belül kell átvenni. Hány csomagot vettek át ennél **később**, melyek ezek, és az átvett csomagok hány százalékát teszik ki? **(4 pont)**
9. Legfeljebb hány csomag volt egyszerre az automatában, és mikor fordult ez elő először? (Elég az érkezések pillanatát vizsgálni.) **(4 pont)**
10. Készítse el az `hourly-arrivals.txt` fájlt: óránként egy sor, benne annyi `#` jel, ahány csomag abban az órában érkezett (a két hét alatt összesen), a sor végén a darabszámmal! **(4 pont)**

**Minta kimenet:**

```text
2. feladat: 80 csomag, az első érkezése: 2026. 11. 02. 08:05
3. feladat: Átvételre vár: 11 csomag
4. feladat: Az átlagos várakozás: 36,4 óra
5. feladat: A legtovább a CS041 csomag várt: 96 óra
6. feladat:
    S: 27 csomag, utánvét összesen: 161 850 Ft
    M: 33 csomag, utánvét összesen: 284 780 Ft
    L: 20 csomag, utánvét összesen: 134 390 Ft
7. feladat: Kérem a napot (éééé-hh-nn): «2026-11-05»
    Érkezett: 5 csomag, átvettek: 9 csomagot
8. feladat: Határidő után vették át: 2 csomag (CS026, CS041), az átvett csomagok 2,9%-a
9. feladat: Egyszerre legfeljebb 15 csomag volt az automatában, először: 11. 13. 18:34
10. feladat: hourly-arrivals.txt
```

Az `hourly-arrivals.txt` eleje:

```text
07:00 ############## 14
08:00 ##### 5
09:00 ### 3
```

**Ellenőrizd (ha kész vagy):**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| 6. feladat: a darabszámok összege | 27 + 33 + 20 = 80 |
| A `CS013` csomag pontosan 72 órát várt | a 8. feladatban **nem** késett; a `CS026` egy perccel lépte túl, ő igen |
| A 4. feladatban a `TotalHours` helyett `Hours` | 10,2: a `Hours` csak a napokon felüli órákat adja (0–23), a teljes időtartamot a `TotalHours` |
| A 4. feladatban az összes csomaggal számolsz | értelmetlen, nagy negatív szám: az át nem vett csomagnál az átvétel ideje 0001. január 1. |
| Az üres mezőre `DateTime.Parse` | `FormatException: String '' was not recognized as a valid DateTime.` |
| A 7. feladatban `p.Arrived == day` a `p.Arrived.Date == day` helyett | 0 csomag: a bekért nap 0:00 órát jelent, pontosan éjfélkor pedig nem jött csomag |
| Az `hourly-arrivals.txt` | 12 sor, a darabszámok összege 80 |

---

## Milyen kérdésre mi a válasz?

| A kérdés így szól | Az eszköz | Hol volt? |
|---|---|---|
| Hány… van / volt? | `Count(feltétel)`, illetve a lista `Count` tulajdonsága | 12.1 |
| Mennyi összesen, átlagosan? | `Sum`, `Average` | 12.2, 12.4 |
| Melyik a legnagyobb, legkorábbi…? | `MaxBy`, `MinBy`; holtversenynél `Max`, majd `Where` | 12.3 |
| Van-e olyan…? Mindegyik…? | `Any`, `All` | 13.1 |
| Kérjen be egy…, és írja ki az adatait! | `FirstOrDefault`, utána `is null` | 13.4 |
| Sorolja fel azokat, amelyek… | `Where`, szükség szerint `OrderBy` | 14.1, 14.4 |
| Milyen különböző… vannak? | `Select`, `Distinct` | 14.3 |
| Az első három… | `OrderBy`, **utána** `Take(3)` | 14.5 |
| …-nként hány, mennyi? | `GroupBy` | 16.2, 16.3 |
| Többször keres egy kulcsra | `Dictionary`, `TryGetValue` | 3.7, 16.1, 17.2 |
| Mikor érte el, mikor fogyott el? | futó összeg, `foreach` | 17.1 |
| Egymás után, két… között | rendezés, majd `for` ciklus indexszel | 17.4 |
| Egyszerre legfeljebb hány? | minden időpontban `Count`, közülük a legnagyobb | 17.6 |
| Melyik van mindkettőben? Melyik csak az egyikben? | `Intersect`, `Except` (ha a 15. fejezetet is tanultad) | 15.1 |

## Összefoglalás

- Előbb a kérdések, utána az adatfájl, utána az osztály. A típusokat a kérdések döntik el.
- Beolvasás után ellenőrizd a darabszámot; minden megoldott kérdés után futtass.
- **Hiányzó adat** (üres mező, `-`, `feladta`): a beolvasáskor ismerd fel, jelöld az objektumban egy `bool` tulajdonsággal, és számolás előtt válogasd ki azokat, amelyeknél van adat.
- Futó összeghez és szomszédos elemekhez ciklus kell; a szomszédokhoz előtte rendezés is.
- Szótár, ha többször keresel kulcs szerint. Az értéke lista is lehet.
- Időtartamnál `TotalHours`, `TotalMinutes` a teljes idő; `Hours`, `Minutes` csak egy része.
- Két szempont együtt: összetett kulcs, `new { r.Plate, r.Time.Date }`.

A fejezet mintái egy programban:

```csharp
#nullable disable
string[] lines =
[
    "2026-12-01 07:40;Kati;32", "2026-12-01 16:05;Kati;28", "2026-12-01 09:15;Bence;45",
    "2026-12-02 08:00;Bence;", "2026-12-02 07:55;Kati;35", "2026-12-03 18:20;Bence;50",
];

List<Ride> rides = [];
foreach (string line in lines)                                  // 1. beolvasás, a hiányzó adat jelölésével
{
    string[] parts = line.Split(';');
    rides.Add(new Ride
    {
        Start = DateTime.Parse(parts[0]),
        Name = parts[1],
        HasArrived = parts[2] != "",
        Minutes = parts[2] == "" ? 0 : int.Parse(parts[2]),
    });
}
var arrived = rides.Where(r => r.HasArrived).ToList();          // 2. amiből számolni lehet, egyszer kiválogatva
double averageMinutes = arrived.Average(r => r.Minutes);
Console.WriteLine($"{rides.Count} indulás, {arrived.Count} érkezés, átlagosan {averageMinutes:F1} perc");

foreach (var g in rides.GroupBy(r => r.Start.Date).OrderBy(g => g.Key))         // 3. naponként
{
    Console.WriteLine($"{g.Key:MM. dd.}: {g.Count()} indulás, az első: {g.MinBy(r => r.Start).Name}");
}

var sameDay = rides.GroupBy(r => new { r.Name, r.Start.Date }).Where(g => g.Count() > 1);   // 4. egy ember, egy nap
foreach (var g in sameDay)
{
    Console.WriteLine($"{g.Key.Name} egy napon többször indult: {g.Key.Date:MM. dd.}");
}

int total = 0;                                                  // 5. futó összeg: hol lépi át a 100 percet?
foreach (Ride ride in arrived.OrderBy(r => r.Start))
{
    if (total < 100 && total + ride.Minutes >= 100)
    {
        Console.WriteLine($"A 100. perc: {ride.Start:MM. dd. HH:mm}, {ride.Name}");
    }
    total += ride.Minutes;
}

var sorted = rides.OrderBy(r => r.Start).ToList();              // 6. szomszédok: a leghosszabb szünet
TimeSpan longest = TimeSpan.Zero;
for (int i = 1; i < sorted.Count; i++)
{
    TimeSpan gap = sorted[i].Start - sorted[i - 1].Start;
    if (gap > longest)
    {
        longest = gap;
    }
}
Console.WriteLine($"A leghosszabb szünet: {longest.TotalHours:F1} óra");

class Ride             // a rövidség kedvéért itt egy fájlban
{
    public DateTime Start { get; set; }
    public string Name { get; set; }
    public bool HasArrived { get; set; }
    public int Minutes { get; set; }
}
```

A kimenete:

```text
6 indulás, 5 érkezés, átlagosan 38,0 perc
12. 01.: 3 indulás, az első: Kati
12. 02.: 2 indulás, az első: Kati
12. 03.: 1 indulás, az első: Bence
Kati egy napon többször indult: 12. 01.
A 100. perc: 12. 01. 16:05, Kati
A leghosszabb szünet: 34,3 óra
```

## Mit ír ki?

Előbb gondold végig papíron, utána futtasd le. A hosszú láncokat balról jobbra, lépésenként kövesd: mi van a kezedben az egyes hívások után?

**1.** Számok és szavak:

```csharp
#nullable disable
int[] numbers = [12, 7, 30, 7, 18, 25, 12, 3];
string[] words = ["körte", "alma", "kivi", "banán", "áfonya", "kajszi"];

Console.WriteLine($"A: {string.Join(" ", numbers.OrderByDescending(n => n).Take(3))}");
Console.WriteLine($"B: {string.Join(" ", numbers.Take(3).OrderByDescending(n => n))}");
Console.WriteLine($"C: {numbers.Where(n => n > 10).Average()}");
Console.WriteLine($"D: {numbers.Sum() / numbers.Length} {numbers.Average()}");
var byInitial = words.GroupBy(w => w[0]).Where(g => g.Count() > 1);
Console.WriteLine($"E: {string.Join(" ", byInitial.Select(g => $"{g.Key}:{g.MaxBy(w => w.Length)}"))}");
Console.WriteLine($"F: {string.Join(" ", numbers.Distinct().Where(n => numbers.Count(x => x == n) == 2))}");
string firstSz = words.FirstOrDefault(w => w.StartsWith("sz"));
Console.WriteLine($"G: {words.Where(w => w.Length > 10).Sum(w => w.Length)} {firstSz is null}");

int[] sorted = [.. numbers.Order()];
int closest = int.MaxValue;
for (int i = 1; i < sorted.Length; i++)
{
    closest = Math.Min(closest, sorted[i] - sorted[i - 1]);
}
Console.WriteLine($"H: {closest}");
```

**2.** Hiányzó adat, futó összeg, szomszédok. Bence második köréhez nincs mért idő, ezt jelzi a 0.

```csharp
#nullable disable
List<Lap> laps =
[
    new Lap { Runner = "Anna", Round = 1, Seconds = 55 },
    new Lap { Runner = "Bence", Round = 1, Seconds = 58 },
    new Lap { Runner = "Csilla", Round = 1, Seconds = 70 },
    new Lap { Runner = "Anna", Round = 2, Seconds = 65 },
    new Lap { Runner = "Bence", Round = 2, Seconds = 0 },       // nincs mért idő
    new Lap { Runner = "Csilla", Round = 2, Seconds = 61 },
];
var timed = laps.Where(l => l.HasTime).ToList();

Console.WriteLine($"A: {laps.Count} {timed.Count}");
Console.WriteLine($"B: {laps.Min(l => l.Seconds)} {timed.Min(l => l.Seconds)}");
Console.WriteLine($"C: {laps.Average(l => l.Seconds):F1} {timed.Average(l => l.Seconds):F1}");

var complete = laps.GroupBy(l => l.Runner).Where(g => g.All(l => l.HasTime));
Console.WriteLine($"D: {string.Join(" ", complete.Select(g => g.Key))}");

var sums = timed.GroupBy(l => l.Runner).Select(g => $"{g.Key}:{g.Sum(l => l.Seconds)}");
Console.WriteLine($"E: {string.Join(" ", sums)}");

TimeSpan total = TimeSpan.FromSeconds(timed.Sum(l => l.Seconds));
Console.WriteLine($"F: {total.Minutes} {total.Seconds} {total.TotalMinutes:F2}");

int running = 0;
string passed = "";
foreach (Lap lap in timed)
{
    if (running < 180 && running + lap.Seconds >= 180)
    {
        passed = $"{lap.Runner}/{lap.Round}";
    }
    running += lap.Seconds;
}
Console.WriteLine($"G: {passed} {running}");

var sorted = timed.OrderBy(l => l.Seconds).ToList();
int biggest = 0;
for (int i = 1; i < sorted.Count; i++)
{
    biggest = Math.Max(biggest, sorted[i].Seconds - sorted[i - 1].Seconds);
}
Console.WriteLine($"H: {biggest} {sorted[0].Runner} {sorted[^1].Runner}");

var fastest = timed.GroupBy(l => l.Round).Select(g => $"{g.Key}:{g.MinBy(l => l.Seconds).Runner}");
Console.WriteLine($"I: {string.Join(" ", fastest)}");

var best = timed.GroupBy(l => l.Runner).Select(g => new { Runner = g.Key, Best = g.Min(l => l.Seconds) });
Console.WriteLine($"J: {string.Join(" ", best.OrderByDescending(b => b.Best).Select(b => $"{b.Runner}:{b.Best}"))}");

class Lap              // a rövidség kedvéért itt egy fájlban
{
    public string Runner { get; set; }
    public int Round { get; set; }
    public int Seconds { get; set; }
    public bool HasTime => Seconds > 0;
}
```

Ha a tíz sorral megvagy: mely sorok változnának, ha a hiányzó időt 0 helyett −1 jelölné, és a `HasTime` ugyanaz maradna?

## Kapott program: versenyjegyzőkönyv

A `ch17-contest-report.cs` fájl a jegyzet `given-programs` mappájában van, a 17.2 feladat `Contestant` osztálya és adatfájlja kell hozzá. Ezt a programot egy társad írta. **Lefordul és hiba nélkül lefut, mégis több sora rossz eredményt ír ki.** Az ilyen hibát nem a fordító találja meg, hanem az, aki tudja, mit kellene látnia. A program eleje a szokásos beolvasás (az hibátlan), itt csak az utána következő részt látod.

```csharp
double average = contestants.Sum(c => c.Points) / contestants.Count;
Console.WriteLine($"Átlagos pontszám: {average:F1}");

int strong = contestants.Count(c => c.Points > 80);
Console.WriteLine($"Legalább 80 pontot ért el: {strong} fő");

Console.WriteLine("A három legjobb:");
foreach (Contestant c in contestants.Take(3).OrderByDescending(c => c.Points))
{
    Console.WriteLine($"  {c.Name} ({c.Language}): {c.Points} pont");
}

Console.WriteLine("Legalább 4 versenyző választotta:");
foreach (var g in contestants.Where(c => c.Points >= 4).GroupBy(c => c.Language))
{
    Console.WriteLine($"  {g.Key}: {g.Count()} fő");
}

var csharp = contestants.Where(c => c.Language == "C#").ToList();
Console.WriteLine($"A C#-osok átlaga: {csharp.Average(c => c.Points):F1} pont");
```

**Előbb értsd meg:**

1. Futtasd le, és a kimenet alapján írd össze, melyik sorok gyanúsak, **mielőtt** a kódot elemeznéd. Melyik eredményről látszik első ránézésre, hogy nem lehet jó?
2. Négy hiba van benne. Mindegyiknél fogalmazd meg egy mondatban: mit akart kiszámolni, és mit számol ki valójában?

**Módosítsd:**

1. Javítsd ki a négy hibát.
2. A három legjobbnál a holtverseny miatt többen is odaférnek: írj ki mindenkit, akinek a pontszáma eléri a harmadik helyezettét.
3. Írd ki 20 pontos sávonként a versenyzők számát (a kulcs `c.Points / 20`).
4. Mely nyelvek átlaga jobb, mint az összes versenyző átlaga? Az átlag szerint csökkenő sorrendben.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Az eredeti program | átlag 61,0; 12 fő; a három legjobb között egy 24 pontos versenyző; a „legalább 4” listán 1 fős nyelvek is |
| A javított program | átlag 61,3; 13 fő; Ungvári Csilla 93, Kelemen Rita 91, Hajnal Simon 91; négy nyelv: Python, C#, C++, Java |
| Az utolsó sor (a C#-osok átlaga) | 69,1 mindkét változatban: ez a sor eredetileg is jó volt |
| Holtversennyel | négy név: a három fenti és Derzsi Endre (91) |
| Pontsávok | 20–39: 8 fő; 40–59: 11 fő; 60–79: 7 fő; 80–99: 13 fő |
| Az átlagnál jobb nyelvek | JavaScript 69,7; C# 69,1; C++ 63,8; Rust 62,0 |

## Gyakorló feladatok

Az 1–7. feladat új kérdés a fejezet adataihoz, a 8. és a 9. feladat egy-egy önálló feladatsor.

1. **Tankolás: hűséges vevők és forgalmas órák.** Melyik autó tankolt a legtöbbször? Kik azok, akik mindkét hónapban legalább kétszer jártak a kútnál? Írd ki óránként is a tankolások számát, de csak azokat az órákat, amikor legalább öt tankolás volt.
2. **Verseny: csapatverseny.** Nyelvenként a három legjobb pontszám összege adja a csapat eredményét. Csak azok a nyelvek indulnak, ahol van legalább három versenyző. Ki nyer?
3. **Meteorok: tízpercenként.** Írd ki tízperces szakaszonként az észlelések számát, és a szakasz első és utolsó észlelését.
4. **Futóverseny: korosztályok.** Junior 20 év alatt, felnőtt 20–39, szenior 40 évtől (2026-ban). Korosztályonként az indulók száma és a 10 km-es átlagidő.
5. **Futóverseny: párosítás.** Kérj be két rajtszámot. Ha mindketten ugyanazon a távon értek célba, írd ki, ki volt a gyorsabb, és mennyivel; különben írd ki, miért nem hasonlíthatók össze.
6. **Csomagautomata: díj.** Aki 72 órán túl veszi át a csomagját, minden **megkezdett** többletnapért 500 forintot fizet. Írd ki csomagonként a díjat és az összes bevételt. (A `CS026` egy percet késett: 500 Ft. A `CS041` pontosan 24 órát: szintén 500 Ft.)
7. **Csomagautomata: hétköznap és hétvége.** Átlagosan naponta hány csomag érkezett hétköznap, és hány hétvégén? (Vigyázz: a napok számával kell osztani, nem a csomagokéval.)
8. **Vasút (12. fejezet).** A `trains.csv` alapján készíts teljes jelentést: típusonként a járatok száma, a pontosan indulók aránya, a legnagyobb késés; a jelentés kerüljön a `train-report.txt` fájlba.
9. **Írj feladatsort!** Válassz egy adatfájlt a `data` mappából, írj hozzá hat kérdést pontszámokkal és minta kimenettel, oldd meg, majd cseréljétek ki a padtársaddal. Az a jó feladat, amelyik után nem kell visszakérdezni.
10. **Keresd meg!** A dátum és az idő kiírásában a formátum betűinek kis- és nagybetűs alakja mást jelent. Keresd meg a Microsoft Learn oldalán az egyéni dátum- és időformátumok leírását (*Custom date and time format strings*): mi a különbség a `HH` és a `hh`, az `MM` és az `mm`, a `ddd` és a `dddd` között? Mit ír ki a `{t:HH:MM}` egy augusztusi estén 23:05-kor? Nézd meg a `TimeSpan` formátumait is (*Custom TimeSpan format strings*): miért kell a kettőspont elé fordított perjel (`mm\\:ss`), és mit mutat a `hh\\:mm` egy 26 órás időtartamnál?

> **Vizsgaszemmel.** A hosszú feladatsor nem nehezebb kérdésekből áll, csak többből; itt főleg az idő és a figyelem dönt.
>
> - **A beolvasás mindent eldönt.** Ha elakadsz vele, ideiglenesen vegyél fel kézzel három-négy objektumot a listába, és haladj a kérdésekkel: így legalább azok elkészülnek.
> - **Fordítható állapotban mentsd.** Ami nem fordul le, azt tedd megjegyzésbe, mielőtt továbblépsz.
> - **A feltételek szavai számítanak:** „több mint 10” (`>`), „legalább 10” (`>=`), „később, mint” (`>`), „legfeljebb” (`<=`).
> - **A hiányzó adat csapda.** Nézd végig a fájlt: van-e üres mező, `-` vagy szöveg a szám helyén?
> - **Ne ragadj le.** Ha egy kérdésen tíz perce nem jutsz előre, hagyd ott egy megjegyzéssel, és térj vissza a végén.
> - **A mintát kövesd,** ne a saját ízlésed: sorszám, szöveg, tizedesjegyek, sorrend.

<!-- pdf-page-break -->

# 18 – Egységbe zárás: az objektum vigyáz az adataira

| | |
|---|---|
| **Témakör** | az objektumorientált programozás eredete és három alapelve; egységbe zárás (encapsulation): adat és művelet egy helyen; metódus, amely másik példányt kap; mező, `private`, `private set`; tulajdonság ellenőrzéssel (`get`, `set`, `value`); csak olvasható adatok, változtathatatlan objektum; privát segédmetódus |
| **Előfeltétel** | 08. fejezet: osztály, tulajdonság, konstruktor, `ToString`; 10. fejezet: `try`–`catch`, `throw`; 11. fejezet: érték- és referenciatípus; a 18.5 feladathoz 09. fejezet (fájl beolvasása) és 13. fejezet (`FirstOrDefault`) |
| **Törzsfeladatok** | 18.1, 18.2, 18.3, 18.4, 18.5 |
| **Becsült idő** | kb. 9 tanóra |
| **Forrás** | a 18.1 és a 18.2 feladat Molnár Judit Zita feladatai és gyűjtései alapján készült |

A 08. fejezet óta írsz osztályokat, de azok eddig főleg adatot tartottak: összefogták, ami egy termékről vagy egy vonatról tudható, a program többi része pedig szabadon olvasta és írta az adataikat. A jegyzet következő hét fejezete arról szól, hogyan lesz az osztályból **önálló, felelős egység**: olyan objektum, amely maga vigyáz az adataira, és amelytől a program többi része csak kér valamit. Ez az **objektumorientált programozás** (object-oriented programming, röviden OOP). Mielőtt belevágsz, érdemes tudni, honnan jön, és miért így dolgozik ma a szakma nagy része.

**Honnan jön?** Az 1960-as évek végére a számítógépek sokkal erősebbek lettek, és a rájuk írt programok nagyobbra nőttek, mint amekkorát az addigi módszerekkel kézben lehetett tartani. A nagy szoftverek később készültek el és többe kerültek a tervezettnél, sok volt bennük a hiba, és alig lehetett őket módosítani. 1968-ban a NATO Garmischban (Németország) rendezett szoftverfejlesztési konferenciáján a jelenség nevet is kapott: **szoftverválság** (software crisis).

Gondold végig, mi a nehéz egy nagy programban. Ha egy adatot a program bármelyik sora átírhat, akkor egy hibás érték okát az egész programban kell keresni. Ha egy számítás tíz helyen van leírva, a szabály változásakor tíz helyen kell átírni, és egy biztosan kimarad. Néhány száz sornál ez még fejben tartható, több tízezer sornál már nem.

A válasz egyik fele Norvégiából érkezett. Ole-Johan Dahl és Kristen Nygaard az oslói Norvég Számítóközpontban szimulációk írására tervezett nyelvet, vagyis olyan programokhoz, amelyek a valóság működését utánozzák. Az 1967-es **Simula 67** nyelvben jelent meg először az osztály, az objektum és az öröklődés. A gondolat lényege: a program minden „szereplőjének” legyen saját egysége, amelyben együtt vannak az adatai és a rajtuk végezhető műveletek.

Magát az „objektumorientált” szót Alan Kay amerikai számítógéptudós használta először, 1967 táján. Kay később a Xerox kutatóközpontjában (PARC) a munkatársaival megalkotta a **Smalltalk** nyelvet (az első változata 1972-ben készült el), amely a későbbi objektumorientált nyelvek szinte mindegyikére hatott. A Simula és a Smalltalk nyomán született a C++ (1983), a Java (1995) és 2000-ben a C# is.

**Miért dolgozik így ma is a szakma nagy része?**

- A nagy program kisebb, önálló részekre bontható, és egy részt úgy lehet használni, hogy nem kell ismerni a belsejét. Te is így használod a `List<T>`, a `Random` vagy a `StreamReader` osztályt: nem tudod, mi van bennük, csak azt, mit lehet tőlük kérni.
- Egy rész belseje kijavítható vagy kicserélhető úgy, hogy a program többi részéhez nem kell hozzányúlni.
- Egy szabály egyetlen helyen áll: abban az osztályban, amelyikre vonatkozik.
- Többen dolgozhatnak ugyanazon a programon, mert mindenki a saját osztályaiért felel.
- A kész osztályok újra felhasználhatók. A .NET maga is több ezer kész osztály; az ablakos programokban (Windows Forms) minden gomb és szövegmező egy-egy objektum.

Az objektumorientált programozás nem az egyetlen jó módszer, és nem mindenre ez a legjobb. A LINQ, amellyel az előző hat fejezetben dolgoztál, a funkcionális programozás ötleteire épül, és a mai C# mindkét világból merít. Nagy programot viszont ma is többnyire osztályokból építenek, és a vizsga konzolos feladata is jellemzően saját osztályt kér.

**A három alapelv.** Az objektumorientált programozást három alapelvvel szokás leírni. A következő fejezetek ezeket veszik sorra:

| Alapelv | Mit jelent? | Fejezet |
|---|---|---|
| **egységbe zárás** (encapsulation) | az adat és a rajta dolgozó műveletek egy egységben vannak, és az objektum belső adataihoz kívülről csak az objektum engedélyével lehet hozzáférni | 18–19 |
| **öröklődés** (inheritance) | egy osztály átveheti egy másik osztály adatait és műveleteit, és kiegészítheti őket | 21–22 |
| **polimorfizmus** (többalakúság, polymorphism) | ugyanarra a kérésre a különböző típusú objektumok a maguk módján válaszolnak | 23–24 |

A 20. fejezet közben arról szól, ami nem egy-egy objektumhoz, hanem az egész osztályhoz tartozik (statikus tagok).

> **Háttér: sejtek és üzenetek**
>
> Alan Kay eredetileg biológiát és matematikát tanult, és az objektumokat az élő sejtekhez hasonlította, vagy hálózatba kötött, önálló számítógépekhez: mindegyik zárt egység, a belsejébe kívülről nem lehet belenyúlni, és csak üzenetekkel érintkeznek egymással. Egy 2003-ban írt levelében így foglalta össze, mit jelent számára az objektumorientált programozás: üzenetküldést; az állapot helyi megőrzését, védelmét és elrejtését; és azt, hogy minden a lehető legkésőbb, futás közben dőljön el.
>
> A C# szóhasználatában az üzenet a metódushívás: a `sim.TopUp(5000)` megkéri a kártyát, hogy töltse fel magát, és a kártya dönti el, megteszi-e. Kay második gondolata az egységbe zárás, ennek a fejezetnek a témája; a harmadikról a polimorfizmus szól (23. fejezet).

**Olvasnivaló a fejezethez** (csharptutorial.hu, *Helló C#! Helló Világ!*): [Osztály létrehozása](https://csharptutorial.hu/docs/hellovilag-hellocsharp/5-osztalyok-objektumok/osztaly-letrehozasa/), [Tulajdonságok](https://csharptutorial.hu/docs/hellovilag-hellocsharp/5-osztalyok-objektumok/tulajdonsagok/), [Konstruktor, példányosítás](https://csharptutorial.hu/docs/hellovilag-hellocsharp/5-osztalyok-objektumok/metodusok-konstruktor-peldanyositas/), [Elérés és jelentés módosítók](https://csharptutorial.hu/docs/hellovilag-hellocsharp/5-osztalyok-objektumok/eleres-es-jelentes-modositok/).

**Egy osztály, egy fájl.** A feladatokban a főprogram a `Program.cs` fájlban van, minden osztály a saját fájljában (8.1). A fájlok első sora továbbra is `#nullable disable`.

---

## 18.1 Edzőpárok

**Cél:** a kosárlabdaedzésen párokban gyakorolnak. Egy párba két olyan sportoló kerülhet, akiknek a kora legfeljebb 2 évvel tér el, és azonos a termetük. A program két sportoló adatait kéri be, és eldönti, egy párba kerülhetnek-e. A kort, a termetet és a döntést nem a főprogram számolja ki: a sportoló objektumtól kell megkérdezni.

**Minta kimenet:**

```text
1. sportoló
  Név: «Kovács Dóra»
  Születési év: «2009»
  Magasság (cm): «172»
2. sportoló
  Név: «Szabó Áron»
  Születési év: «2011»
  Magasság (cm): «179»
Kovács Dóra: 17 éves, átlagos
Szabó Áron: 15 éves, átlagos
Egy párba kerülhetnek.
```

> **Új elem: az adat és a művelet egy helyen; metódus, amely egy másik példányt kap**
>
> Az egységbe zárás első fele: ami egy sportolóról **tudható** (adat), és ami róla **kiszámolható vagy eldönthető** (művelet), ugyanabban az osztályban van. Az osztály metódusát a 8.3 feladatból ismered; az új az, hogy a metódus megkaphat egy **másik, ugyanolyan típusú** objektumot is:
>
> ```csharp
> public bool CanPairWith(Person other, int year) =>
>     Math.Abs(AgeIn(year) - other.AgeIn(year)) <= 2
>     && HeightCategory() == other.HeightCategory();
> ```
>
> - A hívás: `first.CanPairWith(second, CurrentYear)`. A metóduson belül a saját adatokat és metódusokat a nevükkel éred el (`AgeIn(year)`: ez a `first` kora), a másikét a paraméteren át (`other.AgeIn(year)`: ez a `second` kora).
> - A `=>` jelet a számított tulajdonságnál láttad (8.3). Metódusnál ugyanazt jelenti: a törzs egyetlen kifejezés, és annak az értéke az eredmény. Ugyanaz, mint a `{ return …; }` törzs.
> - A szabály (legfeljebb 2 év, azonos termet) egyetlen helyen áll. Ha az edző 3 évre módosítja, csak ezt a metódust kell átírni, akárhány helyen használja a program.
>
> Bővebben: [kifejezéstörzsű tagok](https://learn.microsoft.com/dotnet/csharp/programming-guide/statements-expressions-operators/expression-bodied-members)

**Működés:**

1. Készíts `Person` osztályt: `Name`, `BirthYear`, `HeightCm` tulajdonság (csak olvasható, a konstruktor állítja be).
2. `AgeIn(int year)`: a sportoló kora az adott évben. Azért metódus és nem számított tulajdonság, mert kell hozzá egy külső adat: az év.
3. `HeightCategory()`: `alacsony` (legfeljebb 160 cm), `átlagos` (161–179 cm), `magas` (legalább 180 cm). Használj `switch` kifejezést.
4. `CanPairWith(Person other, int year)`: a fenti szabály.
5. A főprogramban egy **saját metódus** kérje be egy sportoló adatait, és adjon vissza egy `Person` objektumot. Kétszer hívd meg.
6. Írd ki mindkét sportoló korát és termetét, majd a döntést. Az aktuális év legyen konstans (`const int CurrentYear = 2026;`).

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A minta adatai | `Egy párba kerülhetnek.` |
| 2009, 172 cm és 2012, 175 cm | `Nem kerülhetnek egy párba.` (3 év a különbség) |
| 2009, 180 cm és 2011, 179 cm | `Nem kerülhetnek egy párba.` (`magas` és `átlagos`) |
| 2009, 160 cm és 2011, 161 cm | `alacsony` és `átlagos`: nem kerülhetnek egy párba |
| A minta két sportolója fordított sorrendben | ugyanaz a döntés: a `first.CanPairWith(second, …)` és a `second.CanPairWith(first, …)` eredménye mindig egyezik |

**Továbbfejlesztési lehetőségek:**

- Hibás bemenetre (nem szám, 100 cm alatti magasság, jövőbeli év) kérje be újra az adatot (`int.TryParse`, `do`–`while`).
- Kérj be öt sportolót egy listába, és írd ki az összes lehetséges párt.

---

## 18.2 SIM-kártya

**Cél:** a SIM-kártya PIN-kódját és egyenlegét csak a kártya módosíthatja, és csak szabályosan. Háromszor egymás után elrontott PIN-kód után a kártya letilt.

**Minta kimenet:**

```text
SIM-kártya kezelő

[P] PIN-csere  [F] feltöltés  [E] egyenleg  [K] kilépés: «F»
Összeg (Ft): «5000»
Sikeres feltöltés. Egyenleg: 5000 Ft

[P] PIN-csere  [F] feltöltés  [E] egyenleg  [K] kilépés: «P»
Jelenlegi PIN: «0000»
Új PIN: «1234»
A PIN-kód megváltozott.

[P] PIN-csere  [F] feltöltés  [E] egyenleg  [K] kilépés: «E»
PIN: «1234»
Egyenleg: 5000 Ft

[P] PIN-csere  [F] feltöltés  [E] egyenleg  [K] kilépés: «K»
```

> **Új elem: mező, `private`, `private set`**
>
> <!-- pdf-breakable -->
>
> Az egységbe zárás második fele: az objektum belső adataihoz kívülről nem lehet közvetlenül hozzányúlni, csak az objektum metódusain át, és azok **ellenőriznek**. Aki a kártyát használja, annak nem kell tudnia, hogyan tárolja a kártya a PIN-kódot; elég azt tudnia, mit lehet tőle kérni.
>
> - **Mező** (field): az osztály saját változója. Az osztályon belül, de a metódusokon kívül áll, és az értékét az objektum addig őrzi, amíg az objektum létezik. Minden példánynak saját mezői vannak. A neve kisbetűvel kezdődik: `private string pin = "0000";`
> - **`private`:** a tag csak az osztályon belül látszik. A PIN-kódot kívülről sem olvasni, sem írni nem lehet.
> - **`{ get; private set; }`:** a tulajdonság kívülről olvasható, de csak az osztály metódusai írhatják. Az egyenleget bárki lekérdezheti, de csak a `TopUp` növelheti.
> - A számított tulajdonság (8.3) mezőből is számolhat: `public bool IsLocked => failedAttempts >= MaxAttempts;`. A konstans (8.5) is lehet privát: `private const int MaxAttempts = 3;`.
>
> ```csharp
> public bool TopUp(int amount)
> {
>     bool valid = amount > 0;
>     if (valid)
>     {
>         Balance += amount;
>     }
>     return valid;                    // rossz kérésre az objektum nem változik
> }
> ```
>
> - A metódus nem ír a konzolra: az eredményt adja vissza, a kiírás a főprogram dolga. Így ugyanaz az osztály egy ablakos programban is használható.
> - Írd be a főprogramba: `sim.` A felkínált listában csak a nyilvános tagok szerepelnek: `Balance`, `IsLocked`, `CheckPin`, `ChangePin`, `TopUp`. Ennyit kell ismernie annak, aki a kártyát használja.
> - Próbáld ki: `sim.Balance = 1000000;`, majd `sim.pin = "1111";`. A fordító egyiket sem engedi (`CS0272`, illetve `CS0122`), és ez így jó.
> - *Más nyelvben:* a JavaScriptben a kettőskereszttel kezdődő mező privát (`#pin`), és ezt a nyelv ott is betartatja. A Pythonban nincs `private`: az aláhúzással kezdődő név (`_pin`) csak megállapodás, a program kívülről ugyanúgy átírhatja.
>
> Bővebben: [hozzáférés-módosítók](https://learn.microsoft.com/dotnet/csharp/programming-guide/classes-and-structs/access-modifiers), [Elérés és jelentés módosítók](https://csharptutorial.hu/docs/hellovilag-hellocsharp/5-osztalyok-objektumok/eleres-es-jelentes-modositok/)

**Működés:**

1. `SimCard` osztály: a PIN-kód privát mező, kezdetben `0000`; egy másik privát mező számolja az egymás utáni hibás PIN-megadásokat. Az egyenleg (`Balance`) kívülről csak olvasható.
2. `CheckPin(string pinCode)`: igaz, ha jó a PIN-kód. Jó kódnál a hibaszámláló nullázódik, rossznál nő. Letiltott kártyán mindig hamis.
3. `ChangePin(string currentPin, string newPin)`: csak akkor cserél, ha a jelenlegi PIN-kód jó, és az új pontosan 4 számjegy.
4. `TopUp(int amount)`: csak pozitív összeget fogad el.
5. `IsLocked`: számított tulajdonság; igaz, ha a hibák száma elérte a hármat (`MaxAttempts` konstans).
6. A főprogram menüt ad (`P`, `F`, `E`, `K`), kis- és nagybetűt is elfogad, és addig fut, amíg `K`-t nem választanak. Az osztály egyik metódusa sem ír a konzolra.
7. Ha a kártya letilt, a program írja ki: `Háromszor hibás PIN. A kártya letiltva, csak a 112 hívható!`, és lépjen ki.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| `E`, PIN `0000` | `Egyenleg: 0 Ft` |
| `F`, `-3` | `Hibás összeg, nem történt feltöltés.`, az egyenleg nem változik |
| `F`, `abc` | ugyanez az üzenet, a program nem áll le |
| `P`, jó PIN, új PIN `12a4` | `Sikertelen PIN-csere.` |
| Kétszer rossz PIN, harmadszorra jó | a harmadik sikerül, a számláló újraindul |
| Háromszor egymás után rossz PIN (bármelyik menüpontban) | letiltó üzenet, a program kilép |
| `x` | `Ismeretlen művelet.` |

**Továbbfejlesztési lehetőségek:**

- `Call(int minutes)` metódus: percenként 30 Ft-ot von le, de csak akkor, ha van rá fedezet.
- Letiltás után egy 8 jegyű PUK-kód oldja fel a kártyát.

> **Háttér: amit nem látsz, azt nem tudod elrontani**
>
> Az egységbe zárás mögötti gondolatot David Parnas kanadai szoftvermérnök írta le 1972-ben, egy máig sokat idézett cikkben, amely arról szólt, milyen szempontok szerint érdemes egy nagy programot részekre (modulokra) bontani. A válasza az **információelrejtés** (information hiding): minden rész rejtse el a többi elől, **hogyan** dolgozik, és csak azt mutassa meg, **mit** lehet tőle kérni.
>
> Így működik körülötted szinte minden. Az autót kormánnyal és pedálokkal vezeted, és nem kell tudnod, benzinmotor vagy villanymotor van-e a motorháztető alatt; ha kicserélik, ugyanúgy vezetsz tovább. A `SimCard` kormánya és pedáljai a nyilvános tagok. Hogy a kártya a PIN-kódot szövegként vagy másként tárolja, az a kártya dolga, és bármikor megváltoztatható úgy, hogy a főprogramot nem kell átírni.

---

## 18.3 Termosztát

**Cél:** egy okostermosztát célhőmérsékletét a lakók állítják. A kiinduló osztályban a célhőmérséklet nyilvános **mező**: a program bármit beleírhat, egy elgépelés után 250 fokot is. Alakítsd át úgy, hogy a célhőmérséklet olyan tulajdonság legyen, amely csak 5 és 30 °C közötti értéket fogad el.

**A kiinduló program:**

```csharp
#nullable disable
class Thermostat
{
    public string room;
    public double temp = 21;
}
```

```csharp
#nullable disable
Thermostat thermostat = new();
thermostat.room = "nappali";
thermostat.temp = 250;                                  // elgépelés: 25,0 akart lenni
Console.WriteLine($"{thermostat.room}: a cél {thermostat.temp:F1} °C");
```

**Minta kimenet** (az átalakított program):

```text
nappali: 19,5 °C, a cél 21,0 °C, a fűtés megy
Új cél (°C, üres sor: vége): «250»
Elutasítva: a cél 5 és 30 °C közé essen.
Új cél (°C, üres sor: vége): «25»
nappali: 19,5 °C, a cél 25,0 °C, a fűtés megy
Új cél (°C, üres sor: vége): «huszonkettő»
Számot írj be.
Új cél (°C, üres sor: vége): «18,5»
nappali: 19,5 °C, a cél 18,5 °C, a fűtés áll
Új cél (°C, üres sor: vége): «»
A beállított cél: 18,5 °C
```

> **Új elem: tulajdonság ellenőrzéssel (`get`, `set`, `value`)**
>
> A `{ get; set; }` rövidítés: a fordító készít mögé egy rejtett mezőt, a `get` kiolvassa, a `set` beleírja. Ha a kettő közül bármelyiknek más dolga is van, kiírod a mezőt és a két részt:
>
> ```csharp
> private double target = 21;                     // a mező: itt van az adat
>
> public double Target                            // a tulajdonság: ezen át érik el
> {
>     get
>     {
>         return target;
>     }
>     set
>     {
>         if (value < MinTarget || value > MaxTarget)
>         {
>             throw new ArgumentOutOfRangeException(nameof(value), value, "Nem megengedett célhőmérséklet.");
>         }
>         target = value;
>     }
> }
> ```
>
> - A **`get`** akkor fut le, amikor a tulajdonságot kiolvasod (`thermostat.Target`): amit visszaad, az a tulajdonság értéke.
> - A **`set`** akkor fut le, amikor értéket adsz a tulajdonságnak (`thermostat.Target = 25;`). A kapott érték a **`value`** nevű, készen kapott paraméterben van.
> - Ha a `set` kivételt dob (10.3), a mező nem változik: a régi cél marad érvényben.
> - A mező és a tulajdonság neve csak a kezdőbetűben tér el: `target` a mező, `Target` a tulajdonság. A mezőhöz egyedül a `get` és a `set` nyúl; az osztály többi metódusa is a tulajdonságot használja, hogy az ellenőrzés mindig lefusson.
> - Kívülről mindebből semmi nem látszik: a `thermostat.Target = 25;` ugyanúgy néz ki, mint a `{ get; set; }` idején. Ezért írsz az osztályokba a 08. fejezet óta tulajdonságot, és nem nyilvános mezőt: az ellenőrzés később is beletehető úgy, hogy a program többi részét nem kell átírni.
>
> Bővebben: [tulajdonságok](https://learn.microsoft.com/dotnet/csharp/programming-guide/classes-and-structs/properties)

> **Jó tudni: mezőből tulajdonság a Visual Studióval**
>
> Állj a mező nevére, és válaszd az *Edit → Refactor → Encapsulate Field…* pontot (billentyűvel: Ctrl+R, majd Ctrl+E), vagy a csavarhúzó ikon (Ctrl + .) listájából az *Encapsulate field (and use property)* sort. A Visual Studio a mezőt privátra állítja, tulajdonságot ír mellé, és a program többi részében a mező nevét a tulajdonság nevére cseréli:
>
> ```csharp
> private double target = 21;
>
> public double Target { get => target; set => target = value; }
> ```
>
> A `get => target;` az egysoros `get` rövid alakja. Ez a tulajdonság még semmit nem ellenőriz, de a helye megvan: a `set` részt bontsd ki kapcsos zárójelek közé, és írd bele a vizsgálatot. Ez is refaktorálás (5.1): a program működése nem változott, csak a szerkezete.
>
> Bővebben: [Encapsulate Field](https://learn.microsoft.com/visualstudio/ide/reference/encapsulate-field)

**Működés:**

1. Készítsd el a kiinduló programot (az osztály külön fájlban), és futtasd: `nappali: a cél 250,0 °C`.
2. Nevezd át a `temp` mezőt `target` névre az átnevező eszközzel (1.2). A `room` mező helyett legyen csak olvasható `Room` tulajdonság, amelyet a konstruktor állít be.
3. A `target` mezőből készíts tulajdonságot a Visual Studióval (*Encapsulate Field*). Nézd meg, mi változott a `Program.cs` fájlban.
4. Írd meg a `set` ellenőrzését. A két határ nyilvános konstans legyen: `MinTarget` (5) és `MaxTarget` (30).
5. Új adat a mért hőmérséklet: `Current` (`{ get; set; }`), a kezdőértékét a konstruktor kapja. Az `IsHeating` számított tulajdonság: a fűtés akkor megy, ha a mért hőmérséklet a cél alatt van. Írj `ToString` metódust is.
6. A főprogram létrehozza a nappali termosztátját (19,5 °C), kiírja, majd üres sorig új célt kér. A beírt szöveget a `double.TryParse` alakítja számmá; az értékadás `try` blokkban áll. Az elutasítás üzenetében a két határ a konstansokból jön: `Thermostat.MinTarget`.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A kiinduló program | `nappali: a cél 250,0 °C` |
| `250` | `Elutasítva: a cél 5 és 30 °C közé essen.`; a cél 21,0 °C marad |
| `25`, majd `18,5` | a fűtés előbb `megy`, aztán `áll` (a mért érték 19,5 °C) |
| `5` és `30` | elfogadja: a határ még megengedett |
| `4,9` és `30,1` | elutasítja |
| `huszonkettő` | `Számot írj be.` |
| `thermostat.target = 250;` a főprogramban | fordítási hiba (`CS0122`): a mező már privát |
| A `set` végén `target = value;` helyett `Target = value;` | a program leáll: `Stack overflow.` A `set` önmagát hívja, vég nélkül (10.4) |

**Továbbfejlesztési lehetőségek:**

- A `Current` is ellenőrizzen: −50 és 60 °C közötti értéket fogadjon el.
- A termosztát fél fokonként állítható. A `set` a megengedett értéket kerekítse fél fokra (`Math.Round(value * 2) / 2`): a 21,3-ból 21,5 lesz. Itt a `set` nem elutasít, hanem igazít. Melyik megoldás mikor jobb?

---

## 18.4 Számlák

**Cél:** egy kisvállalkozás számlákat állít ki. A kiállított számlát utólag átírni nem szabad: ha hibás, **érvénytelenítő** (sztornó) számla készül róla ugyanakkora összeggel, ellenkező előjellel, utána pedig új, helyes számla. A programban ezért a számla adatai létrehozás után nem változhatnak. A második számlán elgépelték az összeget (12 000 Ft helyett 120 000 Ft): javítsd ki szabályosan.

**Minta kimenet:**

```text
Sorszám    Kelt           Vevő             Nettó          Áfa        Bruttó
2026/0001  2026. 03. 02.  Fehér Zalán     25 400 Ft     6 858 Ft     32 258 Ft
2026/0002  2026. 03. 02.  Cseh Anna      120 000 Ft    32 400 Ft    152 400 Ft
2026/0003  2026. 03. 05.  Barta Olivér     8 900 Ft     2 403 Ft     11 303 Ft
2026/0004  2026. 03. 06.  Cseh Anna     -120 000 Ft   -32 400 Ft   -152 400 Ft  érvényteleníti: 2026/0002
2026/0005  2026. 03. 06.  Cseh Anna       12 000 Ft     3 240 Ft     15 240 Ft  helyesbítés
Nettó összesen: 46 300 Ft, áfa: 12 501 Ft, bruttó: 58 801 Ft
Az eredeti számla változatlan: 2026/0002, 120 000 Ft
Áfakulcs: 27%
```

> **Új elem: csak olvasható adatok, változtathatatlan objektum**
>
> <!-- pdf-breakable -->
>
> ```csharp
> public const int VatPercent = 27;               // állandó: minden számlára ugyanaz
>
> public string Number { get; }                   // csak olvasható: a konstruktor állítja be
> public int Net { get; }
>
> public int Vat => Net * VatPercent / 100;       // számított: nincs tárolva
> public int Gross => Net + Vat;
> ```
>
> - A csak olvasható tulajdonságot a 8.2 feladatból ismered: értéket egyedül a konstruktor adhat neki. Ha egy osztálynak **minden** adata ilyen, az objektum a létrehozása után már nem változhat: ez a **változtathatatlan objektum** (immutable object). A rekord (11.3) ilyen típust készít egyetlen sorból; itt kézzel írod meg, mert a konstruktorban ellenőrizni is kell.
> - Ami nem változhat, azt nem lehet elrontani. Nem kell `set`, nem kell ellenőrző metódus: elég a konstruktorban egyszer ellenőrizni. Az ilyen objektumot bármelyik metódusnak odaadhatod (8.4), nem tudja átírni.
> - Ha mégis „módosítani” kell, **új objektum** készül, a régi megmarad. A `Cancel` metódus nem írja át a számlát, hanem visszaad egy másikat:
>
> ```csharp
> public Invoice Cancel(string newNumber, DateTime day)
> {
>     return new Invoice(newNumber, Buyer, day, -Net, $"érvényteleníti: {Number}");
> }
> ```
>
> - Ugyanígy működik a `string` és a `DateTime` is: a `name.ToUpper()` és a `date.AddDays(1)` új értéket ad vissza, az eredeti nem változik.
> - A konstanst az osztály nevével éred el (8.5): `Invoice.VatPercent`. A számított tulajdonság és a konstans sem kaphat értéket: `CS0200`, illetve `CS0131`.
> - *Más nyelvben:* a JavaScript `const` szava mást jelent: csak azt tiltja, hogy a **változó** új értéket kapjon. A `const list = [1, 2];` után a `list.push(3)` működik, a lista tartalma változhat. A C# `const` értéke a kódba írt szám vagy szöveg, és minden példányra ugyanaz.

> **Kapaszkodó: ki adhat neki értéket, és mikor?**
>
> | Írásmód | Ki adhat neki értéket? | Mikor? |
> |---|---|---|
> | `public int Stock { get; set; }` | bárki | bármikor |
> | `public double Target { get { … } set { … } }` | bárki, de a `set` ellenőriz | bármikor |
> | `public int Balance { get; private set; }` | csak az osztály metódusai | bármikor |
> | `private string pin;` | csak az osztály metódusai; kívülről nem is látszik | bármikor |
> | `public string Number { get; }` | csak a konstruktor | egyszer, létrehozáskor |
> | `public int Gross => Net + Vat;` | senki: a többi adatból számolódik | – |
> | `public const int VatPercent = 27;` | senki: a kódba van írva | – |
>
> A felső sorok engedékenyebbek, az alsók szigorúbbak. Azt válaszd, amelyik még éppen megfelel: amit senkinek nem kell átírnia, az ne legyen átírható.

**Működés:**

1. Az `Invoice` osztály adatai: `Number` (sorszám), `Buyer` (vevő), `IssuedOn` (a kiállítás napja), `Net` (nettó összeg forintban), `Note` (megjegyzés). Mind csak olvasható; a konstruktor állítja be őket.
2. A konstruktor ellenőriz: üres sorszámra `ArgumentException`, nulla forintos összegre `ArgumentOutOfRangeException` kivételt dob. Negatív összeg lehet: az érvénytelenítő számláé az.
3. Az áfakulcs (27%) nyilvános konstans; a `Vat` (áfa) és a `Gross` (bruttó összeg) számított tulajdonság. A mintaadatok nettó összege százzal osztható, így az áfa egész forint.
4. A `Cancel(string newNumber, DateTime day)` új számlát ad vissza: ugyanaz a vevő, az összeg ellentettje, a megjegyzésben az eredeti számla sorszáma.
5. A főprogram három számlát vesz fel egy listába (a minta első három sora). A sorszámot a `NumberFor(int serial)` metódus állítja elő (`2026/0001` alakban; a `D4` formátum négy számjegyre egészít ki).
6. A második számla hibás. Próbáld meg átírni az összegét, és olvasd el a fordító üzenetét. Utána érvénytelenítsd, és állíts ki helyette új számlát 12 000 Ft-ról `helyesbítés` megjegyzéssel.
7. Írd ki a számlákat fejléccel, alattuk az összesítést (`Sum`), végül azt, hogy az eredeti számla nem változott.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A fenti lépések | a fenti kimenet; nettó összesen 46 300 Ft |
| `invoices[1].Net = 12_000;`, illetve `invoices[1].Vat = 0;` | fordítási hiba (`CS0200`, *it is read only*): a számított tulajdonság is csak olvasható |
| `Invoice.VatPercent = 5;` | fordítási hiba (`CS0131`): konstansnak nem adható érték |
| Üres sorszámmal hozol létre számlát | `ArgumentException`: a számla létre sem jön |
| A 2. és a 4. számla összege együtt | 0 Ft: a hibás számla és az érvénytelenítője kioltja egymást |

**Továbbfejlesztési lehetőségek:**

- Írd át a számlát rekordra (11.3). Mit kapsz készen, és mit kell továbbra is kézzel megírnod?
- Állíts ki számlát 80 000 000 forintról. Mennyi lesz az áfája, és miért (1.3 feladat)? Hogyan javítanád ki a `Vat` tulajdonságot?

---

## 18.5 Esővízgyűjtő hordók

**Cél:** záró feladat. Az iskolakertben három esővízgyűjtő hordó áll: a `tető` (200 liter), a `garázs` (120 liter) és a `kert` (80 liter). A `barrel-events.txt` fájl egy hét eseményeit tartalmazza; kézzel írták, hibás sorok is vannak benne. A hordó maga vigyáz arra, hogy a vízszintje 0 és az űrtartalma között maradjon. A program a szabálytalan eseményeket elutasítja, a végén összesít.

**Adatfájl:** `barrel-events.txt` (UTF-8, fejléc nélkül; soronként egy esemény, a részeit szóköz választja el).

| Példa | Jelentése |
|---|---|
| `eső tető 150` | 150 liter víz folyik a `tető` hordóba; ami nem fér bele, kifolyik |
| `locsol kert 20` | 20 litert vennének ki a `kert` hordóból; ha nincs benne ennyi, a kérés elutasítva, a hordó nem változik |
| `átönt tető kert` | a `tető` hordóból annyi víz kerül a `kert` hordóba, amennyi belefér |

**Minta kimenet:**

<!-- színek: 3:2-54 piros; 8:2-66 piros; 9:2-60 piros; 11:1-64 piros; 15:1-55 piros; 16:1-56 piros -->
```text
 1. eső tető 150        +150 l
 2. eső garázs 90       +90 l
 3. locsol kert 20      elutasítva: csak 0 l van benne
 4. átönt tető kert     80 l került át
 5. locsol kert 35      -35 l
 6. eső tető 180        +130 l, 50 l kifolyt
 7. eső garázs 45       +30 l, 15 l kifolyt
 8. locsol garázs -15   elutasítva: a mennyiség csak pozitív lehet
 9. átönt garázs pince  elutasítva: nincs ilyen hordó: pince
10. locsol tető 60      -60 l
11. permetez kert 5     elutasítva: ismeretlen esemény: permetez
12. átönt garázs kert   35 l került át
13. locsol kert 80      -80 l
14. átönt kert tető     0 l került át
15. locsol garázs 90    elutasítva: csak 85 l van benne
16. eső kert tíz        elutasítva: a mennyiség nem szám
17. átönt tető tető     0 l került át
18. locsol tető 100     -100 l

A hordók állása:
  tető     40/200 l
  garázs   85/120 l
  kert      0/80 l
A hordókban 125 l víz van, kilocsoltak 275 l vizet, kifolyt 65 l.
A legteltebb hordó: garázs (71%)
Elutasított esemény: 6
```

> **Új elem: privát segédmetódus; a `private` az osztályra szól**
>
> <!-- pdf-breakable -->
>
> ```csharp
> public int PourInto(Barrel other)
> {
>     int amount = other == this ? 0 : Math.Min(Level, other.FreeSpace);
>     Level -= amount;
>     other.Level += amount;              // a másik hordó szintjét is írhatja
>     return amount;
> }
>
> private void CheckPositive(int liters)
> {
>     if (liters <= 0)
>     {
>         throw new ArgumentOutOfRangeException(nameof(liters), liters, "A mennyiség csak pozitív lehet.");
>     }
> }
> ```
>
> - **A `private` az osztályra szól, nem az objektumra.** A `Level` kívülről csak olvasható, a `PourInto` mégis átírja a **másik** hordó szintjét (`other.Level += amount;`). Megteheti, mert ő is a `Barrel` osztály metódusa. A védelem a program többi részével szemben áll, nem a saját osztályoddal szemben.
> - **Privát metódus:** metódus is lehet `private`. A `CheckPositive` segédmetódus: a `Fill` és a `Draw` is ezzel kezdődik, kívülről viszont nem hívható. Az ellenőrzés így egyszer van leírva.
> - A `this` (8.3) az az objektum, amelyiken a metódus éppen dolgozik. Az `other == this` azt kérdezi: ugyanaz a hordó-e a kettő (8.4)? Önmagába senki nem tölt át.
> - Háromféle helyzet, háromféle válasz (10.3). A `Fill` azt adja vissza, **mennyi** fért bele (`int`). A `Draw` azt, **sikerült-e** (`bool`), mert arra számítani kell, hogy a hordóban nincs elég víz. A nem pozitív mennyiség viszont hiba: arra **kivétel** jár.

**Működés:**

1. A `Barrel` osztály: `Name` és `Capacity` (csak olvasható); `Level` (a vízszint literben) és `Lost` (az eddig kifolyt víz), mindkettő kívülről csak olvasható; `FreeSpace` (szabad hely) és `FillRatio` (telítettség: 0 és 1 közötti tört) számított tulajdonság; `ToString`. A konstruktor nem pozitív űrtartalomra kivételt dob.
2. `int Fill(int liters)`: a víz belefolyik, amennyi fér; a többi kifolyik, és a `Lost` értékét növeli. Az eredmény a befért mennyiség.
3. `bool Draw(int liters)`: ha van a hordóban ennyi víz, kiveszi, és igazat ad; különben a hordó nem változik, és az eredmény hamis.
4. `int PourInto(Barrel other)`: annyit tölt át a másik hordóba, amennyi van, és amennyi oda belefér. Az eredmény az áttöltött mennyiség.
5. A `Fill` és a `Draw` nem pozitív mennyiségre `ArgumentOutOfRangeException` kivételt dob; az ellenőrzés privát segédmetódusban legyen.
6. A főprogram egy listában létrehozza a három hordót, majd soronként feldolgozza a fájlt. A hordót a neve alapján keresi meg (`FirstOrDefault`, 13.4). A `try` egyetlen sort véd (10.2).
7. A program minden eseményről egy sort ír ki a sorszámával: mi történt, vagy pirossal azt, hogy miért utasította el. Elutasítás jár az ismeretlen hordóra, az ismeretlen eseményre, a nem szám vagy nem pozitív mennyiségre, és arra a locsolásra, amelyhez kevés a víz.
8. A végén írd ki a hordók állását, egy sorban az összes vizet és azt, hogy mennyit locsoltak ki és mennyi folyt ki, majd a legteltebb hordót (a telítettség százalékban, `P0` formátum) és az elutasított események számát.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A `barrel-events.txt` | a fenti kimenet: 18 eseményből 6 elutasítva |
| 6. sor (`eső tető 180`) | a hordóban 70 liter volt: 130 liter fér bele, 50 kifolyik |
| 14. sor (`átönt kert tető`) | a `kert` üres: `0 l került át`, de ez nem hiba |
| 17. sor (`átönt tető tető`) | `0 l került át`; az `other == this` vizsgálat nélkül `60 l került át` állna ott, pedig a szint nem változott |
| Mérleg: a hordókban maradt, a kilocsolt és a kifolyt víz együtt | 125 + 275 + 65 = 465 liter: pontosan ennyi eső érkezett (150 + 90 + 180 + 45) |
| `barrels[0].Level = 500;` a főprogramban | fordítási hiba (`CS0272`) |
| `new Barrel("lyukas", 0)` | `ArgumentOutOfRangeException` |

**Továbbfejlesztési lehetőségek:**

- Melyik hordóból folyt ki a legtöbb víz? Hová érdemes nagyobb hordót tenni?
- Új esemény: `ürít kert` (a hordó teljes tartalmát kiöntik). Hány helyen kell a programot módosítani?
- A hordók neve és űrtartalma is fájlból jöjjön (`barrels.txt`), ne a kódból.

---

## Összefoglalás

- **Objektumorientált programozás:** a program önálló, felelős objektumokból áll. Három alapelve az egységbe zárás, az öröklődés és a polimorfizmus.
- **Egységbe zárás:** az adat és a rajta dolgozó művelet egy osztályban van, és az objektum belső adataihoz kívülről csak a nyilvános tagjain át lehet hozzáférni.
- **Mező:** az osztály saját változója (`private string pin;`). A `private` tag csak az osztályon belül látszik. A `private` az osztályra szól: egy metódus a másik, ugyanolyan típusú objektum privát tagjait is eléri.
- `{ get; private set; }`: kívülről olvasható, csak az osztály metódusai írhatják. Változtatni metóduson át lehet, és a metódus ellenőriz.
- Szabálytalan kérésre az objektum ne változzon. Amire a hívó számít, arra visszatérési érték a válasz (`bool`, `int`); ami hiba, arra kivétel. Az osztály metódusa nem ír a konzolra.
- **Tulajdonság ellenőrzéssel:** saját mező, `get` és `set`; a kapott érték a `value`. Kívülről ugyanúgy használható, mint a `{ get; set; }`.
- **Csak olvasható adat:** `{ get; }` (a konstruktor állítja be), számított tulajdonság (`=>`), `const`. Ha minden adat ilyen, az objektum változtathatatlan: „módosítás” helyett új objektum készül.
- Egy metódus megkaphat egy másik, ugyanolyan típusú objektumot: `first.HasMoreThan(second)`.
- Privát segédmetódus: az osztály belső munkájához való, kívülről nem hívható.

A fejezet mintái egy programban:

```csharp
#nullable disable
LoyaltyCard first = new("Fehér Zalán");
LoyaltyCard second = new("Cseh Anna");

Console.WriteLine(first.Collect(4_990) ? "Pont jóváírva." : "Hibás összeg.");
Console.WriteLine(first.Collect(-500) ? "Pont jóváírva." : "Hibás összeg.");
second.Collect(12_000);
Console.WriteLine(second.Redeem(200) ? "Beváltva." : "Nincs elég pont.");
Console.WriteLine(second.Redeem(100) ? "Beváltva." : "Nincs elég pont.");

first.Email = "zalan@example.com";                       // a set ellenőriz, és beírja
try
{
    second.Email = "nincs benne kukac";                  // a set kivételt dob, az adat nem változik
}
catch (ArgumentException)
{
    Console.WriteLine("Hibás e-mail-cím.");
}

Console.WriteLine(first);                                // a felülírt ToString
Console.WriteLine(second);
Console.WriteLine($"Több pontja van: {(first.HasMoreThan(second) ? first.Owner : second.Owner)}");

class LoyaltyCard          // a rövidség kedvéért itt egy fájlban
{
    private const int ForintPerPoint = 100;              // szabály: névvel ellátott állandó
    private string email = "";                           // privát mező: csak az osztály éri el

    public string Owner { get; }                         // csak olvasható: a konstruktor állítja be
    public int Points { get; private set; }              // kívülről olvasható, csak belülről írható
    public bool HasEmail => Email != "";                 // számított: nincs tárolva

    public string Email                                  // tulajdonság ellenőrzéssel
    {
        get => email;
        set
        {
            if (!value.Contains('@'))
            {
                throw new ArgumentException("Az e-mail-címben legyen @ jel.", nameof(value));
            }
            email = value;
        }
    }

    public LoyaltyCard(string owner)
    {
        Owner = owner;
    }

    public bool Collect(int amount)
    {
        bool valid = amount > 0;
        if (valid)
        {
            Points += amount / ForintPerPoint;
        }
        return valid;                                    // rossz kérésre az objektum nem változik
    }

    public bool Redeem(int points)
    {
        bool valid = points > 0 && points <= Points;
        if (valid)
        {
            Points -= points;
        }
        return valid;
    }

    public bool HasMoreThan(LoyaltyCard other) => Points > other.Points;

    public override string ToString() => $"{Owner}: {Points} pont{(HasEmail ? ", " + Email : "")}";
}
```

A kimenete:

```text
Pont jóváírva.
Hibás összeg.
Nincs elég pont.
Beváltva.
Hibás e-mail-cím.
Fehér Zalán: 49 pont, zalan@example.com
Cseh Anna: 20 pont
Több pontja van: Fehér Zalán
```

## Mit ír ki?

Először gondold végig, csak utána futtasd!

**1.** Akkumulátor:

```csharp
Battery phone = new(40);
phone.Charge(30);
Console.WriteLine($"A: {phone.Percent}");
phone.Charge(50);
Console.WriteLine($"B: {phone.Percent} {phone.IsFull}");
Console.WriteLine($"C: {phone.Use(120)} {phone.Percent}");
Console.WriteLine($"D: {phone.Use(100)} {phone.Percent}");
Battery spare = phone;
spare.Charge(15);
Console.WriteLine($"E: {phone.Percent}");
Battery other = new(15);
Console.WriteLine($"F: {phone.HasMoreThan(other)} {phone == other} {phone == spare}");
try
{
    other.Label = "";
    Console.WriteLine("G: átírva");
}
catch (ArgumentException)
{
    Console.WriteLine("G: kivétel");
}
Console.WriteLine($"H: [{other.Label}]");

class Battery
{
    public const int MaxPercent = 100;
    private string label = "névtelen";

    public int Percent { get; private set; }
    public bool IsFull => Percent == MaxPercent;

    public string Label
    {
        get => label;
        set
        {
            if (value == "")
            {
                throw new ArgumentException("A címke nem lehet üres.", nameof(value));
            }
            label = value;
        }
    }

    public Battery(int percent)
    {
        Percent = percent;
    }

    public void Charge(int amount)
    {
        Percent = Math.Min(MaxPercent, Percent + amount);
    }

    public bool Use(int amount)
    {
        bool enough = amount <= Percent;
        if (enough)
        {
            Percent -= amount;
        }
        return enough;
    }

    public bool HasMoreThan(Battery other) => Percent > other.Percent;
}
```

**2.** Az előző blokk `Battery` osztályával: melyik sorok nem fordulnak le, és miért? Mit ír ki a program, ha a hibás sorokat törlöd?

```csharp
Battery phone = new(40);
Console.WriteLine(phone.Percent);     // A
phone.Percent = 100;                  // B
phone.label = "telefon";              // C
phone.Label = "telefon";              // D
phone.IsFull = true;                  // E
Console.WriteLine(phone.IsFull);      // F
phone.Charge();                       // G
Battery.MaxPercent = 90;              // H
Console.WriteLine(phone.Label);       // I
```

## Kapott program: parkolóház

A `ch18-parking-garage.cs` fájl a jegyzet `given-programs` mappájában van. Egy háromállásos parkolóház forgalmát követi. Lefut, de **a kimenete képtelenség**: nézd végig, mielőtt a kódhoz nyúlsz.

```csharp
#nullable disable
ParkingGarage garage = new();
garage.Capacity = 3;
garage.PricePerHour = 600;

string[] events = ["be", "be", "ki 2", "be", "be", "be", "ki 5", "ki 1", "ki 1", "ki 3", "ki 2"];
foreach (string text in events)
{
    string[] parts = text.Split(' ');
    if (parts[0] == "be")
    {
        garage.Occupied++;
        Console.WriteLine($"Behajtás. Foglalt: {garage.Occupied}/{garage.Capacity}");
    }
    else
    {
        int fee = int.Parse(parts[1]) * garage.PricePerHour;
        garage.Occupied--;
        garage.Revenue += fee;
        Console.WriteLine($"Kihajtás, {fee} Ft. Foglalt: {garage.Occupied}/{garage.Capacity}");
    }
}
Console.WriteLine($"Bevétel: {garage.Revenue} Ft");

class ParkingGarage
{
    public int Capacity;
    public int PricePerHour;
    public int Occupied;
    public int Revenue;
}
```

**Előbb értsd meg:**

1. Melyik két sora képtelenség a kimenetnek, és miért?
2. Ki vigyáz most arra, hogy a foglalt helyek száma 0 és a férőhelyek száma között maradjon?
3. Mi történne, ha valaki a program közepére beírná, hogy `garage.Revenue = 0;`? Észrevenné ezt a fordító vagy a program?

**Módosítsd:**

1. Tedd a `ParkingGarage` osztályt külön fájlba, és zárd egységbe. A férőhelyek száma és az óradíj csak olvasható tulajdonság legyen, a konstruktor állítja be (nem pozitív értékre kivétel); a foglalt helyek száma és a bevétel kívülről csak olvasható.
2. Írj `bool Enter()` és `bool Leave(int hours)` metódust. Tele parkolóházba nem lehet behajtani, üresből nem lehet kihajtani: ilyenkor semmi nem változik, és az eredmény `false`. A nem pozitív óraszám hiba: kivétel jár rá.
3. Legyen `FreeSpaces` számított tulajdonság és `ToString`. A főprogramban ne maradjon számolás, amely a parkolóház dolga.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Az eredeti program | van benne `Foglalt: 4/3` és `Foglalt: -1/3`; bevétel: 8400 Ft |
| A javított program ugyanezekkel az eseményekkel | a hatodik esemény: `Megtelt.`; az utolsó kettő: `Érvénytelen kihajtás.`; bevétel: 5400 Ft |
| `garage.Occupied = 0;` a főprogramban | fordítási hiba (`CS0272`) |
| `new ParkingGarage(0, 600)` | `ArgumentOutOfRangeException` |

## Gyakorló feladatok

Mindegyikben külön fájlba kerüljön az osztály; a főprogram csak bekér, meghív és kiír.

1. **Lámpa.** `Lamp` osztály: be van-e kapcsolva, és hány százalékos a fényereje (mindkettő kívülről csak olvasható). `Toggle()`, `Brighter()`, `Dimmer()`: a fényerő tízesével lép, és 10 és 100 között marad; kikapcsolt lámpán a fényerő nem változik.
2. **Lépésszámláló.** A `StepCounter` a napi célt a konstruktorban kapja (nem pozitív célra kivétel). `Add(int steps)`, `Remaining` (a hátralévő lépések száma, sosem negatív), `IsGoalReached`. A megtett lépések száma kívülről csak olvasható.
3. **Persely.** Csak a forintérméket fogadja el (5, 10, 20, 50, 100, 200). A tartalma kívülről nem látszik, csak az, hogy hány érme van benne. A `Break()` visszaadja az összeget, és onnantól a persely nem használható (`InvalidOperationException`, 10.3).
4. **Két köridő.** `Lap` osztály perccel és másodperccel (csak olvasható; a másodperc 0 és 59 közötti, különben kivétel). `IsFasterThan(Lap other)`, `DifferenceSeconds(Lap other)`, `ToString` (`3:07` alakban).
5. **Osztályzat.** `Grade` osztály `Value` tulajdonsággal, amely csak 1 és 5 közötti egészet fogad el, és `Text` számított tulajdonsággal (`elégtelen`, …, `jeles`). Kérj be jegyeket üres sorig; a hibásakat utasítsd el úgy, hogy a program ne álljon le.
6. **Jelszó.** `Account` osztály: a jelszó privát mező, kiolvasni nem lehet, csak ellenőrizni (`bool Check(string password)`). A `ChangePassword(string current, string next)` akkor cserél, ha a régi jelszó jó, és az új legalább 8 karakter, van benne számjegy és nagybetű.
7. **SIM-kártya.** A 18.2 feladat `TopUp` metódusa nem pozitív összegre dobjon kivételt; a `CheckPin` maradjon `bool`. Mit kell emiatt a főprogramban átírni? Indokold meg a 10.3 feladat szabályával, miért jó ez a felosztás.
8. **Refaktorálás.** Vedd elő a 08. fejezet kapott programjának javított változatát (bevásárlókosár). A `CartItem` melyik adatát lehet kívülről elrontani? Zárd egységbe úgy, hogy a program kimenete ne változzon.
9. **Kancsók.** Van egy 3 és egy 5 literes kancsód, egy vízcsap és egy lefolyó. Mérj ki pontosan 4 liter vizet! A 18.5 feladat `Barrel` osztályát egészítsd ki a `FillUp()` (színültig tölt) és az `Empty()` (kiönt) metódussal, és a lépéseket a programod hajtsa végre: minden lépés után írja ki a két kancsó állását. Hat lépés elég.
10. **Keresd meg!** A `{ get; }` mellett létezik `{ get; init; }` tulajdonság is. Keresd meg a Microsoft Learn oldalán (*init accessor*): mikor kaphat értéket, és miben más, mint a `{ get; }`? (A 11.3 feladat `CS8852` hibája erről szólt.) Nézz utána a `field` kulcsszónak is (C# 14): hogyan rövidül vele a 18.3 feladat `Target` tulajdonsága? Mindkettőt próbáld ki.

> **Vizsgaszemmel.** A konzolos feladat jellemzően kér saját osztályt, benne egy-két számoló metódussal vagy tulajdonsággal.
>
> - **A nevet a feladatlapról másold,** betűre pontosan: osztály, metódus, tulajdonság, paraméterek sorrendje.
> - **Nézd meg, mit kér: metódust vagy tulajdonságot.** Ha paramétere van, biztosan metódus. A `car.Age` és a `car.Age()` nem ugyanaz.
> - **A számoló metódus ne írjon a konzolra,** hanem adja vissza az eredményt. A kiírás a főprogram dolga.
> - **Kezdd a legegyszerűbbel:** `{ get; set; }` tulajdonságokkal is minden kérdésre válaszolhatsz. A `private set` és az ellenőrzés akkor kerüljön bele, ha a feladat kéri, vagy ha marad időd.

<!-- pdf-page-break -->

# 19 – Egységbe zárás: konstruktorok, számított értékek, együttműködő objektumok

| | |
|---|---|
| **Témakör** | több konstruktor (`this(…)`), alapértelmezett paraméterérték; az objektum saját listája (`readonly` mező, másolat kifelé); tárolt adat, számított tulajdonság vagy metódus; együttműködő objektumok, felsorolás mint eredmény, metódus-túlterhelés |
| **Előfeltétel** | 18. fejezet: egységbe zárás; 09. fejezet: beolvasás fájlból; 10. fejezet: `throw`; 11. fejezet: rekord, felsorolás; 12–16. fejezet: LINQ (`Sum`, `FirstOrDefault`, `Any`, `GroupBy`) |
| **Törzsfeladatok** | 19.1, 19.2, 19.3, 19.4, 19.5 |
| **Becsült idő** | kb. 9 tanóra |
| **Forrás** | a 19.3 és a 19.4 feladat Molnár Judit Zita feladatai és gyűjtései alapján készült |

A 18. fejezetben egy-egy objektum vigyázott a saját adataira. Ebben a fejezetben az objektum többféleképpen is létrejöhet, saját listát őriz, és más objektumokkal dolgozik együtt. A szabály közben ugyanaz marad: **minden adatért egyetlen osztály felel**, a program többi része pedig csak kér tőle.

A feladatokban továbbra is minden osztály, rekord és felsorolás külön fájlba kerül (8.1), és a fájlok első sora `#nullable disable`.

---

## 19.1 Időpontfoglalás

**Cél:** egy fodrászszalon a napi foglalásait tartja nyilván. A legtöbb foglalás kerek órakor kezdődik, és fél óráig tart, ezért ezeket rövidebben is meg lehessen adni. A foglalás maga ellenőrzi az adatait, és meg tudja mondani, ütközik-e egy másik foglalással.

**Minta kimenet:**

```text
A mai foglalások:
  08:00–08:30  Fehér Zalán (30 perc)
  08:15–09:00  Cseh Anna (45 perc)
  09:30–10:00  Barta Olivér (30 perc)
  10:00–10:30  Dudás Bence (30 perc)
  10:30–12:00  Erdős Dóra (90 perc)
  11:45–12:00  Gál Hanna (15 perc)
Ütközések:
  Fehér Zalán és Cseh Anna
  Erdős Dóra és Gál Hanna
Elutasított foglalás, hibás adat: minutes
Elutasított foglalás, hibás adat: guest
Foglalások száma: 6
```

> **Új elem: több konstruktor, `this(…)`**
>
> <!-- pdf-breakable -->
>
> Egy osztálynak több konstruktora is lehet, ha a paraméterlistájuk eltér: más a paraméterek száma vagy a típusa. Ez ugyanaz a **túlterhelés** (overloading), amelyet a beépített metódusoknál már láttál (5. fejezet). A fordító a híváskor megadott értékekből dönti el, melyik konstruktor fut le.
>
> ```csharp
> public Appointment(string guest, TimeOnly start, int minutes)
> {
>     if (string.IsNullOrWhiteSpace(guest))
>     {
>         throw new ArgumentException("A vendég neve nem lehet üres.", nameof(guest));
>     }
>     if (minutes < 15 || minutes > 180)
>     {
>         throw new ArgumentOutOfRangeException(nameof(minutes), minutes, "A hossz 15–180 perc lehet.");
>     }
>     Guest = guest;
>     Start = start;
>     Minutes = minutes;
> }
>
> public Appointment(string guest, TimeOnly start) : this(guest, start, DefaultMinutes)
> {
> }
>
> public Appointment(string guest, int hour) : this(guest, new TimeOnly(hour, 0))
> {
> }
> ```
>
> - A `: this(…)` **a saját osztály egy másik konstruktorát hívja**, még mielőtt a saját törzse lefutna. A rövidebb konstruktor csak a hiányzó adatot pótolja, minden más a leghosszabbra marad. A hívások láncot is alkothatnak: a harmadik konstruktor a másodikat hívja, az pedig az elsőt.
> - **Az ellenőrzés egyetlen helyen áll,** a leghosszabb konstruktorban, mégis mindhárom változatot védi. Ha mindegyik konstruktor maga állítaná be a tulajdonságokat, az ellenőrzést háromszor kellene leírni, és előbb-utóbb az egyikből kimaradna.
> - Ha a konstruktor kivételt dob, **az objektum nem jön létre**. Üres nevű vagy ötperces foglalás így a programban nem létezhet.
> - Két konstruktor nem térhet el pusztán a paraméterek nevében: az `(string guest, int hour)` mellé nem írható `(string guest, int minutes)` változat (`CS0111`), mert a hívásból nem derülne ki, melyiket kéred.
>
> Bővebben: [konstruktorok](https://learn.microsoft.com/dotnet/csharp/programming-guide/classes-and-structs/constructors), [Konstruktor, példányosítás](https://csharptutorial.hu/docs/hellovilag-hellocsharp/5-osztalyok-objektumok/metodusok-konstruktor-peldanyositas/)

**Működés:**

1. `Appointment` osztály: `Guest`, `Start` (`TimeOnly`, 12.1) és `Minutes`, mindhárom csak olvasható. Az `End` számított tulajdonság: a kezdés és a hossz összege (`AddMinutes`). A `DefaultMinutes` konstans értéke 30.
2. A teljes konstruktor (`guest`, `start`, `minutes`) ellenőriz: üres névre `ArgumentException`, 15 percnél rövidebb vagy 180 percnél hosszabb foglalásra `ArgumentOutOfRangeException` jár (10.3).
3. Két rövidebb konstruktor: az egyik nevet és kezdést kap (a foglalás 30 perces), a másik nevet és egy egész órát (a foglalás kerek órakor kezdődik, és 30 perces). Mindkettő `this(…)` hívással épít egy másikra, a törzsük üres.
4. `bool OverlapsWith(Appointment other)`: két foglalás akkor ütközik, ha mindkettő előbb kezdődik, mint ahogy a másik véget ér. A `ToString` alakja: `08:15–09:00  Cseh Anna (45 perc)`.
5. A főprogram egy listában létrehozza a minta kimenetben látható hat foglalást (használd mindhárom konstruktort), és kiírja őket. Utána minden párt megvizsgál, és kiírja az ütközőket: két egymásba ágyazott `for` ciklus kell hozzá, a belső az `i + 1` indextől indul, így minden pár egyszer kerül sorra.
6. Végül két hibás foglalással próbálkozik (egy 5 perces és egy üres nevű). Mindkettőt külön `try`–`catch` védi, és a hibás paraméter nevét írja ki (`ex.ParamName`, 10.3).

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A hat foglalás | a fenti lista és két ütközés |
| Dudás Bence (10:00–10:30) és Erdős Dóra (10:30–12:00) | nem ütköznek: az egyik akkor kezdődik, amikor a másik véget ér |
| Az 5 perces foglalás | `ArgumentOutOfRangeException`, a hibás adat: `minutes`; a lista 6 elemű marad |
| `new Appointment("", 14)` | `ArgumentException`, a hibás adat: `guest`. Az ellenőrzés két konstruktorral arrébb áll, mégis elkapja. |
| `new Appointment("Gál Hanna", 25)` | kivétel már a `TimeOnly` létrehozásakor: 25 óra nincs |
| Egy 23:00-kor kezdődő, 150 perces foglalás | létrejön, de a vége `01:30`: a `TimeOnly` éjfélkor körbefordul, és az ütközésvizsgálat ilyenkor téved. Az első továbbfejlesztés ezt is megoldja. |

> **Jó tudni: alapértelmezett paraméterérték**
>
> A paraméternek alapértelmezett értéket is adhatsz. Az ilyen paraméter a híváskor elhagyható:
>
> ```csharp
> public Slot(string guest, TimeOnly start, int minutes = 30)
> ```
>
> A `new Slot("Fehér Zalán", start)` 30 perces, a `new Slot("Cseh Anna", start, 45)` 45 perces foglalást készít. Az értéket a paraméter nevével is megadhatod: `new Slot("Gál Hanna", start, minutes: 15)`. Az alapértelmezett értékű paraméterek a lista végén állnak, és az értékük csak állandó lehet. Az IntelliSense szögletes zárójelben mutatja őket.
>
> Melyiket válaszd? Ha a rövidebb változatból csak egy érték marad el, az alapértelmezett érték a rövidebb megoldás. Ha a paraméter típusa is más (például az óra egész számként érkezik), túlterhelés kell.
>
> *Más nyelvben:* a JavaScriptben és a Pythonban csak az alapértelmezett érték létezik. JavaScriptben egy osztálynak egyetlen konstruktora lehet, a második szintaktikai hiba. Pythonban a második `__init__` szó nélkül felülírja az elsőt.

**Továbbfejlesztési lehetőségek:**

- A szalon 8 és 18 óra között van nyitva: foglalás csak ebben a sávban kezdődhet és érhet véget. Hány helyen kell ehhez a programot módosítani?
- Rendezd a foglalásokat kezdés szerint, és írd ki a közöttük maradt szabad időket is (például `09:00–09:30 szabad`).

---

## 19.2 Iskolarádió

**Cél:** az iskolarádió a 20 perces nagyszünetre állít össze műsort a kért számokból. A műsor maga vigyáz arra, hogy egy szám ne szerepeljen kétszer, és hogy a számok beleférjenek a szünetbe. A számok listájához kívülről senki nem nyúlhat hozzá.

**Minta kimenet:**

```text
+ The Paper Boats: Harbour Lights (3:39)
+ Borostyán: Hazafelé (3:34)
+ Dana Reed: Tomorrow Maybe (3:18)
+ Velvet Moon: Satellites (4:25)
  kimarad: Hazafelé (3:34), a szabad idő 5:04
+ Réz Angéla: Üres peron (4:02)
  kimarad: Papírhajó (3:53), a szabad idő 1:02
  kimarad: Holnapután (2:58), a szabad idő 1:02
Nagyszünet: 5 szám, 18:58, szabad: 1:02
Törölve: Satellites
Nincs ilyen szám: Satellites
+ Kavicsok: Papírhajó
A másolatban 0, a műsorban 5 szám van.
A műsor a számok hossza szerint:
  3:18  Dana Reed: Tomorrow Maybe
  3:34  Borostyán: Hazafelé
  3:39  The Paper Boats: Harbour Lights
  3:53  Kavicsok: Papírhajó
  4:02  Réz Angéla: Üres peron
Összesen 18:26, szabad: 1:34
```

> **Új elem: az objektum saját listája (`readonly` mező, másolat kifelé)**
>
> Az objektum adata lista is lehet. A védelme két lépésből áll: a lista privát mező, és kifelé csak másolat megy belőle.
>
> ```csharp
> private readonly List<Track> tracks = [];
>
> public int Count => tracks.Count;
> public int TotalSeconds => tracks.Sum(t => t.Seconds);
> public int FreeSeconds => MaxSeconds - TotalSeconds;
> public List<Track> Tracks => tracks.ToList();
> ```
>
> - **A lista privát mező:** új elem csak az osztály metódusain át kerülhet bele (`Add`, `Remove`), és azok ellenőriznek.
> - **`readonly`:** a mező csak a deklarációjában vagy a konstruktorban kaphat értéket, később nem (`CS0191`). A 18.4 feladat táblázatában a `{ get; }` sor párja, mezőre. Vigyázz: a `readonly` a **hivatkozást** rögzíti, nem a lista tartalmát. A mező mindig ugyanarra a listára mutat, de abba kerülhet új elem (8.4).
> - **Kifelé másolat megy:** a `Tracks` minden lekérdezéskor új listát készít (`ToList`). Aki megkapja, azt tesz vele, amit akar: a műsor listája nem változik.
> - **A csapda:** a `public List<Track> Tracks { get; } = [];` csak annyit véd, hogy a listát nem lehet másikra cserélni. A `show.Tracks.Add(…)` és a `show.Tracks.Clear()` ugyanúgy működik, és minden ellenőrzést megkerül, mert a `get` magát a listát adja a hívó kezébe.
> - A darabszám és az összidő számított tulajdonság: nem tároljuk, hanem a listából számoljuk, így soha nem térhet el tőle.
> - *Más nyelvben:* a JavaScript `const` ugyanígy viselkedik (18.4): a változó nem kaphat új értéket, de a lista, amelyre mutat, bővíthető.

**Működés:**

1. `Track` rekord (11.3): `Artist`, `Title`, `Seconds`; a `Length` számított tulajdonság a hosszt `3:39` alakban adja meg.
2. `RadioShow` osztály: `Name` és `MaxSeconds`, mindkettő csak olvasható. A konstruktor a műsor hosszát percben kapja; nem pozitív értékre kivételt dob. A számok listája privát, `readonly` mező.
3. `bool Add(Track track)`: akkor veszi fel a számot, ha még nincs a műsorban, és belefér a hátralévő időbe.
4. `bool Remove(string title)`: a cím alapján törli a számot; az eredmény hamis, ha nincs ilyen című szám.
5. `Count`, `TotalSeconds` és `FreeSeconds` számított tulajdonság; a `Tracks` a lista másolatát adja.
6. A főprogram sorban megpróbálja felvenni a nyolc kért számot, és mindegyikről kiírja, bekerült-e. A kért számok (előadó, cím, másodperc): The Paper Boats, Harbour Lights, 219; Borostyán, Hazafelé, 214; Dana Reed, Tomorrow Maybe, 198; Velvet Moon, Satellites, 265; újra Borostyán, Hazafelé, 214; Réz Angéla, Üres peron, 242; Kavicsok, Papírhajó, 233; Zsebrádió, Holnapután, 178. Utána törli a `Satellites` című számot (kétszer is megpróbálja), és újra megpróbálja felvenni a `Papírhajó` címűt. A másodperceket a főprogram végére írt `FormatTime` metódus alakítja `18:58` alakra (5. fejezet).
7. Kérd el a számok listáját, ürítsd ki, amit kaptál (`Clear`), és írd ki, hány szám van a másolatban, és hány a műsorban. Végül írd ki a műsort a számok hossza szerint növekvő sorrendben.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A nyolc kérés | öt szám kerül be, együtt 18:58 |
| A másodszor kért `Hazafelé` | kimarad, pedig ez egy **másik** `Track` objektum: a rekordok az adataik szerint egyenlők (11.3) |
| A `Papírhajó` a törlés után | befér: a szabad idő 1:02 + 4:25 = 5:27 lett |
| A kapott lista kiürítése | `A másolatban 0, a műsorban 5 szám van.` |
| `show.Tracks.Add(new Track("x", "y", 900));` a főprogram végén | lefordul, de a műsor nem változik: a szám egy másolatba került |
| A `Tracks` tulajdonságot a csapda szerint írod meg, és az osztály is ezt a listát használja | `A másolatban 0, a műsorban 0 szám van.`: a „másolat” maga a műsor listája volt |
| `tracks = [];` a `Remove` metódusban | fordítási hiba (`CS0191`) |
| `new RadioShow("Hiba", 0)` | `ArgumentOutOfRangeException` |

**Továbbfejlesztési lehetőségek:**

- `bool MoveToFront(string title)`: a megadott című szám a műsor elejére kerül.
- Készíts két műsort (nagyszünet: 20 perc, ebédszünet: 30 perc): amelyik szám az elsőbe nem fért be, az a másodikba kerüljön.

---

## 19.3 Gépjárműadó

**Cél:** egy flotta autóinak éves adóját számolja ki a program. Az adó a teljesítménytől és a kortól függ, ezért az autó maga tudja kiszámolni, mennyi adót kell fizetni utána egy adott évben.

**Adatfájl:** `cars.csv` (UTF-8, fejléccel, `,` elválasztóval). Oszlopok: `Rendszam`, `Evjarat` (gyártási év), `Teljesitmeny_kW`.

```text
Rendszam,Evjarat,Teljesitmeny_kW
AY PA-461,2026,66
AG ZF-202,2023,147
…
```

**Minta kimenet:**

```text
Autók száma: 18
Gépjárműadó 2026-ban:
  ITT-292    2006  110 kW  20 éves  140 Ft/kW   15 400 Ft
  TXG-180    2010   55 kW  16 éves  140 Ft/kW    7 700 Ft
  JIF-611    2011   55 kW  15 éves  185 Ft/kW   10 175 Ft
  …
  AH WD-136  2025   51 kW   1 éves  345 Ft/kW   17 595 Ft
  AY PA-461  2026   66 kW   0 éves  345 Ft/kW   22 770 Ft
Összesen: 395 360 Ft
Legtöbb adó: AG ZF-202 (50 715 Ft)
```

> **Kapaszkodó: tárolt adat, számított tulajdonság vagy metódus?**
>
> <!-- pdf-breakable -->
>
> | Kérdés | Mi legyen belőle? | Példa |
> |---|---|---|
> | Nem számolható ki a többi adatból. | tárolt adat (tulajdonság) | `Year`, `PowerKw` |
> | Kiszámolható az objektum saját adataiból. | számított tulajdonság | `End` (19.1), `FreeSeconds` (19.2) |
> | Kiszámolható, de külső adat is kell hozzá. | metódus, a külső adat a paramétere | `AgeIn(int year)` |
>
> Ami kiszámolható, azt ne tárold: a tárolt érték eltérhet attól, amiből számolták. Az autó kora jövőre más lesz, a gyártási éve soha.
>
> ```csharp
> public int AgeIn(int year) => year - Year;
> public int RatePerKw(int year) => AgeIn(year) switch
> {
>     <= 3 => 345,
>     <= 7 => 300,
>     _ => 140,          // a többi sáv a feladatból
> };
> public int AnnualTax(int year) => RatePerKw(year) * PowerKw;
> ```
>
> A metódusok egymásra épülnek: az adó a díjsávból, a díjsáv a korból számol. Ha a sávok változnak, csak a `RatePerKw` metódust kell átírni. Az évet a hívó adja meg, nem a gép órájából jön: így a program jövőre is ugyanazt az eredményt adja ugyanarra a kérdésre, és ellenőrizni lehet.

**Működés:**

1. `Car` osztály: `Plate`, `Year`, `PowerKw` (csak olvasható); a konstruktor a fájl egy sorát kapja (9.4). `AgeIn(int year)`, `RatePerKw(int year)`, `AnnualTax(int year)`.
2. A díjsávok (Ft/kW) a gyártási évtől eltelt évek szerint: 0–3 év: 345; 4–7 év: 300; 8–11 év: 230; 12–15 év: 185; 16 évtől: 140.
3. Olvasd be a fájlt egy `List<Car>` listába. Az adóév konstans: 2026.
4. Írd ki az autók számát, majd gyártási év szerint növekvő sorrendben a táblázatot (rendszám, év, kW, kor, sáv, adó).
5. Írd ki az összes adót és azt az autót, amely után a legtöbbet kell fizetni.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Beolvasás | `Autók száma: 18` |
| A 2023-as autó (3 éves) és a 2022-es (4 éves) | 345, illetve 300 Ft/kW (sávhatár) |
| A 2015-ös (11 éves) és a 2014-es (12 éves) | 230, illetve 185 Ft/kW |
| A 2010-es (16 éves) | 140 Ft/kW |
| Összesítés | `Összesen: 395 360 Ft`, `Legtöbb adó: AG ZF-202 (50 715 Ft)` |
| Az adóévet 2027-re állítod | a 2023-as autó már a 300 Ft/kW-os sávba esik |

**Továbbfejlesztési lehetőségek:**

- Sávonként írd ki, hány autó tartozik oda, és mennyi adót fizetnek összesen (`GroupBy`).
- Írj második konstruktort (rendszám, év, teljesítmény), amely nem pozitív teljesítményre kivételt dob. Rá tud-e épülni `this(…)` hívással a sorból építő konstruktor? Próbáld ki! (Szebb megoldást a 20. fejezet ad.)

---

## 19.4 Termékkészlet

*(Nagy Attila, Óbudai Egyetem NIK, 2010 feladata alapján)*

**Cél:** egy kis bolt nyilvántartja a termékei készletét és az eladásokból befolyt bevételt. Három szereplő dolgozik együtt: a **termék** a saját készletére vigyáz, a **bolt** a termékeire és a bevételre, a **főprogram** pedig csak a bolttal beszél.

**Minta kimenet:**

```text
A termékek listája:
alma         420 Ft  (raktáron: 700 db)
körte        560 Ft  (raktáron: 400 db)
kenyér       890 Ft  (raktáron: 30 db)
tej          399 Ft  (raktáron: 1 db)

Eladások:
221 db alma eladva. Raktáron: 479 db
46 db körte eladva. Raktáron: 354 db
22 db kenyér eladva. Raktáron: 8 db
0 db tej: érvénytelen mennyiség.
123 db alma eladva. Raktáron: 356 db
1 db körte eladva. Raktáron: 353 db
15 db kenyér: sikertelen, csak 8 db van raktáron.
2 db tej: sikertelen, csak 1 db van raktáron.
185 db alma eladva. Raktáron: 171 db
4 db körte eladva. Raktáron: 349 db
24 db kenyér: sikertelen, csak 8 db van raktáron.
-3 db tej: érvénytelen mennyiség.
143 db alma eladva. Raktáron: 28 db
18 db körte eladva. Raktáron: 331 db
31 db kenyér: sikertelen, csak 8 db van raktáron.
1 db tej eladva. Raktáron: 0 db
banán: nincs ilyen termék.

A termékek listája az eladások után:
alma         420 Ft  (raktáron: 28 db)
körte        560 Ft  (raktáron: 331 db)
kenyér       890 Ft  (raktáron: 8 db)
tej          399 Ft  (raktáron: 5 db)
Összes bevétel: 340 859 Ft
```

> **Új elem: együttműködő objektumok**
>
> <!-- pdf-breakable -->
>
> Ha több osztály dolgozik együtt, az első kérdés mindig ez: **melyik adatért ki felel?**
>
> | Szereplő | Mit tud? | Mit lehet tőle kérni? |
> |---|---|---|
> | `Product` | a nevét, az árát és a készletét | `Take`, `Restock` |
> | `Shop` | a termékeit és a bevételt | `AddProduct`, `Sell`, `Restock`, `StockOf` |
> | főprogram | csak a boltot ismeri | – |
>
> ```csharp
> else if (product.Take(quantity))
> {
>     Revenue += quantity * product.UnitPrice;
>     result = SaleResult.Sold;
> }
> ```
>
> - **A kérés továbbadása:** a bolt nem írja át a termék készletét (nem is tudná: `private set`), hanem megkéri a terméket: `product.Take(quantity)`. A termék dönt, és a bolt csak akkor könyvel bevételt, ha a termék igent mondott.
> - **A termékek nem hagyják el a boltot:** nincs olyan metódus, amely `Product` objektumot adna ki, így a főprogram a bolt megkerülésével nem tud készletet változtatni. A lista másolata itt nem volna elég: a másolat új lista, de az elemei **ugyanazok** az objektumok, és a `Restock` kívülről is hívható lenne rajtuk.
> - **Felsorolás eredményként:** az eladás háromféleképpen hiúsulhat meg, ennyit egy `bool` nem tud elmondani. A `Sell` egy `SaleResult` értéket ad vissza (11.4), és a főprogram dönti el, milyen szöveget ír ki hozzá (`switch` kifejezés, 2.1).
> - **Metódus is túlterhelhető:** az `AddProduct` kétféle paraméterlistával létezik. A rövidebb a hosszabbat hívja; itt nem kell `this`, elég a metódus neve:
>
> ```csharp
> public void AddProduct(string name, int unitPrice)
> {
>     AddProduct(name, unitPrice, 1);
> }
> ```

**Működés:**

1. `Product` osztály: `Name` és `UnitPrice` (csak olvasható), `Stock` (kívülről csak olvasható). A konstruktor nem pozitív árra és negatív készletre kivételt dob. A `bool Take(int quantity)` akkor csökkenti a készletet, ha a mennyiség pozitív, és van ennyi raktáron. A `Restock(int quantity)` pozitív mennyiséggel növeli a készletet (különben kivétel). A `ToString` a minta szerinti sort adja.
2. `SaleResult` felsorolás: `Sold`, `InvalidQuantity`, `NotEnoughStock`, `UnknownProduct`.
3. `Shop` osztály: `Name`; `Revenue` (kívülről csak olvasható); a termékek listája privát, `readonly` mező. Az `AddProduct` két változata: névvel, árral és készlettel, illetve névvel és árral (ekkor 1 db van raktáron). Ugyanazzal a névvel nem vehető fel két termék (kivétel).
4. `SaleResult Sell(string name, int quantity)`: megkeresi a terméket, és megkéri, hogy adjon ki ennyit; sikeres eladásnál növeli a bevételt.
5. `bool Restock(string name, int quantity)`; `int StockOf(string name)` (ismeretlen termékre kivétel); `ToString` (soronként egy termék). A név szerinti keresés egy privát segédmetódusba kerüljön (18.5).
6. A főprogram létrehozza a boltot a négy termékkel (a tejet a rövidebb `AddProduct` változattal), és kiírja a listát.
7. Az igények: `221, 46, 22, 0, 123, 1, 15, 2, 185, 4, 24, -3, 143, 18, 31, 1`. Négy körben jönnek, minden körben alma, körte, kenyér, tej sorrendben; utánuk valaki 2 banánt kér. A program minden kísérletről egy sort ír ki.
8. A végén a tejből 5 db érkezik. Írd ki újra a listát és a bevételt.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A fenti igénysor | `Összes bevétel: 340 859 Ft` |
| A `0` és a `-3` igény | `érvénytelen mennyiség`, a készlet nem változik |
| A kenyérre `15` igény, amikor 8 db van | `sikertelen, csak 8 db van raktáron.` |
| A banán | `nincs ilyen termék.`, a program nem áll le |
| Van-e a főprogramban `Product` típusú változó? | nincs: a főprogram csak a boltot ismeri |
| `shop.Revenue = 0;` a főprogramban | fordítási hiba (`CS0272`) |
| `shop.AddProduct("alma", 500, 10);` másodszor | `ArgumentException` |
| `shop.AddProduct("mák", -5);` | `ArgumentOutOfRangeException`: a `Product` konstruktora dobja; a veremnyomban (10.4) ott a két `AddProduct` is |

**Továbbfejlesztési lehetőségek:**

- A bolt minden 10 000 Ft feletti eladásra 5% kedvezményt ad. Melyik osztályban a helye ennek a szabálynak, és miért?
- Legyen a boltnak `OutOfStock` tulajdonsága: a kifogyott termékek **nevének** listája.

> **Háttér: csak a barátaiddal beszélj**
>
> A fejezet boltja egy 1987-es tanácsot követ. A bostoni Northeastern Egyetemen akkor a Demeter nevű kutatási projekten dolgoztak (a nevét a földművelés görög istennőjéről kapta), és Ian Holland ott fogalmazta meg a szabályt, amelyet azóta **Demeter törvényének** hívnak: csak a közvetlen barátaiddal beszélj. Vagyis egy metódus a saját objektumától és annak részeitől, a paramétereitől és az általa létrehozott objektumoktól kérjen, de ne nyúljon át rajtuk egy harmadik objektum belsejébe.
>
> A `shop.Sell("alma", 3)` betartja a szabályt: a főprogram a boltot kéri, a bolt pedig a terméket. A `shop.Products[0].Stock -= 3` megszegné: a főprogram a bolton átnyúlva a termék készletét írná át. Ha a bolt holnaptól lista helyett szótárban tárolja a termékeit, az első sor változatlanul működik, a második nem.

---

## 19.5 Szakkörök

**Cél:** az iskola szakköreire jelentkezni kell. Minden szakkörnek véges számú helye van; aki betelt szakkörre jelentkezik, várólistára kerül. A program beolvassa a szakköröket és a jelentkezéseket, és a szakkör objektumok döntik el, kit vesznek fel.

**Adatfájlok** (UTF-8, fejléccel, `,` elválasztóval):

- `clubs.csv`: `Szakkor`, `Ferohely`, `MinEvfolyam`. A harmadik adat hiányozhat: az ilyen szakkör a 9. évfolyamtól látogatható.
- `club-signups.csv`: `Nev`, `Evfolyam`, `Szakkor`; a jelentkezések időrendben.

```text
Szakkor,Ferohely,MinEvfolyam
Robotika,6
Sakk,8
Színjátszó,10
Programozás,5,10
```

```text
Nev,Evfolyam,Szakkor
Antal Lili,9,Robotika
Bodó Máté,10,Programozás
…
```

**Minta kimenet:**

```text
1. feladat: 34 jelentkezés: felvéve 24, várólistán 5, ismételt 2, túl fiatal 2, ismeretlen szakkör 1
2. feladat:
  Robotika: 6/6, megtelt
    tagok: Antal Lili, Dudás Bence, Fodor Gergő, Jakab Áron, Lukács Dávid, Németh Olivér
    várólista: Pintér Levente, Vadász Kristóf, Illés Nóra, Kardos Emma
  Sakk: 6/8
    tagok: Antal Lili, Bodó Máté, Erdős Dóra, Gál Hanna, Halmai Zsolt, Sipos Márk
  Színjátszó: 7/10
    tagok: Antal Lili, Cseh Anna, Erdős Dóra, Illés Nóra, Jakab Áron, Kardos Emma, Rigó Boglárka
  Programozás: 5/5, megtelt
    tagok: Bodó Máté, Halmai Zsolt, Major Réka, Oláh Zsófia, Tar Viktória
    várólista: Fodor Gergő
3. feladat: a legtöbben a(z) Robotika szakkörre várnak (4 fő)
4. feladat: a legtöbb szakkörre Antal Lili jár (3)
5. feladat: a tanuló neve: «Illés Nóra»
  Robotika: várólistán a 3. helyen
  Színjátszó: tag
```

> **Kapaszkodó: tervezés több osztállyal**
>
> Mielőtt kódot írsz, válaszolj négy kérdésre:
>
> - **Kik a szereplők?** A tanuló (`Student`) és a szakkör (`Club`).
> - **Melyik adatért ki felel?** A névsor és a várólista a szakköré. A tanuló adatai nem változnak, ezért ő rekord lesz.
> - **Mit lehet kérni tőle?** A szakkörtől jelentkezést: `SignUp(student)`.
> - **Mit válaszol?** Négyféle eredmény lehet, ezért felsorolást: `SignUpResult`.

**Működés:**

1. `Student` rekord: `Name`, `Grade`. `SignUpResult` felsorolás: `Enrolled`, `WaitingList`, `AlreadySignedUp`, `TooYoung`.
2. `Club` osztály: `Name`, `Capacity`, `MinGrade` (csak olvasható). Két konstruktora van: a rövidebb (név, férőhely) a `LowestGrade` konstanssal (9) hívja a hosszabbat. Nem pozitív férőhelyre kivétel jár.
3. A tagok és a várólista két privát, `readonly` lista; kifelé `Members` és `Waiting` néven másolat megy belőlük. Az `IsFull` számított tulajdonság.
4. `SignUpResult SignUp(Student student)`: aki már tag vagy várólistás, azt nem veszi fel újra; aki nem éri el a legkisebb évfolyamot, azt elutasítja; ha a szakkör megtelt, a tanuló a várólista végére kerül; különben tag lesz.
5. A főprogram beolvassa a szakköröket: a kétadatos sorból a rövidebb, a háromadatosból a hosszabb konstruktorral készít objektumot.
6. Sorban feldolgozza a jelentkezéseket. A szakkört a neve alapján keresi meg; ha nincs ilyen szakkör, a jelentkezést külön számolja.
7. A kiírandó eredmények:
   - 1\. feladat: hány jelentkezés volt, és ebből mennyi lett felvétel, várólista, ismételt jelentkezés, túl fiatal jelentkező, ismeretlen szakkör.
   - 2\. feladat: szakkörönként, a fájl sorrendjében a létszám és a férőhely (a megtelt szakkört jelöld), a tagok névsora ábécérendben, és a várólista a jelentkezés sorrendjében.
   - 3\. feladat: melyik szakkörre várnak a legtöbben?
   - 4\. feladat: ki jár a legtöbb szakkörre?
   - 5\. feladat: kérj be egy nevet, és írd ki, melyik szakkörnek tagja, és melyiknél hányadik a várólistán. Ha egyik szakkörnél sem szerepel, azt írd ki.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A két fájl | `felvéve 24, várólistán 5, ismételt 2, túl fiatal 2, ismeretlen szakkör 1`: együtt 34 |
| A Sakk (kétadatos sor) | a rövidebb konstruktorral jön létre: Gál Hanna (9. évfolyam) tag lett |
| Gál Hanna és Dudás Bence (9. évfolyam) a Programozásra | túl fiatal: a szakkör a 10. évfolyamtól látogatható |
| Pintér Levente másodszor a Robotikára | ismételt jelentkezés: már várólistán van |
| Fodor Gergő a Programozásra | várólista: az ötödik helyet Tar Viktória kapta |
| «Illés Nóra» | `Robotika: várólistán a 3. helyen`, `Színjátszó: tag` |
| «Rigó Tamás» | `Nem jár egyik szakkörre sem.` |
| `clubs[0].Members.Clear();` a 2. feladat előtt | a kimenet nem változik: a másolat ürült ki |

**Továbbfejlesztési lehetőségek:**

- `bool Leave(string name)`: a tag kilép, és a várólista első tanulója lép a helyére. Próbáld ki: Antal Lili kilép a Robotikából.
- Egy tanuló legfeljebb két szakkörre járhasson. Melyik osztály tudja ezt ellenőrizni? (Egyik `Club` sem lát a másikba: olyan osztály kell, amely az összes szakkört ismeri, ahogy a 19.4 boltja a termékeit.)

---

## Összefoglalás

- **Több konstruktor:** eltérő paraméterlistával. A rövidebb a `: this(…)` hívással a hosszabbra épít, így az ellenőrzés egy helyen áll. Ha a konstruktor kivételt dob, az objektum nem jön létre.
- **Alapértelmezett paraméterérték:** `int minutes = 30`; a paraméter a híváskor elhagyható, vagy névvel megadható (`minutes: 15`).
- **Az objektum saját listája:** `private readonly List<T>` mező. Változtatni csak ellenőrző metóduson át lehet, kifelé másolat megy (`ToList`). A `readonly` a hivatkozást rögzíti, nem a lista tartalmát.
- **Tárolt adat, számított tulajdonság, metódus:** ami kiszámolható, azt ne tárold; ha külső adat is kell hozzá, metódus lesz belőle (`AgeIn(int year)`).
- **Együttműködő objektumok:** minden adatért egy osztály felel, a többi kér tőle. A rábízott objektumokat az osztály lehetőleg nem adja ki a kezéből.
- **Többféle eredmény:** ha a `bool` kevés, a metódus felsorolást ad vissza (`SaleResult`), és a főprogram dönti el, mit ír ki hozzá.
- **Metódus-túlterhelés:** ugyanaz a név, más paraméterlista; a rövidebb változat a hosszabbat hívja.

A fejezet mintái egy programban:

```csharp
#nullable disable
Bus first = new("1. busz", 3);
Bus second = new("2. busz");                             // a rövidebb konstruktor: 4 ülés

string[] names = ["Antal Lili", "Bodó Máté", "Cseh Anna", "Bodó Máté", "Dudás Bence", "Erdős Dóra"];
foreach (string name in names)
{
    Bus bus = first;
    BoardResult result = first.Board(name);
    if (result == BoardResult.Full)                      // ha az első megtelt, a második következik
    {
        bus = second;
        result = second.Board(name);
    }
    Console.WriteLine($"{name}: {bus.Name}, {Describe(result)}");
}

List<string> copy = first.Passengers;                    // másolat: a busz listája nem ez
copy.Add("potyautas");
Console.WriteLine($"{first.Name}: {first.Passengers.Count} utas, szabad hely: {first.FreeSeats}");
Console.WriteLine(first);
Console.WriteLine(second);

try
{
    Bus wrong = new("3. busz", 0);
}
catch (ArgumentOutOfRangeException ex)
{
    Console.WriteLine($"Hibás adat: {ex.ParamName}");
}

static string Describe(BoardResult result) => result switch
{
    BoardResult.Boarded => "felszállt",
    BoardResult.AlreadyOnBoard => "már a buszon ül",
    _ => "nem fért fel",
};

enum BoardResult                                         // a rövidség kedvéért itt egy fájlban
{
    Boarded,
    AlreadyOnBoard,
    Full,
}

class Bus
{
    public const int DefaultSeats = 4;

    private readonly List<string> passengers = [];       // a lista a buszé, kívülről nem látszik

    public string Name { get; }
    public int Seats { get; }

    public int FreeSeats => Seats - passengers.Count;
    public List<string> Passengers => passengers.ToList();           // kifelé csak másolat megy

    public Bus(string name, int seats)                   // minden ellenőrzés itt van
    {
        if (seats <= 0)
        {
            throw new ArgumentOutOfRangeException(nameof(seats), seats, "Az ülések száma csak pozitív lehet.");
        }
        Name = name;
        Seats = seats;
    }

    public Bus(string name) : this(name, DefaultSeats)   // a rövidebb a hosszabbra épít
    {
    }

    public BoardResult Board(string passenger)
    {
        BoardResult result;
        if (passengers.Contains(passenger))
        {
            result = BoardResult.AlreadyOnBoard;
        }
        else if (FreeSeats == 0)
        {
            result = BoardResult.Full;
        }
        else
        {
            passengers.Add(passenger);
            result = BoardResult.Boarded;
        }
        return result;
    }

    public override string ToString() => $"{Name} ({passengers.Count}/{Seats}): {string.Join(", ", passengers)}";
}
```

A kimenete:

```text
Antal Lili: 1. busz, felszállt
Bodó Máté: 1. busz, felszállt
Cseh Anna: 1. busz, felszállt
Bodó Máté: 1. busz, már a buszon ül
Dudás Bence: 2. busz, felszállt
Erdős Dóra: 2. busz, felszállt
1. busz: 3 utas, szabad hely: 0
1. busz (3/3): Antal Lili, Bodó Máté, Cseh Anna
2. busz (2/4): Dudás Bence, Erdős Dóra
Hibás adat: seats
```

## Mit ír ki?

Először gondold végig, csak utána futtasd!

**1.** Pizzák:

```csharp
Pizza first = new("margherita");
Console.WriteLine($" A: {first}");
Pizza second = new("sonkás", 45);
Console.WriteLine($" B: {second}");
Pizza third = new("gombás", 28, true);
Console.WriteLine($" C: {third}");
Console.WriteLine($"D: {first.IsBiggerThan(second)} {first.IsBiggerThan(third)}");

class Pizza
{
    public string Name { get; }
    public int Size { get; }
    public bool ExtraCheese { get; }

    public int Price => Size * 80 + (ExtraCheese ? 400 : 0);

    public Pizza(string name, int size, bool extraCheese)
    {
        Console.Write("[3]");
        Name = name;
        Size = size;
        ExtraCheese = extraCheese;
    }

    public Pizza(string name, int size) : this(name, size, false)
    {
        Console.Write("[2]");
    }

    public Pizza(string name) : this(name, 32)
    {
        Console.Write("[1]");
    }

    public bool IsBiggerThan(Pizza other) => Size > other.Size;

    public override string ToString() => $"{Name}, {Size} cm, {Price} Ft";
}
```

**2.** Csapat:

```csharp
Team team = new("Sasok");
Player lili = new("Lili");
team.Add(lili);
team.Add(new Player("Máté"));

List<Player> copy = team.Players;
copy.Add(new Player("Zalán"));
Console.WriteLine($"A: {copy.Count} {team.Count}");

copy[0].Score();
lili.Score();
Console.WriteLine($"B: {team.Goals}");

copy.Clear();
Console.WriteLine($"C: {copy.Count} {team.Count} {team.Goals}");

Console.WriteLine($"D: {team.Add(lili)} {team.Add(new Player("Lili"))} {team.Count}");

class Player
{
    public string Name { get; }
    public int Goals { get; private set; }

    public Player(string name)
    {
        Name = name;
    }

    public void Score()
    {
        Goals++;
    }
}

class Team
{
    private readonly List<Player> players = [];

    public string Name { get; }
    public int Count => players.Count;
    public int Goals => players.Sum(p => p.Goals);
    public List<Player> Players => players.ToList();

    public Team(string name)
    {
        Name = name;
    }

    public bool Add(Player player)
    {
        bool isNew = !players.Contains(player);
        if (isNew)
        {
            players.Add(player);
        }
        return isNew;
    }
}
```

## Kapott program: büférendelés

A `ch19-buffet-order.cs` fájl a jegyzet `given-programs` mappájában van. Az iskolai büfé rendeléseit összesíti. Lefut, de **a kimenete képtelenség**: nézd végig, mielőtt a kódhoz nyúlsz.

```csharp
#nullable disable
Order first = new("Antal Lili");
first.Items.Add(new OrderItem("szendvics", 650, 2));
first.Items.Add(new OrderItem("tea", 300, 1));
Console.WriteLine($"{first.Customer}: {first.Total()} Ft");

Order second = new("", 150);
second.Items.Add(new OrderItem("pizzaszelet", 890, 2));
Console.WriteLine($"{second.Customer}: {second.Total()} Ft");

Order third = new("Cseh Anna", 10);
third.Items.Add(new OrderItem("kakaós csiga", 420, -3));
third.Items.Add(new OrderItem("üdítő", 450, 1));
Console.WriteLine($"{third.Customer}: {third.Total()} Ft");

first.Items.Clear();
Console.WriteLine($"{first.Customer}: {first.Total()} Ft");

record OrderItem(string Name, int UnitPrice, int Quantity);

class Order
{
    public string Customer;
    public int DiscountPercent;
    public List<OrderItem> Items = [];

    public Order(string customer)
    {
        if (string.IsNullOrWhiteSpace(customer))
        {
            throw new ArgumentException("A megrendelő neve nem lehet üres.", nameof(customer));
        }
        Customer = customer;
        DiscountPercent = 0;
    }

    public Order(string customer, int discountPercent)
    {
        Customer = customer;
        DiscountPercent = discountPercent;
    }

    public int Total()
    {
        int sum = 0;
        foreach (OrderItem item in Items)
        {
            sum += item.UnitPrice * item.Quantity;
        }
        return sum - sum * DiscountPercent / 100;
    }
}
```

**Előbb értsd meg:**

1. A kimenet melyik sorai képtelenek, és a főprogram melyik sora okozza őket?
2. A két konstruktor közül melyik ellenőriz? Mi maradt ki a másikból, és miért könnyű ezt elfelejteni?
3. Ki vigyáz most a tételek listájára? Sorold fel, mi mindent tehet vele a főprogram.

**Módosítsd:**

1. Az osztály és a rekord kerüljön külön fájlba. Az `Order` teljes konstruktora ellenőrizze a nevet és a kedvezményt (0 és 50 százalék között; `MaxDiscountPercent` konstans), a rövidebb `this(…)` hívással épüljön rá. A `Customer` és a `DiscountPercent` csak olvasható tulajdonság legyen.
2. A tételek listája privát, `readonly` mező legyen. Tételt az `Add(string name, int unitPrice, int quantity)` metódus vegyen fel (nem pozitív árra vagy mennyiségre kivétel); kifelé másolat menjen.
3. A `Total` legyen számított tulajdonság, és írj `ToString` metódust. A főprogram a hibás rendeléseket `try`–`catch` blokkal kezelje.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Az eredeti program | `: -890 Ft`, `Cseh Anna: -729 Ft`, a végén `Antal Lili: 0 Ft` |
| `new Order("", 150)` a javított programban | `ArgumentException`, a hibás adat: `customer` |
| `new Order("Bodó Máté", 150)` | `ArgumentOutOfRangeException`, a hibás adat: `discountPercent` |
| −3 kakaós csiga | `ArgumentOutOfRangeException`, a hibás adat: `quantity`; Cseh Anna rendelése 405 Ft |
| `first.Items.Clear();` | Antal Lili rendelése 1600 Ft marad |

## Gyakorló feladatok

Mindegyikben külön fájlba kerüljön az osztály; a főprogram csak bekér, meghív és kiír.

1. **Lépésszámláló.** A 18. fejezet gyakorló feladatának `StepCounter` osztálya kapjon paraméter nélküli konstruktort is: ekkor a napi cél 8000 lépés (konstans). Az ellenőrzés maradjon egy helyen.
2. **Időpont szövegből.** A 19.1 feladat `Appointment` osztálya kapjon negyedik konstruktort, amely a kezdést szövegként várja: `new Appointment("Gál Hanna", "11:45")` (`TimeOnly.Parse`). Melyik konstruktorra épül?
3. **Kockapohár.** A `DiceCup` konstruktora a kockák számát kapja (1 és 6 között); a paraméter nélküli változat 5 kockával dolgozik. A `Roll(Random random)` az összes kockát újradobja; a dobások listája privát. `Sum`, `CountOf(int value)`, `AllSame`, és a dobások másolata.
4. **Bevásárlólista.** A `ShoppingList` privát listában őrzi a tételek nevét. `bool Add(string item)`: üres nevet és már szereplő tételt nem vesz fel (a kis- és nagybetű ne számítson). `bool Remove(string item)`; `Items`: ábécérendbe rendezett másolat. A főprogram menüt adjon.
5. **Osztályzatok.** A `Subject` (tantárgy) privát listában őrzi a jegyeket. `bool Add(int grade)`: csak 1 és 5 közötti jegyet fogad el. `Count`, `Average` (jegy nélkül 0). Két konstruktor: csak névvel, illetve névvel és a kezdő jegyek tömbjével; a második minden jegyet az `Add` metódussal vegyen fel.
6. **Használt autók.** A `used-cars.csv` (14.7) alapján: `UsedCar` osztály `KmPerYear(int currentYear)` és `IsCheaperThan(UsedCar other)` metódussal. Melyik autót használták a legkevesebbet évente?
7. **Kölcsönzés.** A `rentals.csv` (9.5) alapján: a `Rental` osztály maga számolja ki a napok számát és a díjat; a díjszabás számai névvel ellátott konstansok legyenek. A főprogramban ne maradjon számolás.
8. **Flotta.** A 19.3 feladathoz írj `Fleet` osztályt, amely privát listában őrzi az autókat. `bool Add(Car car)`: ugyanaz a rendszám nem szerepelhet kétszer. `TotalTax(int year)`, `MostTaxed(int year)`. Az utóbbi kiad egy `Car` objektumot: miért nem baj ez itt?
9. **Leltár.** A 19.4 feladat boltja kapjon `StockValue` számított tulajdonságot (a raktáron lévő áru összértéke) és `Remove(string name)` metódust, amely csak kifogyott terméket töröl. Mi legyen a `Remove` eredménye: `bool`, felsorolás vagy kivétel? Indokold meg.
10. **Keresd meg!** A lista másolása helyett „csak olvasható nézet” is adható. Keresd meg a Microsoft Learn oldalán a `List<T>.AsReadOnly` metódust! Mi történik, ha a kapott nézeten `Add` metódust hívnál? Mit mutat a nézet, ha utána új szám kerül a műsorba, és miben más ez, mint a `ToList` másolat? Próbáld ki a 19.2 feladaton.

> **Vizsgaszemmel.** A saját osztály konstruktorát és metódusait a feladatlap jellemzően név szerint megadja.
>
> - **A konstruktor paraméterlistáját pontosan úgy írd meg,** ahogy a feladat kéri, ugyanabban a sorrendben. Második konstruktort csak akkor írj, ha a feladat kéri.
> - **A leggyakoribb a fájl sorából építő konstruktor** (`new Car(line)`, 9.4): darabolás, átalakítás, értékadás.
> - **Lista az osztályban:** ha a feladat nem ír elő védelmet, az egyszerű `{ get; } = [];` tulajdonság is megfelel. A privát lista és a másolat akkor kerüljön bele, ha marad rá időd.
> - **Ha az értékhez paraméter kell, metódust írj; ha nem, tulajdonságot.** A feladat szövege többnyire meg is mondja, melyiket várja.

<!-- pdf-page-break -->

# 20 – Statikus tagok és osztályok

| | |
|---|---|
| **Témakör** | statikus mező, tulajdonság és metódus: ami az egész osztályé; gyártó metódus (`Parse`); statikus osztály; közös állandók: `const` és `static readonly`; bővítő metódus |
| **Előfeltétel** | 18–19. fejezet: egységbe zárás, több konstruktor; 05. fejezet: `static` metódus a `Program.cs` fájlban; 12.1 feladat: `TimeOnly`; a 20.5 feladathoz 12–16. fejezet: LINQ |
| **Törzsfeladatok** | 20.1, 20.2, 20.3, 20.4, 20.5 |
| **Becsült idő** | kb. 8 tanóra |
| **Forrás** | a 20.2 és a 20.5 feladat Molnár Judit Zita feladatai és gyűjtései alapján készült |

Eddig minden mező, tulajdonság és metódus egy-egy objektumhoz tartozott: minden SIM-kártyának saját egyenlege, minden hordónak saját vízszintje volt. Van azonban, ami nem egy objektumé, hanem **az egész osztályé**: hány futó nevezett eddig, mennyibe kerül a felnőtt jegy, hogyan kell a kilométert mérföldre váltani. Ezeket jelöli a `static` kulcsszó.

Statikus tagot az első órától használsz. A `Console.WriteLine`, az `int.Parse`, a `Math.Round`, a `File.ReadAllLines` és a `string.Join` mind statikus metódus: nem egy objektumon hívod, hanem az osztály nevén át. Az `int.MaxValue` és a `Math.PI` statikus adat. A `Program.cs` végére írt saját metódusaid előtt is ott állt a `static` szó (5. fejezet). Ebben a fejezetben a saját osztályaid kapnak statikus tagokat.

| | Példánytag | Statikus tag |
|---|---|---|
| Kié? | egy-egy objektumé | az osztályé |
| Hány van belőle? | objektumonként egy | egyetlen, akárhány objektum van |
| Hogyan éred el? | objektumon át: `runner.Name` | az osztály nevén át: `Runner.Count` |
| Mit lát a metódusa? | a példány és az osztály tagjait is | csak a statikus tagokat: nincs `this` |

---

## 20.1 Rajtszámok

**Cél:** egy futóverseny nevezéseit rögzíti a program. Minden futó a nevezés sorrendjében kap rajtszámot. Azt, hogy hol tart a számozás, nem egy-egy futó tudja, hanem a `Runner` osztály. A nevezések szövegként érkeznek (`név;születési év`), és ezekből is az osztály készít futót.

**Minta kimenet:**

```text
Nevezők száma a nevezés előtt: 0
  1. Fehér Zalán (2009)
  2. Cseh Anna (2011)
     Hibás nevezés (;2010): a név nem lehet üres.
  3. Barta Olivér (2008)
     Hibás nevezés (Dudás Bence;kétezer): a születési év nem szám.
  4. Erdős Dóra (2010)
Nevezők száma: 4
A legfiatalabb: Cseh Anna, a rajtszáma 2.
```

> **Új elem: statikus mező, tulajdonság és metódus**
>
> <!-- pdf-breakable -->
>
> A `static` szóval jelölt tag nem a példányoké, hanem az osztályé.
>
> ```csharp
> private static int count;                    // az osztályé: egyetlen van belőle
>
> public static int Count => count;
> ```
>
> - **Statikus mező:** egyetlen van belőle, akárhány futó jön létre, és akkor is létezik, amikor még egy sincs. A konstruktor minden új futónál növeli, és az új értéket adja a futónak rajtszámként: `count++;`, majd `Number = count;`.
> - **Statikus tulajdonság:** az osztály nevén át éred el: `Runner.Count`. Objektumon át nem megy: a `runner.Count` fordítási hiba (`CS0176`).
> - **Statikus metódus:** akkor is hívható, amikor még egyetlen futó sincs, hiszen éppen ő készíti el. Az ilyen metódust **gyártó metódusnak** (factory method) hívják; így működik az `int.Parse` és a `TimeOnly.Parse` is.
>
> ```csharp
> public static Runner Parse(string text)
> {
>     string[] parts = text.Split(';');
>     return new Runner(parts[0], int.Parse(parts[1]));
> }
> ```
>
> - **A statikus metódusnak nincs `this` objektuma.** Nem tartozik példányhoz, ezért a példány tagjait (`Name`, `Number`) nem látja (`CS0120`). Fordítva nincs akadály: a konstruktor és a példány metódusai elérik a statikus tagokat.
> - A 19.3 feladat kérdésére is ez a válasz: a sorból építő konstruktor helyett írható `Car.Parse(line)` gyártó metódus, amely előbb darabol, utána hívja az ellenőrző konstruktort.
> - *Más nyelvben:* a JavaScript osztályaiban ugyanez a szó jelöli (`static count = 0;`), de ott a `runner.count` nem hiba, hanem `undefined`. A Pythonban az osztály törzsébe írt változó közös. A `Runner.count += 1` ezt módosítja; a `self.count += 1` viszont a példánynak készít saját változót, és a közös érték nem változik.
>
> Bővebben: [statikus osztályok és tagok](https://learn.microsoft.com/dotnet/csharp/programming-guide/classes-and-structs/static-classes-and-static-class-members)

**Működés:**

1. `Runner` osztály: `Number`, `Name`, `BirthYear` (csak olvasható). A konstruktor nevet és születési évet kap; üres névre `ArgumentException` jár.
2. Privát statikus mező számolja az eddig létrehozott futókat; kívülről a statikus `Count` tulajdonságon át olvasható. A konstruktor az ellenőrzés **után** növeli a számlálót, és az értékét adja rajtszámnak.
3. `static Runner Parse(string text)`: a `név;születési év` alakú szövegből futót készít.
4. A `ToString` alakja: `  1. Fehér Zalán (2009)`; a rajtszám 3 karakter széles.
5. A főprogram kiírja a nevezők számát (még a nevezések előtt), majd sorban feldolgozza a hat nevezést: `Fehér Zalán;2009`, `Cseh Anna;2011`, `;2010`, `Barta Olivér;2008`, `Dudás Bence;kétezer`, `Erdős Dóra;2010`. A hibás nevezést `try`–`catch` kezeli: az üres névre és a nem szám évre más-más üzenet jár (10.2).
6. A végén írd ki a nevezők számát, majd a legfiatalabb futó nevét és rajtszámát.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A hat nevezés | négy futó; a rajtszámok 1-től 4-ig, hézag nélkül |
| A harmadik nevezés (`;2010`) | hibás, és **nem kap rajtszámot**: a 3-ast Barta Olivér kapja |
| `Runner.Count` a nevezések előtt | `0`: a statikus tag objektum nélkül is létezik |
| `runners[0].Count` | fordítási hiba (`CS0176`) |
| `Console.WriteLine(Name);` a `Parse` metódusban | fordítási hiba (`CS0120`) |
| A `count` mező és a `Count` tulajdonság elől törlöd a `static` szót (a főprogram `Runner.Count` sorait is kiveszed) | minden futó rajtszáma 1: mindegyiknek saját, nulláról induló számlálója van |

**Továbbfejlesztési lehetőségek:**

- A rajtszámok 101-től induljanak. Hány helyen kell a programot módosítani?
- Írd meg a 19.3 feladat `Car` osztályához a `Car.Parse(line)` gyártó metódust és az ellenőrző konstruktort (rendszám, év, teljesítmény).

> **Háttér: miért éppen „static”?**
>
> A szó a C nyelvből származik (1970-es évek). Ott azokat a változókat jelöli, amelyeknek a program teljes futása alatt megvan a helyük a memóriában: nem jönnek létre és nem szűnnek meg minden függvényhívással, mint a helyi változók, hanem „egy helyben állnak”. A C++ ezt a szót vette át az osztályok közös tagjaira, tőle pedig a Java és a C#.
>
> A név tehát nem azt jelenti, hogy az érték nem változhat: a `count` nagyon is változik. Azt jelenti, hogy a tag nem az objektumokkal együtt születik és szűnik meg, hanem egyetlen példányban él, amíg a program fut.

---

## 20.2 Átváltó segédosztály

**Cél:** egy segédosztály, amely mértékegységeket vált át. Nincs saját adata, ezért nem kell belőle objektumot létrehozni, ahogy a `Math` vagy a `Console` osztályból sem.

**Minta kimenet:**

```text
Hőmérséklet (°C): «36,6»
36,6 °C = 97,9 °F
Távolság (km): «100»
100 km = 62,14 mérföld
Idő (perc): «135»
135 perc = 2 óra 15 perc
```

> **Új elem: statikus osztály (`static class`)**
>
> Ha egy osztálynak nincs mit példányonként tárolnia, és csak statikus tagjai vannak, legyen maga az osztály is `static`. Példány ilyenkor nem is készíthető belőle (`CS0712`); a tagjait az osztály nevén át hívod: `UnitConverter.KmToMiles(100)`.
>
> ```csharp
> static class UnitConverter
> {
>     private const double KmPerMile = 1.609344;
>
>     public static double KmToMiles(double km)
>     {
>         return km / KmPerMile;
>     }
>
>     // … a többi átváltó metódus
> }
> ```
>
> - **Mikor legyen egy metódus statikus?** Ha az eredménye csak a paramétereitől függ: ugyanarra a bemenetre mindig ugyanazt adja, és két hívás között nem őriz meg semmit (`Math.Sqrt(2)`, `UnitConverter.KmToMiles(100)`). Ha minden objektumnak saját adata van (két SIM-kártya, két hordó), példány kell.
> - A `Math` és a `Convert` ilyen statikus osztály. A `Console` és a `File` is statikus, pedig azok nem csak számolnak: konzolból és fájlrendszerből a program egyet lát, ezért ott sincs miből több példányt készíteni.
> - A beolvasott számot magyar beállítású gépen tizedesvesszővel kell beírni (`36,6`): a `double.Parse` a gép területi beállítását használja.

**Működés:**

1. `UnitConverter` statikus osztály; a váltószám privát konstans (1 mérföld = 1,609344 km).
2. `CelsiusToFahrenheit(double celsius)`: F = C · 1,8 + 32.
3. `KmToMiles(double km)`.
4. `FormatMinutes(int minutes)`: például `135` → `2 óra 15 perc`.
5. A főprogram bekér egy-egy értéket, és kiírja az átváltást (a Fahrenheit-fokot 1, a mérföldet 2 tizedesjeggyel).

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| `36,6` °C | `97,9 °F` |
| `-40` °C | `-40,0 °F` |
| `100` km, illetve `42,195` km | `62,14 mérföld`, illetve `26,22 mérföld` |
| `135` perc, illetve `59` perc | `2 óra 15 perc`, illetve `0 óra 59 perc` |
| `new UnitConverter();` a főprogramban | fordítási hiba (`CS0712`) |
| Van-e az osztálynak olyan mezője, amely két hívás között megőriz valamit? | nincs: az eredmény csak a paraméterektől függ |

**Továbbfejlesztési lehetőségek:**

- `FahrenheitToCelsius` és `MilesToKm`; ellenőrizd, hogy oda-vissza váltva az eredeti számot kapod (kerekítve).
- A `FormatMinutes` a kerek értékeket írja ki szebben: `120` → `2 óra`, `45` → `45 perc`.

---

## 20.3 Uszodabelépő

**Cél:** az uszoda pénztára belépőket ad el. Az árak és a nyitvatartás minden jegyre ugyanazok, ezért az osztály közös állandói lesznek. Este olcsóbb a belépő.

**Minta kimenet:**

```text
Felnőtt: 2 400 Ft, diák: 1 500 Ft
18:00-tól 30% kedvezmény, zárás: 21:00

09:15  felnőtt  2 400 Ft        még 705 perc
14:40  diák     1 500 Ft        még 380 perc
17:59  diák     1 500 Ft        még 181 perc
18:00  felnőtt  1 680 Ft  esti  még 180 perc
19:30  diák     1 050 Ft  esti  még 90 perc
Bevétel: 8 130 Ft, ebből esti: 2 730 Ft
21:00: zárás után nincs belépés.
```

> **Új elem: `const` és `static readonly`**
>
> A közös, nem változó értéknek kétféle írásmódja van:
>
> | | `const` | `static readonly` |
> |---|---|---|
> | Mikor kap értéket? | fordításkor: az érték a kódba van írva | futás közben, egyszer, az osztály első használata előtt |
> | Milyen típusú lehet? | szám, szöveg, logikai érték, felsorolás | bármilyen: `TimeOnly`, `DateTime`, tömb, saját osztály |
> | Hogyan éred el? | az osztály nevén át | az osztály nevén át |
>
> ```csharp
> public const int AdultPrice = 2400;
> public const int StudentPrice = 1500;
> public const int EveningDiscountPercent = 30;
>
> public static readonly TimeOnly EveningFrom = new(18, 0);
> public static readonly TimeOnly ClosesAt = new(21, 0);
> ```
>
> - A `const` magától az osztályé: a `static` szót nem kell, és nem is lehet elé írni (`CS0504`).
> - A `TimeOnly` értéke `new` hívással készül, ezt a fordító nem tudja előre kiszámolni: `const` nem lehet belőle (`CS0283`), `static readonly` igen. Ez a 19.2 feladat `readonly` mezőjének statikus párja: egyszer kap értéket, utána nem írható (`CS0198`).
> - A példány tagjai szabadon használják a közös állandókat: a `Price` az árakból, az `IsEvening` az `EveningFrom` értékéből számol.
>
> Bővebben: [`const`](https://learn.microsoft.com/dotnet/csharp/language-reference/keywords/const), [`readonly`](https://learn.microsoft.com/dotnet/csharp/language-reference/keywords/readonly)

**Működés:**

1. `TicketKind` felsorolás: `Adult`, `Student`.
2. `PoolTicket` osztály. A közös állandói: a felnőtt jegy 2400 Ft, a diákjegy 1500 Ft, az esti kedvezmény 30 százalék (`const`); az esti jegy 18:00-tól jár, az uszoda 21:00-kor zár (`static readonly TimeOnly`).
3. `Kind` és `EnteredAt` (csak olvasható). Aki záráskor vagy utána érkezik, annak a konstruktor nem ad jegyet (kivétel).
4. `IsEvening`, `Price` és `MinutesLeft` (a zárásig hátralévő percek) számított tulajdonság. Két `TimeOnly` különbsége `TimeSpan`: `(ClosesAt - EnteredAt).TotalMinutes`.
5. A főprogram először az árlistát írja ki **az állandókból**, nem beírt számokból. Utána létrehozza az öt jegyet (felnőtt 9:15, diák 14:40, diák 17:59, felnőtt 18:00, diák 19:30), és soronként kiírja az adataikat.
6. Írd ki a bevételt, és ebből az esti jegyek bevételét. Végül próbálj jegyet kérni 21:00-ra.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Az öt jegy | bevétel: 8 130 Ft, ebből esti: 2 730 Ft |
| A 17:59-es és a 18:00-s jegy | az első még teljes árú, a második esti |
| Esti diákjegy | 1 050 Ft (1500 Ft mínusz 30%) |
| Jegy 21:00-ra | kivétel; a program üzenetet ír, és nem áll le |
| `PoolTicket.AdultPrice = 100;` | fordítási hiba (`CS0131`) |
| `PoolTicket.EveningFrom = new TimeOnly(12, 0);` | fordítási hiba (`CS0198`) |
| `public const TimeOnly EveningFrom = new(18, 0);` | fordítási hiba (`CS0283`) |

> **Jó tudni: a közös, írható adat veszélye**
>
> Próbáld ki: az `AdultPrice` sorát írd át erre: `public static int AdultPrice = 2400;`, és a főprogramban az első két jegy létrehozása után írd le: `PoolTicket.AdultPrice = 1;`. A két jegy együtt már nem 3 900, hanem 1 501 forintot ér: a **korábban eladott** felnőtt jegy ára is megváltozott.
>
> A statikus, írható adat az egész programban közös, ezért nehéz követni, ki és mikor írta át; az automatikus tesztek is zavarják egymást rajta (25. fejezet). A közös adat ezért legyen állandó (`const`, `static readonly`), vagy maradjon az osztályon belül, mint a 20.1 feladat privát számlálója. A bevételt sem statikus mező gyűjti: a főprogram a jegyek listájából számolja ki, a 19.4 feladatban pedig a bolt objektum őrizte.

**Továbbfejlesztési lehetőségek:**

- Legyen nyugdíjasjegy is (`Senior`, 1200 Ft). Hány helyen kell a programot módosítani?
- Az esti kedvezmény 18:00 helyett 17:30-tól járjon. Melyik jegy ára változik meg a mintában?

---

## 20.4 Eredménylista

**Cél:** egy 5 km-es futás eredménylistáját írja ki a program. A kiíráshoz néhány apró művelet kell: másodpercből `perc:másodperc`, névből monogram, hosszú név rövidítése. Ezeket **bővítő metódusként** írod meg: úgy hívhatók, mintha az `int`, a `string` és a lista saját metódusai volnának.

**Minta kimenet:**

```text
5 km, eredmények:
  1. FZ  Fehér Zalán       18:45
  2. CA  Cseh Anna         19:02
  3. SB  Szentgyörgyvári…  20:03
  4. BO  Barta Olivér      21:57
  5. ED  Erdős Dóra        25:58
Az első és az utolsó között: 7:13
Átlagos idő: 21:09
True
True
```

> **Új elem: bővítő metódus (`this` a paraméter előtt)**
>
> ```csharp
> static class FormatExtensions
> {
>     public static string ToClock(this int seconds)
>     {
>         return $"{seconds / 60}:{seconds % 60:D2}";
>     }
>
>     // … a többi bővítő metódus
> }
> ```
>
> - A bővítő metódus (extension method) **statikus osztály statikus metódusa**, amelynek első paramétere előtt a `this` szó áll. Ettől úgy hívható, mintha a paraméter típusának saját metódusa volna: `1125.ToClock()`.
> - Ez csak írásmód: a fordító a `1125.ToClock()` hívásból `FormatExtensions.ToClock(1125)` hívást készít. Az `int` típus nem változik meg, és a bővítő metódus a típus privát tagjait nem látja.
> - További paraméterei is lehetnek: a `name.Shorten(16)` hívásban a `this` paraméter a pont előtt áll, a többi a zárójelben.
> - **Így készült a LINQ:** a `Where`, a `Select`, az `OrderBy`, a `Sum` és a `Max` a .NET `Enumerable` nevű statikus osztályának bővítő metódusai. A `times.Max()` ugyanaz, mint az `Enumerable.Max(times)`. A bővítő metódust a C# 2007-ben éppen a LINQ kedvéért kapta meg (1.2).
> - *Más nyelvben:* a JavaScriptben egy meglévő típusnak utólag is adható metódus (`String.prototype.initials = …`), de ez magát a típust változtatja meg, az egész programban. A Python a beépített `str` típus ilyen bővítését nem engedi (`TypeError`).
>
> Bővebben: [bővítő metódusok](https://learn.microsoft.com/dotnet/csharp/programming-guide/classes-and-structs/extension-methods)

**Működés:**

1. `Result` rekord: `Name`, `Seconds`.
2. `FormatExtensions` statikus osztály, benne négy bővítő metódus:
   - `ToClock` (`int`): `1125` → `18:45`;
   - `Initials` (`string`): a név szavainak kezdőbetűi: `Fehér Zalán` → `FZ`;
   - `Shorten` (`string`, plusz a megengedett hossz): a hosszabb szöveg végére `…` kerül úgy, hogy az eredmény éppen a megengedett hosszú legyen;
   - `Spread` (`List<int>`): a legnagyobb és a legkisebb elem különbsége.
3. Az öt eredmény: Fehér Zalán 1125, Cseh Anna 1142, Szentgyörgyvári Boglárka 1203, Barta Olivér 1317, Erdős Dóra 1558 másodperc. A főprogram idő szerint növekvő sorrendben írja ki őket: helyezés, monogram, a név legfeljebb 16 karakteren, idő.
4. Írd ki az első és az utolsó idő különbségét, majd az átlagos időt, mindkettőt `perc:másodperc` alakban.
5. Az utolsó két sor azt mutatja meg, hogy a kétféle írásmód ugyanaz: hasonlítsd össze a `1125.ToClock()` és a `FormatExtensions.ToClock(1125)`, illetve a `times.Max()` és az `Enumerable.Max(times)` eredményét.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Az öt eredmény | a fenti lista; a különbség 7:13, az átlag 21:09 |
| `Szentgyörgyvári Boglárka` 16 karakteren | `Szentgyörgyvári…`: 15 betű és a `…` karakter |
| `"Cseh Anna".Shorten(16)` | változatlan |
| `65.ToClock()`, illetve `600.ToClock()` | `1:05`, illetve `10:00` |
| A két utolsó sor | `True`, `True` |
| Törlöd a `this` szót a `ToClock` paramétere elől | a `1125.ToClock()` nem fordul le (`CS1061`), a `FormatExtensions.ToClock(1125)` igen |
| Törlöd a `static` szót a `FormatExtensions` elől | fordítási hiba (`CS1106`): bővítő metódus csak statikus osztályban állhat |

**Továbbfejlesztési lehetőségek:**

- A `ToClock` egy óra fölött `1:02:05` alakban írja ki az időt.
- Írj `IsBetween(this int value, int min, int max)` bővítő metódust, és használd a 18.3 feladat termosztátjában.

---

## 20.5 Konferencia

**Cél:** záró feladat. Egy háromnapos konferencia előadásainak adatai összekeveredve érkeztek. A program összeállítja és fájlba írja a napi időrendet, és válaszol a szervezők kérdéseire.

**A szabályok:** az előadások minden nap 8:00-kor kezdődnek, és egymás után következnek. Minden előadást 20 perces vita követ. Azt a vitát, amely 12:00-kor vagy utána ér véget, egyórás ebédszünet követi (naponta egyszer).

**Adatfájl:** `talks.csv` (UTF-8, fejléccel, `,` elválasztóval). Oszlopok: `Nap`, `Sorszam` (a napon belül), `Hossz_perc` (az előadás hossza), `Eloado`. A sorok nincsenek időrendben.

```text
Nap,Sorszam,Hossz_perc,Eloado
2,3,31,Sárközi Lilla
2,2,30,Pintér Réka
1,2,46,Takács Judit
…
```

**Minta kimenet:**

```text
1. feladat: 19 előadás
2. feladat:
  1. nap:
    1. Rácz Zsolt
    2. Takács Judit
    …
  3. nap:
    …
    6. Erdős Kristóf
3. feladat:
  1. nap: 5:12
  2. nap: 3:12
  3. nap: 4:29
4. feladat: 58 perc: Csizmadia Gréta, Hegedűs Bence
5. feladat:
  1. nap: 16:32
  2. nap: 14:12
  3. nap: 15:29
6. feladat: Az első napon az ebédszünet 12:11-kor kezdődött.
7. feladat:
  Erdős Kristóf 3
  Rácz Zsolt 2
  Nyári Dániel 2
8. feladat: Nap (1-3): «1»
  Időpont (óra perc): «9 0»
  Előadás
9. feladat: schedule.txt kész
```

A `schedule.txt` eleje:

```text
1. nap
08:00-08:33 Rácz Zsolt
08:33-08:53 Vita
08:53-09:39 Takács Judit
09:39-09:59 Vita
09:59-10:36 Erdős Kristóf
10:36-10:56 Vita
10:56-11:51 Sárközi Bence
11:51-12:11 Vita
12:11-13:11 Ebéd
13:11-14:09 Csizmadia Gréta
…
```

> **Kapaszkodó: a szabályok egy helyen**
>
> - A konferencia szabályai (a kezdés, a vita hossza, az ebéd) minden előadásra közösek: egy statikus `Schedule` osztályba kerülnek. A percek `const`, az időpontok `static readonly TimeOnly` állandók (20.3).
> - Ide kerül az a statikus metódus is, amely egy nap időrendjét kiszámolja: `Schedule.Arrange(dayTalks)` sorban beállítja a nap előadásainak kezdését, és visszaadja, mikor kezdődik aznap az ebédszünet.
> - A `Talk` osztály innen veszi a vita hosszát: `Schedule.DiscussionMinutes`.
> - Az előadás kezdete nincs a fájlban, a program számolja ki. Ezért a `Start` tulajdonság írható (`{ get; set; }`), a vége viszont számított: `public TimeOnly End => Start.AddMinutes(Minutes);`

**Működés:**

1. Olvasd be az adatokat egy `List<Talk>` listába (a `Talk` konstruktora a fájl egy sorát kapja), és számold ki az időrendet. Írd ki, hány előadás van.
2. Írd ki az előadók nevét naponként, az előadások sorrendjében.
3. Naponként mennyi volt az előadások (vita nélküli) összes ideje? `óra:perc` alakban írd ki.
4. Mennyi ideig tartott a leghosszabb előadás, és ki tartotta? Holtverseny esetén mindenkit írj ki.
5. Naponként mikor ért véget az utolsó vita?
6. Mikor kezdődött az ebédszünet az első napon? Egész mondatban válaszolj.
7. Volt-e olyan előadó, aki többször is előadott? Írd ki a nevét és az előadásai számát, a legtöbbet előadóval kezdve; ha nincs ilyen, `Nem találtam`.
8. Kérj be egy napot (1–3) és egy időpontot (óra, perc). Írd ki, mi történt akkor: `Előadás`, `Vita`, `Ebédszünet`, `Véget ért már` vagy `Még nem kezdődött el`.
9. Írd ki a `schedule.txt` fájlba a teljes időrendet a fenti formában.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| 1–7. feladat | a minta kimenet értékei |
| 1. nap 8:00 | `Előadás` |
| 1. nap 7:59 | `Még nem kezdődött el` |
| 1. nap 8:33 | `Vita` (az első előadás éppen véget ért) |
| 1. nap 12:11, illetve 13:10 | `Ebédszünet` |
| 1. nap 13:11 | `Előadás` |
| 1. nap 16:31, illetve 16:32 | `Vita`, illetve `Véget ért már` |
| 3. nap 12:00 | `Előadás` (a 3. napon 12:22-kor kezdődik az ebéd) |
| A `schedule.txt` | 44 sor, napfejlécekkel; minden nap pontosan egy `Ebéd` sor |

**Továbbfejlesztési lehetőségek:**

- A 8. feladatnál írja ki az előadó nevét is, ha éppen előadás vagy vita van.
- A szervezők szerint egy nap legfeljebb 16:00-ig tarthat. Melyik nap lépi túl, és mennyivel?

---

## Összefoglalás

- **Statikus tag:** az osztályé, egyetlen van belőle, és az osztály nevén át éred el (`Runner.Count`, `Math.PI`). Objektum nélkül is létezik.
- **Statikus metódus:** nincs `this` objektuma, ezért a példány tagjait nem látja; a példány metódusai viszont elérik a statikus tagokat. Gyártó metódus: `Runner.Parse(text)`.
- **Statikus osztály:** csak statikus tagjai vannak, példány nem készíthető belőle. Olyan műveleteknek való, amelyek eredménye csak a paraméterektől függ.
- **Közös állandó:** `const` (fordításkor ismert szám, szöveg, logikai érték) vagy `static readonly` (bármilyen típus; egyszer kap értéket).
- **A közös, írható adat veszélyes:** a program bármely pontjáról átírható. Statikus mező legyen privát, és csak az osztály írja.
- **Bővítő metódus:** statikus osztály statikus metódusa, az első paramétere előtt `this` áll; úgy hívható, mint a típus saját metódusa. Így készült a LINQ.

A fejezet mintái egy programban:

```csharp
#nullable disable
string[] lines = ["Fehér Zalán;2,4", "Cseh Anna;0,3", "Barta Olivér;12"];
List<Parcel> parcels = [];
foreach (string line in lines)
{
    parcels.Add(Parcel.Parse(line));                     // statikus metódus: az osztály nevén át hívod
}

foreach (Parcel parcel in parcels)
{
    Console.WriteLine($"{parcel.Code}  {parcel.Recipient,-13}{parcel.WeightKg,5:F1} kg {parcel.Fee.ToForint(),9}");
}
try
{
    parcels.Add(Parcel.Parse("Dudás Bence;25"));         // túl nehéz: nem jön létre, sorszámot sem kap
}
catch (ArgumentOutOfRangeException)
{
    Console.WriteLine("A 25 kg-os csomag nem adható fel.");
}
Console.WriteLine($"Feladott csomagok: {Parcel.Count}");                 // statikus tulajdonság
Console.WriteLine($"Összesen: {parcels.Sum(p => p.Fee).ToForint()}");    // bővítő metódus
Console.WriteLine($"Legfeljebb {Shipping.MaxWeightKg} kg adható fel, {Shipping.LastPickup:HH:mm}-ig aznap indul.");

static class MoneyExtensions                             // a rövidség kedvéért itt egy fájlban
{
    public static string ToForint(this int amount) => $"{amount:N0} Ft";
}

static class Shipping                                    // statikus osztály: szabályok, saját adat nélkül
{
    public const int BaseFee = 990;
    public const int FeePerKg = 150;
    public const int MaxWeightKg = 20;
    public static readonly TimeOnly LastPickup = new(16, 30);            // TimeOnly nem lehet const

    public static int FeeFor(double weightKg) => BaseFee + (int)Math.Ceiling(weightKg) * FeePerKg;
}

class Parcel
{
    private static int count;                            // az osztályé: egyetlen számláló

    public static int Count => count;

    public string Code { get; }                          // a példányé: minden csomagnak sajátja van
    public string Recipient { get; }
    public double WeightKg { get; }

    public int Fee => Shipping.FeeFor(WeightKg);

    public Parcel(string recipient, double weightKg)
    {
        if (weightKg <= 0 || weightKg > Shipping.MaxWeightKg)
        {
            throw new ArgumentOutOfRangeException(nameof(weightKg), weightKg, "A csomag tömege nem megengedett.");
        }
        Recipient = recipient;
        WeightKg = weightKg;
        count++;
        Code = $"CS-{count:D4}";
    }

    public static Parcel Parse(string line)              // gyártó metódus: szövegből objektum
    {
        string[] parts = line.Split(';');
        return new Parcel(parts[0], double.Parse(parts[1]));
    }
}
```

A kimenete:

```text
CS-0001  Fehér Zalán    2,4 kg  1 440 Ft
CS-0002  Cseh Anna      0,3 kg  1 140 Ft
CS-0003  Barta Olivér  12,0 kg  2 790 Ft
A 25 kg-os csomag nem adható fel.
Feladott csomagok: 3
Összesen: 5 370 Ft
Legfeljebb 20 kg adható fel, 16:30-ig aznap indul.
```

## Mit ír ki?

Először gondold végig, csak utána futtasd!

**1.** Számlálók:

```csharp
Counter a = new();
Counter b = new();
a.Add();
a.Add();
b.Add();
Console.WriteLine($"A: {a.Mine} {b.Mine} {Counter.All}");

Counter c = new();
c.Add();
Console.WriteLine($"B: {c.Mine} {Counter.All}");

b = a;
b.Add();
Console.WriteLine($"C: {a.Mine} {b.Mine} {Counter.All}");

class Counter
{
    private static int all;

    public static int All => all;
    public int Mine { get; private set; }

    public void Add()
    {
        Mine++;
        all++;
    }
}
```

**2.** Jegyek:

```csharp
Ticket first = new("Anna");
Ticket second = new("Bence", 2);
Ticket third = new("Csaba");
Console.WriteLine($"A: {first} | {second} | {third}");
Console.WriteLine($"B: {Ticket.Sold} {second.IsLargerThan(first)} {first.IsLargerThan(third)}");
Console.WriteLine($"C: {second.Seats.Stars()} {Ticket.Sold.Stars()}");
Console.WriteLine($"D: {TicketExtensions.Stars(3)}");

static class TicketExtensions
{
    public static string Stars(this int count) => new string('*', count);
}

class Ticket
{
    public static int Sold { get; private set; }

    public string Owner { get; }
    public int Seats { get; }

    public Ticket(string owner, int seats)
    {
        Owner = owner;
        Seats = seats;
        Sold += seats;
    }

    public Ticket(string owner) : this(owner, 1)
    {
    }

    public bool IsLargerThan(Ticket other) => Seats > other.Seats;

    public override string ToString() => $"{Owner} ({Seats})";
}
```

**3.** Az 1. blokk `Counter` osztályával és a 2. blokk `Stars` metódusával: melyik sorok nem fordulnak le, és miért? Mit ír ki a program, ha a hibás sorokat törlöd?

```csharp
Counter counter = new();
counter.Add();                              // A
Console.WriteLine(counter.Mine);            // B
Console.WriteLine(counter.All);             // C
Console.WriteLine(Counter.All);             // D
Console.WriteLine(Counter.Mine);            // E
Counter.All = 10;                           // F
new Math();                                 // G
Console.WriteLine(Math.Max(3, 7));          // H
Console.WriteLine(5.Stars());               // I
Console.WriteLine(Math.PI);                 // J
Math.PI = 3;                                // K
```

## Kapott program: kvízverseny

A `ch20-quiz-game.cs` fájl a jegyzet `given-programs` mappájában van. Két játékos pontjait számolja egy kvízversenyen. Lefut, de **a kimenete hibás**: nézd végig, mielőtt a kódhoz nyúlsz.

```csharp
#nullable disable
Player first = new("Antal Lili");
Player second = new("Bodó Máté");

first.Answer(true);
first.Answer(true);
second.Answer(false);
second.Answer(true);

Console.WriteLine($"{first.Name}: {first.Points} pont");
Console.WriteLine($"{second.Name}: {second.Points} pont");
Console.WriteLine($"Játékosok száma: {second.PlayerCount}");

class Player
{
    private static string name;
    private static int points;
    private int playerCount;
    private int pointsPerAnswer = 10;

    public string Name => name;
    public int Points => points;
    public int PlayerCount => playerCount;

    public Player(string playerName)
    {
        name = playerName;
        playerCount++;
    }

    public void Answer(bool correct)
    {
        if (correct)
        {
            points += pointsPerAnswer;
        }
    }
}
```

**Előbb értsd meg:**

1. Mit kellene kiírnia a programnak, és mit ír ki helyette?
2. A `Player` osztály négy mezője közül melyik a játékosé, és melyik az egész osztályé? Hol áll rossz helyen a `static` szó, és hol hiányzik?
3. Miért éppen a második játékos neve jelenik meg kétszer?

**Módosítsd:**

1. Tedd a `Player` osztályt külön fájlba. A név és a pontszám a játékosé legyen: tulajdonság, kívülről csak olvasható.
2. A játékosok száma az osztályé: privát statikus mező, kívülről a statikus `Count` tulajdonságon át olvasható. A főprogram az osztály nevén át kérdezze le.
3. A helyes válaszért járó pont legyen névvel ellátott, nyilvános konstans.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Az eredeti program | kétszer `Bodó Máté: 30 pont`, majd `Játékosok száma: 1` |
| A javított program | `Antal Lili: 20 pont`, `Bodó Máté: 10 pont`, `Játékosok száma: 2` |
| `first.Count` a főprogramban | fordítási hiba (`CS0176`) |
| `Player.PointsPerAnswer = 50;` | fordítási hiba (`CS0131`) |

## Gyakorló feladatok

1. **Sorszámkiadó.** Minden új `QueueTicket` a következő sorszámot kapja (`A001`, `A002`, …); a számláló az osztály privát statikus mezője. Mi történik a számozással, ha a programot újraindítod?
2. **Üvegbetét.** Statikus `BottleDeposit` osztály, benne a betétdíj konstansként (50 Ft). `Refund(int bottles)`: mennyi jár vissza; `BottlesNeeded(int amount)`: hány üveget kell visszavinni egy adott összegért?
3. **Jelszószabályok.** Statikus `PasswordRules` osztály: az `IsValid(string password)` akkor igaz, ha a jelszó legalább 8 karakter, és van benne számjegy és nagybetű; a `Missing(string password)` felsorolja, mi hiányzik. A legkisebb hossz konstans.
4. **Gépjárműadó.** A 19.3 feladat `Car` osztálya kapjon ellenőrző konstruktort (rendszám, év, teljesítmény) és `static Car Parse(string line)` gyártó metódust; a sorból építő konstruktor szűnjön meg. A díjsávok számai kerüljenek névvel ellátott állandókba.
5. **Két kocka.** A `Die` osztály konstruktora az oldalak számát kapja; a `Roll()` dob. Először minden kockának legyen saját generátora: `private readonly Random random = new(2026);`. Dobj négyszer két hatoldalú kockával: mit veszel észre? Javítsd ki úgy, hogy a generátor közös legyen (`private static readonly`).
6. **Bővítő metódusok szövegre.** `IsPalindrome` (elölről és hátulról ugyanaz, 4. fejezet), `WordCount` (a szavak száma), `Repeat(int times)` (a szöveg egymás után többször).
7. **Bővítő metódusok számra és listára.** `IsEven` (`int`), `DigitSum` (`int`: a számjegyek összege), `SecondLargest` (`List<int>`: a második legnagyobb érték).
8. **Kölcsönzés.** A 19. fejezet 7. gyakorló feladatában a díjszabás állandói és a díj kiszámítása kerüljön egy statikus `RentalRules` osztályba. Mi marad a `Rental` osztályban?
9. **Statikus vagy nem?** Döntsd el, és indokold meg, melyik legyen statikus: a tanuló neve; az iskola neve egy olyan programban, amely egyetlen iskola tanulóit kezeli; az érettségi ponthatárai; egy metódus, amely egy számlista átlagát adja; a kosár végösszege; a következő kiadható számlaszám.
10. **Keresd meg!** A C# 14-ben a bővítő tagoknak új írásmódja is van: az `extension` blokk. Keresd meg a Microsoft Learn oldalán ([`extension`](https://learn.microsoft.com/dotnet/csharp/language-reference/keywords/extension))! Írd át vele a 20.4 feladat `FormatExtensions` osztályát. Mit tud az új írásmód, amit a régi nem? Próbáld ki egy `IsBlank` bővítő **tulajdonsággal**.

> **Vizsgaszemmel.** A `static` szóval minden konzolos programban találkozol: a `Program.cs` végére írt saját metódusok ilyenek.
>
> - **Statikus akkor legyen egy tag,** ha a feladat ezt a szót használja, vagy ha a metódusnak nincs szüksége az objektum adataira.
> - **Az osztályba írt metódus alapból nem statikus:** a `Program.cs` végén kiírod a `static` szót (5. fejezet), az osztályban csak akkor, ha a tag az egész osztályé.
> - **Ha a fordító `CS0120` hibát ad,** statikus metódusból próbálsz példánytagot elérni. Vagy a metódus ne legyen statikus, vagy kapja meg paraméterként az objektumot.
> - **A feladatban szereplő számokat** (ár, határ, százalék) tedd névvel ellátott konstansba: könnyebb ellenőrizni és javítani.

<!-- pdf-page-break -->

# 21 – Öröklődés: ősosztály és leszármazott

| | |
|---|---|
| **Témakör** | ősosztály és leszármazott; a `base(…)` konstruktorhívás; mit örököl a leszármazott (`private`, `protected`); több szint, az `object` mint közös ős; futás idejű típus (`is`, `OfType`) |
| **Előfeltétel** | 18–19. fejezet: egységbe zárás, konstruktor-túlterhelés (`this(…)`); 08. fejezet: a `ToString` felülírása; 09. fejezet: beolvasás fájlból; 12–16. fejezet: LINQ |

Egy flottában személyautók, teherautók és motorok vannak. Mindegyiknek van rendszáma, márkája és gyártási éve, de mindegyiknek van saját adata is. Ha mindhármat külön, egymástól függetlenül írnád meg, a közös részt háromszor kellene leírnod, és nem tudnád őket egy listában kezelni. Ebben a fejezetben a közös rész egy **ősosztályba** kerül, a különbség a **leszármazottakba**, és a program úgy kezeli őket együtt, hogy mégis mindegyik a maga módján viselkedik.

**Olvasnivaló a fejezethez** (csharptutorial.hu): [Öröklődés és polimorfizmus](https://csharptutorial.hu/docs/hellovilag-hellocsharp/5-osztalyok-objektumok/oroklodes-es-polimorfizmus/), [Metódusok és a polimorfizmus](https://csharptutorial.hu/docs/hellovilag-hellocsharp/5-osztalyok-objektumok/metodusok-es-a-polimorfizmus/), [Az object osztály három felüldefiniálható metódusa](https://csharptutorial.hu/docs/hellovilag-hellocsharp/5-osztalyok-objektumok/az-object-osztaly-harom-feluldefinialhato-metodusa/), [Futás idejű típus ellenőrzés](https://csharptutorial.hu/docs/hellovilag-hellocsharp/5-osztalyok-objektumok/futas-ideju-tipus-ellenorzes/).

<!-- revízió: készül -->
*A fejezet a revízió során készül el: az új feladatai és a zárása még hiányzik.*

---

## 21.1 Járműpark

**Cél:** egy cég járműveit tartja nyilván a program. A közös adatok (rendszám, márka, év) az ősosztályban vannak, a típusonként eltérő adat (ülések száma, teherbírás, hengerűrtartalom) a leszármazottakban.

**Adatfájl:** `vehicles.csv` (UTF-8, fejléccel, `,` elválasztóval). Oszlopok: `Tipus` (`személyautó`, `teherautó` vagy `motor`), `Rendszam`, `Marka`, `Evjarat`, `Adat`. Az `Adat` jelentése típusonként más: személyautónál az ülések száma, teherautónál a teherbírás kg-ban, motornál a hengerűrtartalom cm³-ben.

```text
Tipus,Rendszam,Marka,Evjarat,Adat
motor,AC BB-928,Honda,2022,125
személyautó,AV VF-556,Kia,2016,9
teherautó,AI WD-154,Iveco,2018,1500
…
```

**Minta kimenet:**

```text
1. feladat: 14 jármű
2. feladat:
  AC BB-928  Honda          2022  motor, 125 cm³
  AV VF-556  Kia            2016  személyautó, 9 ülés
  AI BS-594  Honda          2018  motor, 650 cm³
  AI WD-154  Iveco          2018  teherautó, 1500 kg teherbírás
  …
3. feladat: 7 személyautó, 4 teherautó, 3 motor
4. feladat: a legrégebbi (2015): AY VP-407
5. feladat: összesen 47 ülőhely
```

> **Új elem: öröklődés, `base(…)`**
>
> A leszármazott osztály (derived class) az ősosztály (base class) minden tagját megkapja, és újakat adhat hozzá. Jelölése: `class Car : Vehicle`. A leszármazott konstruktora a `base(…)` hívással adja át az ős konstruktorának a közös adatokat:
>
> ```csharp
> class Vehicle
> {
>     public string Plate { get; }
>     public string Brand { get; }
>     public int Year { get; }
>
>     public Vehicle(string plate, string brand, int year)
>     {
>         Plate = plate;
>         Brand = brand;
>         Year = year;
>     }
>
>     public override string ToString() => $"{Plate,-10} {Brand,-14} {Year}";
> }
>
> class Car : Vehicle
> {
>     public int Seats { get; }
>
>     public Car(string plate, string brand, int year, int seats) : base(plate, brand, year)
>     {
>         Seats = seats;
>     }
>
>     public override string ToString() => $"{base.ToString()}  személyautó, {Seats} ülés";
> }
> ```
>
> - A `Car` **egyben `Vehicle` is**, ezért betehető egy `List<Vehicle>`-be.
> - A `base.ToString()` az ős változatát hívja: a közös részt nem írod le újra.
> - Egy listából az egyik típust az `OfType<Car>()` válogatja ki, és az eredmény már `Car`-okból áll, tehát a `Seats` is elérhető.
>
> Bővebben: [öröklődés](https://learn.microsoft.com/dotnet/csharp/fundamentals/object-oriented/inheritance), [`base`](https://learn.microsoft.com/dotnet/csharp/language-reference/keywords/base), [Öröklődés és polimorfizmus](https://csharptutorial.hu/docs/hellovilag-hellocsharp/5-osztalyok-objektumok/oroklodes-es-polimorfizmus/)

**Működés:**

1. Készítsd el a `Vehicle` ősosztályt és a `Car`, `Truck`, `Motorcycle` leszármazottat. Mindegyik felülírja a `ToString`-et, és felhasználja az ősét.
2. Olvasd be a fájlt egy `List<Vehicle>`-be. A sor első mezője alapján egy `switch` kifejezés döntse el, melyik osztályból készül az objektum. Ismeretlen típusnál dobjon hibát: `_ => throw new FormatException($"Ismeretlen járműtípus: {p[0]}")`.
3. Írd ki a járművek számát, majd az összes járművet a fájl sorrendjében.
4. Típusonként hány jármű van?
5. Melyik a legrégebbi jármű (vagy járművek)?
6. Hány ülőhely van összesen a személyautókban?

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Beolvasás, darabszám | `14 jármű`; `7 személyautó, 4 teherautó, 3 motor` |
| Legrégebbi | `2015: AY VP-407` |
| Ülőhelyek | `47` |
| A fájlba beírsz egy `kerékpár,…` sort | a program `Ismeretlen járműtípus: kerékpár` üzenettel áll le (10. fejezet: így a hiba oka is látszik) |
| A `Vehicle` `ToString`-jében a márka oszlopát szélesebbre állítod | mindhárom típus kiírása változik, a leszármazottakhoz nem nyúltál |

**Továbbfejlesztési lehetőségek:**

- A `Truck` osztályba: `bool CanCarry(int kg)`. Kérj be egy tömeget, és írd ki, melyik teherautók bírják el.
- Írd ki márkánként a járművek számát, csökkenő sorrendben.

---

## 21.2 Mit lát a leszármazott?

<!-- revízió: készül -->
*Új feladat, a revízió során készül el.*

---

## 21.3 Több szint, közös ős

<!-- revízió: készül -->
*Új feladat, a revízió során készül el.*

---

## 21.4 Milyen típusú valójában?

<!-- revízió: készül -->
*Új feladat, a revízió során készül el.*

---

## 21.5 Záró feladat

<!-- revízió: készül -->
*Új feladat, a revízió során készül el.*

---

## Összefoglalás

<!-- revízió: készül -->
*A fejezet zárása (összefoglalás, „Mit ír ki?”, kapott program, gyakorló feladatok) a revízió során készül el.*

<!-- pdf-page-break -->

# 22 – Öröklődés: felülírás, az ős metódusának kiegészítése

| | |
|---|---|
| **Témakör** | felülírható metódus (`virtual`) és felülírása (`override`); az ős metódusának kiegészítése (`base.Metódus()`); kiírás és egyenlőség a leszármazottakban; öröklés vagy tartalmazás; lezárt osztály (`sealed`) |
| **Előfeltétel** | 21. fejezet: ősosztály, leszármazott, `base(…)`; 11. fejezet: egyenlőség |

A 21. fejezetben a leszármazott új adatokat és új metódusokat adott az őshöz. Itt azt is megteheti, hogy az őstől örökölt metódust **a maga módján** valósítja meg.

<!-- revízió: készül -->
*A fejezet a revízió során készül el: az új feladatai és a zárása még hiányzik.*

---

## 22.1 Flottadíj

**Cél:** a cég minden járműre éves flottadíjat fizet (a díjszabás a feladat kedvéért kitalált). A díjat minden járműtípus másképp számolja, a program mégis egyetlen ciklussal, típustól függetlenül írja ki.

**A díjszabás:**

- Alapdíj: 60 000 Ft.
- Személyautó: az alapdíj, plusz az 5 fölötti ülésenként 5 000 Ft.
- Teherautó: legfeljebb 3500 kg teherbírásig 120 000 Ft, fölötte 250 000 Ft.
- Motor: legfeljebb 125 cm³-ig 25 000 Ft, fölötte 45 000 Ft.
- A **8 évnél idősebb** járműveknél a díj 10%-kal kevesebb (bármelyik típus).

**Adatfájl:** ugyanaz a `vehicles.csv`, mint a 21.1-ben.

**Minta kimenet:**

```text
Éves flottadíjak 2026-ban:
  AC BB-928  motor        2022   25 000 Ft  ->  25 000 Ft
  AV VF-556  személyautó  2016   80 000 Ft  ->  72 000 Ft
  AI BS-594  motor        2018   45 000 Ft  ->  45 000 Ft
  AI WD-154  teherautó    2018  120 000 Ft  -> 120 000 Ft
  …
Összesen: 1 268 000 Ft
  motor: átlag 31 667 Ft
  személyautó: átlag 65 429 Ft
  teherautó: átlag 178 750 Ft
Legdrágább: AK LE-746 (250 000 Ft)
Nehéz teherautó: 2 db
```

> **Új elem: `virtual` és `override`, polimorfizmus**
>
> Az ősosztály `virtual` kulcsszóval jelzi, hogy egy metódust a leszármazott **felülírhat**. A leszármazott `override`-dal adja meg a saját változatát. Futáskor mindig a **tényleges** objektum változata fut, akkor is, ha a változó típusa `Vehicle`. Ez a **polimorfizmus** (polymorphism, többalakúság).
>
> ```csharp
> // Vehicle
> public virtual int BaseFee() => 60_000;
> public int FinalFee(int currentYear) => currentYear - Year > 8 ? BaseFee() * 9 / 10 : BaseFee();
>
> // Car
> public override int BaseFee() => base.BaseFee() + Math.Max(0, Seats - 5) * 5_000;
>
> // Truck
> public override int BaseFee() => PayloadKg <= LightLimitKg ? 120_000 : 250_000;
> ```
>
> - A `FinalFee` **csak az ősben** van megírva, és a `BaseFee`-t hívja. Hogy melyik `BaseFee` fut, az az objektumtól függ. A kedvezmény szabálya így egy helyen van, a díjak típusonként.
> - Egy tulajdonság is lehet `virtual`: `public virtual string TypeName => "jármű";`, a `Car`-ban `public override string TypeName => "személyautó";`.
> - Az `is` megvizsgálja a típust, és egyben át is alakít: `v is Truck t && t.PayloadKg > 3500`.
> - A 20.1 `ToString`-je azért volt `override`, mert minden osztály ősosztálya az `object`, és abban a `ToString` `virtual`.
>
> Bővebben: [polimorfizmus](https://learn.microsoft.com/dotnet/csharp/fundamentals/object-oriented/polymorphism), [`virtual`](https://learn.microsoft.com/dotnet/csharp/language-reference/keywords/virtual), [típusminták (`is`)](https://learn.microsoft.com/dotnet/csharp/language-reference/operators/patterns), [Metódusok és a polimorfizmus](https://csharptutorial.hu/docs/hellovilag-hellocsharp/5-osztalyok-objektumok/metodusok-es-a-polimorfizmus/)

**Működés:**

1. Folytasd a 21.1 osztályait. A `Vehicle` kapjon `virtual` `TypeName` tulajdonságot és `virtual` `BaseFee()` metódust; a leszármazottak írják felül őket.
2. A `FinalFee(int currentYear)` csak a `Vehicle`-ben legyen, és alkalmazza a kedvezményt.
3. A 3500 kg-os határ a `Truck` osztály nyilvános konstansa legyen (`LightLimitKg`), mert a főprogram is használja.
4. Írd ki minden járműre a típust, az alapdíjat és a fizetendő díjat. A ciklusban **ne** legyen `if` vagy `switch` a típusra!
5. Írd ki az összes díjat, a típusonkénti átlagot és a legdrágább járművet.
6. Hány nehéz (3500 kg fölötti teherbírású) teherautó van?

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Összesítés | `1 268 000 Ft`; legdrágább `AK LE-746` |
| Egy 9 üléses, 2020-as autó (`AK CE-768`) | `80 000 Ft`, nincs kedvezmény |
| Egy 9 üléses, 2016-os autó (10 éves) | `80 000` → `72 000 Ft` |
| Egy 2018-as jármű (pontosan 8 éves) | nincs kedvezmény |
| A 3500 kg-os és a 3501 kg-os teherautó | `120 000`, illetve `250 000` alapdíj |
| A 125 cm³-es motor | `25 000 Ft` |
| Nehéz teherautók | `2 db` |

**Továbbfejlesztési lehetőségek:**

- Új típus: `Bus` (`busz`, az `Adat` a férőhelyek száma; díj: 150 000 Ft + férőhelyenként 1 000 Ft). Mit kellett ehhez a főprogramban átírni? (Jó esetben csak a beolvasást.)
- Vedd ki a `virtual` szót a `BaseFee` elől, és az `override`-okat cseréld `new`-ra. Mi változik a díjakban, és miért?

---

## 22.2 Az ős metódusának kiegészítése

<!-- revízió: készül -->
*Új feladat, a revízió során készül el.*

---

## 22.3 Kiírás és egyenlőség a leszármazottakban

<!-- revízió: készül -->
*Új feladat, a revízió során készül el.*

---

## 22.4 Öröklés vagy tartalmazás?

<!-- revízió: készül -->
*Új feladat, a revízió során készül el.*

---

## 22.5 Záró feladat

<!-- revízió: készül -->
*Új feladat, a revízió során készül el.*

---

## Összefoglalás

<!-- revízió: készül -->
*A fejezet zárása (összefoglalás, „Mit ír ki?”, kapott program, gyakorló feladatok) a revízió során készül el.*

<!-- pdf-page-break -->

# 23 – Polimorfizmus: egy lista, sokféle objektum

| | |
|---|---|
| **Témakör** | több osztály közös kezelése (polimorfizmus): a hívás a tényleges típus szerint dől el; absztrakt osztály és metódus; típuskód (`enum` és `switch`) vagy felülírás; `protected` konstruktor |
| **Előfeltétel** | 21–22. fejezet: öröklődés, `virtual`, `override`; 11. fejezet: felsorolás; 02. fejezet: `switch` kifejezés; 09. fejezet: beolvasás fájlból; 12–16. fejezet: LINQ |

Ha a személyautó, a teherautó és a motor közös őstől származik, egy listában is elférnek. Ebben a fejezetben a program úgy kezeli őket együtt, hogy mégis mindegyik a maga módján viselkedik: ez a **polimorfizmus** (többalakúság).

<!-- revízió: készül -->
*A fejezet a revízió során készül el: az új feladatai még hiányoznak, a zárása pedig egyelőre a 21–23. fejezet közös zárása (a régi helyéről került ide), később válik szét.*

---

## 23.1 Egy lista, sokféle objektum

<!-- revízió: készül -->
*Új feladat, a revízió során készül el.*

---

## 23.2 Alakzatok

**Cél:** síkidomok területét és kerületét számolja a program. „Alakzat” önmagában nem létezik, csak kör, téglalap vagy négyzet; az ősosztály csak azt írja elő, mit kell tudnia minden alakzatnak.

**Adatfájl:** `shapes.txt` (UTF-8, fejléc nélkül, szóközzel elválasztva). Soronként az alakzat neve és a méretei: `kör` sugár, `téglalap` két oldal, `négyzet` oldal. A tizedesjel **pont**.

```text
kör 2.5
téglalap 3 4
négyzet 2
…
```

**Minta kimenet:**

```text
kör       T =   19,63  K =  15,71
téglalap  T =   12,00  K =  14,00
négyzet   T =    4,00  K =   8,00
…
Összes terület: 121,30
Legnagyobb: téglalap  T =   36,00  K =  24,00
Téglalap (a négyzeteket is beleértve): 6, ebből csak téglalap: 3
Kerület > 10: 6
```

> **Új elem: absztrakt osztály és metódus**
>
> Az `abstract` osztályból nem lehet példányt létrehozni (`new Shape()` fordítási hiba), csak leszármazottat írni. Az `abstract` metódusnak nincs törzse: azt írja elő, hogy **minden** (nem absztrakt) leszármazottnak meg kell írnia.
>
> ```csharp
> abstract class Shape
> {
>     public abstract string Name { get; }
>     public abstract double Area();
>     public abstract double Perimeter();
>     public override string ToString() => $"{Name,-9} T = {Area(),7:F2}  K = {Perimeter(),6:F2}";
> }
>
> class Square : Rectangle
> {
>     public Square(double side) : base(side, side) { }
>     public override string Name => "négyzet";
> }
> ```
>
> - A `ToString` az ősben van, mégis a leszármazott `Area()`-ját hívja: ez is polimorfizmus.
> - A `Square` a `Rectangle` leszármazottja: a területet és a kerületet örökli, csak a nevet írja felül.
> - **A négyzet is téglalap:** `s is Rectangle` négyzetre is igaz. Ha **pontosan** a típust kérdezed: `s.GetType() == typeof(Rectangle)`.
> - **Tizedespont a fájlban (ismétlés, 9.2 feladat):** magyar gépen a `double.Parse("2.5")` hibát dob. A fájlok tizedespontját a `double.Parse(s, CultureInfo.InvariantCulture)` olvassa be helyesen (`using System.Globalization;`).
>
> Bővebben: [`abstract`](https://learn.microsoft.com/dotnet/csharp/language-reference/keywords/abstract), [`CultureInfo.InvariantCulture`](https://learn.microsoft.com/dotnet/api/system.globalization.cultureinfo.invariantculture)

**Működés:**

1. `Shape` absztrakt osztály: `Name`, `Area()`, `Perimeter()` absztrakt tagok, és a fenti `ToString`.
2. `Circle` (sugár), `Rectangle` (két oldal), `Square : Rectangle` (egy oldal).
3. Olvasd be a fájlt egy `List<Shape>`-be: a sor első szava alapján `switch` kifejezés hozza létre az objektumot.
4. Írd ki az alakzatokat (2 tizedesjeggyel), az összes területet és a legnagyobb területűt.
5. Hány téglalap van, ha a négyzeteket is beleszámolod, és hány, ha nem?
6. Hány alakzat kerülete nagyobb 10-nél?

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| `kör 2.5` | `T = 19,63  K = 15,71` |
| `téglalap 10 0.5` | `T = 5,00  K = 21,00` |
| `négyzet 3.5` | `T = 12,25  K = 14,00` |
| Összes terület | `121,30` |
| Téglalapok | `6`, illetve `3` |
| `InvariantCulture` nélkül olvasod be | `FormatException` a `kör 2.5` sornál |
| `new Shape()` a főprogramban | fordítási hiba |

**Továbbfejlesztési lehetőségek:**

- Új alakzat: `Triangle` (három oldal; terület a Hérón-képlettel). Ellenőrizd a konstruktorban, hogy a háromszög létezik-e.
- Rendezd az alakzatokat terület szerint csökkenő sorrendbe, és írd ki a sorrendet a `sorted-shapes.txt` fájlba.

---

## 23.3 Melyik fut le?

<!-- revízió: készül -->
*Új feladat, a revízió során készül el.*

---

## 23.4 Típuskód vagy felülírás?

<!-- revízió: készül -->
*Új feladat, a revízió során készül el.*

---

## 23.5 Állatmenhely

**Cél:** záró feladat. Egy állatmenhely kutyákat, macskákat és nyulakat gondoz. A program beolvassa az állatok adatait, kiszámolja a napi tápigényt, és válaszol a gondozók kérdéseire. **Az osztályokat te tervezed meg** a leírás alapján: mi kerül az ősbe, mi a leszármazottakba, mi legyen absztrakt.

**Adatfájl:** `animals.csv` (UTF-8, fejléccel, `,` elválasztóval, a tizedesjel pont). Oszlopok: `Faj` (`kutya`, `macska`, `nyúl`), `Nev`, `SzuletesiEv`, `Tomeg_kg`, `Erkezes` (a menhelyre érkezés napja, `éééé-hh-nn`), `Adat`. Az `Adat` kutyánál a mozgásigény (`kicsi`, `közepes`, `nagy`), macskánál az, hogy lakásban tartható-e (`igen`/`nem`), nyúlnál `-`.

```text
Faj,Nev,SzuletesiEv,Tomeg_kg,Erkezes,Adat
macska,Zokni,2013,3.5,2026-10-10,nem
nyúl,Hópihe,2022,2.6,2026-11-14,-
kutya,Tappancs,2013,10.8,2026-03-26,nagy
…
```

**A napi táp (gramm):**

- kutya: tömeg × 15, 20 vagy 25 (kicsi, közepes, illetve nagy mozgásigény);
- macska: tömeg × 15;
- nyúl: 100 + tömeg × 20.

**A mai nap** a feladatban mindig 2026. december 1. Legyen konstans a programban.

**Minta kimenet:**

```text
1. feladat: 17 állat
  macska: 6
  nyúl: 3
  kutya: 8
2. feladat:
  Bajusz    macska  2015    5,9 kg    88 g/nap  kijárós
  Bodri     kutya   2012   26,4 kg   660 g/nap  mozgásigény: nagy
  …
  Gombóc    nyúl    2023    2,1 kg   142 g/nap
  …
3. feladat: napi táp összesen 5,12 kg
4. feladat: a legidősebb(ek): Bodri (kutya), Mirr (macska)
5. feladat: legalább egy éve a menhelyen:
  Füles (550 nap)
  Vakarcs (525 nap)
  Rex (384 nap)
  Répa (366 nap)
  Csoki (365 nap)
6. feladat: ma érkezett: Pamacs
7. feladat: lakásba is: Cirmi, Szotyi, Pamacs, Mirr
8. feladat: nagy mozgásigényű kutyák: Tappancs, Vakarcs, Bodri
```

> **Új elem: `protected` konstruktor, napok száma két dátum között**
>
> Ez a feladat a fejezet összefoglalása: két apróság kivételével minden eszközt ismersz hozzá. Néhány tipp a tervezéshez:
>
> - Ami minden állatnak van (név, születési év, tömeg, érkezés), az az ősbe kerül. Ami fajonként más (mozgásigény, lakásban tartható-e, a táp képlete), az a leszármazottakba.
> - „Állat” önmagában nem kerül a menhelyre: az ős lehet `abstract`, a táp képlete is.
> - Új: az ős konstruktora lehet `protected`. A `protected` tagot csak maga az osztály és a leszármazottai érik el, kívülről nem látszik.
> - Új: az érkezés napja `DateOnly` (a `TimeOnly` párja: csak dátum, időpont nélkül). Két nap között eltelt napok: `today.DayNumber - Arrived.DayNumber`. A fájlbeli dátumot és tömeget az `InvariantCulture` olvassa be helyesen (9.2 feladat).
>
> Bővebben: [`DateOnly`](https://learn.microsoft.com/dotnet/api/system.dateonly), [`protected`](https://learn.microsoft.com/dotnet/csharp/language-reference/keywords/protected)

**Működés:**

1. Olvasd be az állatokat egy listába. Írd ki, hány állat van, és fajonként hány.
2. Írd ki az összes állatot név szerint ABC-rendben: név, faj, születési év, tömeg, napi táp, és a fajra jellemző adat. A kiírás a `ToString` dolga legyen: a közös rész az ősben, a faj saját adata a leszármazottban.
3. Mennyi tápra van szükség naponta összesen, kg-ban?
4. Melyik a legidősebb állat? Holtverseny esetén mindegyiket írd ki, a fajjal együtt.
5. Melyik állatok vannak legalább egy éve (365 napja) a menhelyen? A legrégebben ott lévővel kezdd.
6. Ki érkezett ma?
7. Mely macskák tarthatók lakásban?
8. Mely kutyák mozgásigénye nagy?

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| 1. feladat | 17 állat: 8 kutya, 6 macska, 3 nyúl |
| `Csoki`, 33,0 kg, közepes mozgásigény | 660 g/nap |
| `Gombóc`, 2,1 kg nyúl | 142 g/nap |
| 3. feladat | `5,12 kg` |
| 4. feladat | két állat: `Bodri (kutya), Mirr (macska)` |
| 5. feladat | `Csoki` pontosan 365 napja van ott: benne van; `Bodri` (363 nap) nincs |
| 6. feladat | `Pamacs` (0 nap) |
| Új sor a fájlban: `hörcsög,…` | a program érthető üzenettel áll le |

**Továbbfejlesztési lehetőségek:**

- Új faj: `tengerimalac` (napi táp: 80 + tömeg × 30 g). Hány helyen kellett a meglévő kódot módosítani?
- Írd ki fajonként az átlagos menhelyen töltött napok számát.
- Az örökbefogadott állatok kerüljenek ki a listából, és a megmaradtak a `shelter-2026-12-01.csv` fájlba, ugyanabban a formában, mint a bemenet.

---

## Összefoglalás

- **Ősosztály** a közös adatoknak és viselkedésnek, **leszármazott** (`class Car : Vehicle`) a különbségnek. A konstruktor a `base(…)` hívással adja át az ősnek, ami az övé.
- A leszármazott egyben az ős típusa is, ezért egy listába kerülhetnek: `List<Vehicle>`.
- `virtual`: a leszármazott felülírhatja. `override`: felülírja. Futáskor mindig a tényleges objektum változata fut (**polimorfizmus**).
- `abstract` osztályból nem készül objektum; `abstract` metódust minden leszármazottnak meg kell írnia.
- `protected`: csak az osztály és a leszármazottai látják.
- Típus szerinti válogatás: `OfType<Car>()`, `v is Truck t && t.PayloadKg > 3500`.
- Ha minden metódusban ugyanaz a típus szerinti `if` vagy `switch` áll, öröklődés való oda. Ha csak egy helyen, akkor nem biztos.

<!-- revízió: készül -->
*A fejezet mintaprogramja a revízió során készül el.*

## Mit ír ki?

Először gondold végig, csak utána futtasd!

**1.**

```csharp
Vehicle v = new Car("AA BB-123", "Kia", 2016, 9);
Console.WriteLine(v.TypeName);
Console.WriteLine(v.BaseFee());
Console.WriteLine(v is Car);
Console.WriteLine(v is Truck);
```

(A 22.1 osztályaival.)

**2.**

```csharp
List<Shape> shapes = [new Square(2), new Rectangle(2, 3), new Circle(1)];
Console.WriteLine(shapes.Count(s => s is Rectangle));
Console.WriteLine(shapes.OfType<Square>().Count());
Console.WriteLine(shapes[0].Name);
```

(A 23.2 osztályaival.)

**3.**

```csharp
A x = new B();
x.Hello();
x.Bye();

class A
{
    public virtual void Hello() => Console.WriteLine("A: helló");
    public void Bye() => Console.WriteLine("A: szia");
}
class B : A
{
    public override void Hello() => Console.WriteLine("B: helló");
    public new void Bye() => Console.WriteLine("B: szia");
}
```

## Kapott program: jegypénztár

A `ch23-ticket-office.cs` fájl a jegyzet `given-programs` mappájában van. A program jól működik. A baj akkor kezdődik, amikor új jegyfajta kell: a `Ticket` osztály minden metódusában ugyanaz az `if`-sor áll.

```csharp
#nullable disable
List<Ticket> tickets =
[
    new("felnőtt", 1),
    new("diák", 1),
    new("csoportos", 12),
    new("diák", 2),
    new("csoportos", 25),
];

foreach (Ticket ticket in tickets)
{
    Console.WriteLine($"{ticket.Description()}: {ticket.Price()} Ft");
}
Console.WriteLine($"Összesen: {tickets.Sum(t => t.Price())} Ft, {tickets.Sum(t => t.Count)} fő");

class Ticket
{
    private const int FullPrice = 3200;

    public string Kind { get; }
    public int Count { get; }

    public Ticket(string kind, int count)
    {
        Kind = kind;
        Count = count;
    }

    public int Price()
    {
        if (Kind == "felnőtt")
        {
            return Count * FullPrice;
        }
        if (Kind == "diák")
        {
            return Count * FullPrice / 2;
        }
        if (Kind == "csoportos")
        {
            int free = Count / 10;
            return (Count - free) * FullPrice * 8 / 10;
        }
        return 0;
    }

    public string Description()
    {
        if (Kind == "felnőtt")
        {
            return $"{Count} teljes árú jegy";
        }
        if (Kind == "diák")
        {
            return $"{Count} diákjegy";
        }
        if (Kind == "csoportos")
        {
            return $"csoport, {Count} fő";
        }
        return "ismeretlen jegy";
    }
}
```

**Előbb értsd meg:**

1. Hány helyen kellene módosítani az osztályt egy új jegyfajta miatt? Mi történik, ha az egyik helyet kifelejted?
2. Hogyan számolja a csoportos jegy árát? Hány ember jut be ingyen egy 25 fős csoportban?
3. Mit ír ki a program, ha valaki elgépeli a fajtát (`new("diak", 1)`)? Mikor derül ki a hiba?

**Módosítsd:**

1. Legyen a `Ticket` absztrakt ősosztály `Count` tulajdonsággal, `abstract` `Price()` és `Description()` metódussal, és készíts három leszármazottat: `FullTicket`, `StudentTicket`, `GroupTicket`. A `Kind` és az összes `if` tűnjön el. A kimenet betűre maradjon ugyanaz.
2. Írd felül a `ToString` metódust az ősben, és a ciklus helyett ezzel írd ki a jegyeket.
3. Vegyél fel új jegyfajtát: `FamilyTicket`, 4 főig 9000 Ft, minden további fő 1500 Ft. Hány meglévő osztályhoz kellett hozzányúlnod?

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Az eredeti és az átírt program | mindkettő: `Összesen: 95040 Ft, 41 fő` |
| Csoport, 12, illetve 25 fő | 28160 Ft, illetve 58880 Ft |
| Egy 4 és egy 5 fős családi jeggyel kiegészítve | 9000 Ft és 10500 Ft; `Összesen: 114540 Ft, 50 fő` |
| A `FamilyTicket` osztályból kihagyod a `Price()` metódust | fordítási hiba (CS0534): a hiba már futtatás előtt kiderül |

## Gyakorló feladatok

1. **Hangszerek.** `Instrument` ősosztály névvel és árral; `StringInstrument` a húrok számával, `WindInstrument` az anyagával. Mindegyik írja felül a `ToString`-et úgy, hogy az ősét is felhasználja.
2. **Bérszámfejtés.** Absztrakt `Employee`, `MonthlyPay()` metódussal; `SalariedEmployee` (havi fix bér) és `HourlyEmployee` (óradíj × óra, 168 óra fölött másfélszeres díjjal). Mennyi az összes havi bér?
3. **Könyvtár.** A könyv 30, a film 7, a folyóirat 14 napra kölcsönözhető. Az ős számolja ki a lejáratot a leszármazott napjaiból. Egy dátum alapján melyik kölcsönzés járt már le?
4. **Kvízkérdések.** Absztrakt `Question` a kérdés szövegével és egy `bool IsCorrect(string answer)` metódussal; feleletválasztós, igaz–hamis és számot váró leszármazottal (ez utóbbi megengedett eltéréssel).
5. **Sakkbábuk.** Absztrakt `Piece` oszloppal és sorral, `bool CanMove(int column, int row)` metódussal; bástya, futó, király. Üres táblán számolunk.
6. **Visszafelé.** Keress egy korábbi programodat, amelyben egy szöveg vagy szám dönti el egy `switch`-ben, mi történjen. Megéri osztályokra bontani? Írd le két mondatban, miért igen vagy miért nem.

> **Vizsgaszemmel.** Az öröklődés a konzolos feladatban ritkábban kerül elő, mint a beolvasás és a lekérdezések, de az eszközeit máshol is használod.
>
> - **Csak akkor írj ősosztályt, ha a feladat kéri.** Egy osztály és egy lista jellemzően elég; a fölösleges leszármazottak csak az idődet viszik.
> - **Ha a feladat osztálydiagramot ad,** a nyíl a leszármazottól az ős felé mutat. Előbb az őst írd meg, utána egyetlen leszármazottat, fordíts, és csak ezután jöjjön a többi.
> - **Leggyakoribb hiba:** kimarad a `base(…)` hívás, vagy az `override` szó. Az elsőnél fordítási hibát kapsz, a másodiknál csak figyelmeztetést, és az ős változata fut.
> - **`ToString` felülírása** szinte bármilyen feladatban hasznos: egy helyen adod meg, hogyan jelenjen meg az objektum.
> - **A grafikus felületnél** ugyanezzel találkozol: az ablakod osztálya a `Form` leszármazottja.

<!-- pdf-page-break -->

# 24 – Interfész: polimorfizmus közös ős nélkül

| | |
|---|---|
| **Témakör** | beépített interfész (`IComparable<T>`); saját interfész; ősosztály vagy interfész; cserélhető rész a programban |
| **Előfeltétel** | 21–23. fejezet: ősosztály, `override`, polimorfizmus; 18. fejezet: egységbe zárás; 12–16. fejezet: LINQ |
| **Törzsfeladatok** | 24.1, 24.2, 24.3 |
| **Becsült idő** | kb. 8 tanóra |

Az ősosztály azt mondja meg, **mi** valami: a teherautó jármű. Az **interfész** azt, hogy **mit tud**: rendezhető, szállítható, szüneteltethető. Ebben a fejezetben egymáshoz nem tartozó osztályok kapnak közös képességet, és a program e képesség alapján kezeli őket együtt.

**Olvasnivaló a fejezethez** (csharptutorial.hu): [Interfészek](https://csharptutorial.hu/docs/hellovilag-hellocsharp/5-osztalyok-objektumok/interfeszek/).

---

## 24.1 Rendezhető termékek

**Cél:** a termékeket a `List` saját `Sort()` metódusa rendezze, ár szerint, azonos árnál név szerint. Ehhez a terméknek „tudnia kell”, hogyan hasonlít össze magát egy másikkal.

**Minta kimenet:**

```text
kifli       79 Ft
tej        399 Ft
alma       420 Ft
kenyér     890 Ft
sajt       890 Ft
vaj        899 Ft
```

> **Új elem: beépített interfész, `IComparable<T>`**
>
> Az **interfész** (interface) egy szerződés: felsorolja, milyen tagokat kell egy osztálynak megvalósítania, de nem írja meg őket. Ha egy osztály megvalósítja (`class Product : IComparable<Product>`), akkor minden olyan kód tud vele dolgozni, amely ezt a szerződést várja.
>
> A `List<T>.Sort()` az `IComparable<T>` szerződést várja: egyetlen metódust, a `CompareTo`-t. Ez negatív számot ad, ha az objektum a másik **elé** kerül, pozitívat, ha **mögé**, és 0-t, ha egyformák.
>
> ```csharp
> class Product : IComparable<Product>
> {
>     public int CompareTo(Product other)
>     {
>         if (other is null)
>         {
>             return 1;
>         }
>         int byPrice = UnitPrice.CompareTo(other.UnitPrice);
>         return byPrice != 0 ? byPrice : string.Compare(Name, other.Name, StringComparison.CurrentCulture);
>     }
> }
> ```
>
> A `string.Compare` a magyar ábécé szerint hasonlít (a `kenyér` a `sajt` előtt van).
>
> A fájl elején itt is `#nullable disable` áll (9.1 feladat). Nélküle a fordító figyelmeztet, és `Product? other` alakot vár: a kérdőjel azt jelzi, hogy a paraméter `null` is lehet.
>
> Bővebben: [`IComparable<T>`](https://learn.microsoft.com/dotnet/api/system.icomparable-1), [interfészek](https://learn.microsoft.com/dotnet/csharp/fundamentals/types/interfaces)

**Működés:**

1. `Product` osztály: `Name`, `UnitPrice` (`int`), konstruktor, `ToString`.
2. Valósítsd meg az `IComparable<Product>` interfészt a fenti szabály szerint.
3. Hozd létre a listát: kenyér 890, tej 399, alma 420, vaj 899, kifli 79, sajt 890. Rendezd a `Sort()`-tal, és írd ki.
4. Rendezd újra, most név szerint csökkenően, egy lambdával: `products.Sort((a, b) => b.Name.CompareTo(a.Name));`. Ekkor erre az egy rendezésre a lambda dönt a sorrendről, nem a `CompareTo`.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| `Sort()` | a minta sorrendje; a 890 Ft-os kenyér a sajt előtt |
| Név szerint csökkenően | `vaj, tej, sajt, kifli, kenyér, alma` |
| `new Product("x", 100).CompareTo(new Product("y", 100))` | negatív szám |
| Kitörlöd a `: IComparable<Product>` részt, és meghívod a `Sort()`-ot | a fordítás sikerül, de futáskor `InvalidOperationException` |

**Továbbfejlesztési lehetőségek:**

- A 23.2 alakzatai is legyenek rendezhetők terület szerint (`IComparable<Shape>` az absztrakt ősben).
- Mi a különbség a `products.Sort()` és a `products.OrderBy(p => p.UnitPrice)` között? (Melyik módosítja a listát?)

---

## 24.2 Szállítási módok

**Cél:** egy webáruház háromféle szállítást kínál. Mindegyik másképp számol, és más a súlyhatára. A program bekéri a csomag tömegét, felsorolja, mely szállítási módok jöhetnek szóba és mennyibe kerülnek, majd megmondja a legolcsóbbat. (Az árak kitaláltak.)

**A szállítási módok:**

| Név | Legfeljebb | Ár |
|---|---|---|
| futár | 30 kg | 2490 Ft + minden megkezdett kg után 150 Ft |
| posta | 20 kg | 2 kg-ig 1890 Ft, 10 kg-ig 2690 Ft, fölötte 3490 Ft |
| csomagautomata | 10 kg | 1290 Ft |

**Minta kimenet:**

```text
A csomag tömege (kg, üres sor: kilépés): «10,5»
  futár           4 140 Ft
  posta           3 490 Ft
  Legolcsóbb: posta
A csomag tömege (kg, üres sor: kilépés): «31»
Ilyen nehéz csomagot egyik szolgáltató sem visz.
A csomag tömege (kg, üres sor: kilépés): «»
```

> **Új elem: saját interfész**
>
> Az interfészt te is megírhatod. Ha a három szállítási módnak nincs közös adata, csak közös **képessége**, akkor ősosztály helyett interfész kell. Az interfész nevét `I`-vel kezdjük.
>
> ```csharp
> interface IShippingMethod
> {
>     string Name { get; }
>     bool CanShip(double weightKg);
>     int Price(double weightKg);
> }
>
> class ParcelLocker : IShippingMethod
> {
>     public string Name => "csomagautomata";
>     public bool CanShip(double weightKg) => weightKg <= 10;
>     public int Price(double weightKg) => 1290;
> }
> ```
>
> A lista típusa lehet maga az interfész: `List<IShippingMethod> methods = [new Courier(), new PostOffice(), new ParcelLocker()];`. A főprogram nem tudja (és nem is kell tudnia), melyik osztály van a lista egyes helyein.
>
> **Ősosztály vagy interfész?** Ősosztály, ha a leszármazottak egy fajtából valók és közös adatuk van („a személyautó **egy** jármű”). Interfész, ha csak ugyanazt **tudják** („ez is tud szállítani”). Egy osztálynak csak egy őse lehet, de több interfészt is megvalósíthat.
>
> Bővebben: [interfészek](https://learn.microsoft.com/dotnet/csharp/fundamentals/types/interfaces), [Interfészek](https://csharptutorial.hu/docs/hellovilag-hellocsharp/5-osztalyok-objektumok/interfeszek/)

**Működés:**

1. Írd meg az `IShippingMethod` interfészt és a három osztályt (`Courier`, `PostOffice`, `ParcelLocker`).
2. A főprogram ismétlődően bekéri a tömeget; üres sorra kilép, nem pozitív számra vagy szövegre figyelmeztet, és újra kérdez.
3. Írd ki azokat a szállítási módokat, amelyek elviszik a csomagot, az árukkal együtt.
4. Írd ki a legolcsóbbat (`MinBy`). Ha egyik sem viszi el, ezt írd ki.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| `0,5` kg | futár 2 640, posta 1 890, automata 1 290; legolcsóbb: csomagautomata |
| `2` kg | posta 1 890 (még az első sáv) |
| `10` kg | automata még viszi, posta 2 690, futár 3 990 |
| `10,5` kg | automata már nem; legolcsóbb: posta (3 490) |
| `20,5` kg | csak futár: 5 640 Ft |
| `30` kg, illetve `31` kg | futár 6 990 Ft, illetve `Ilyen nehéz csomagot egyik szolgáltató sem visz.` |
| `abc`, illetve `-1` | `Pozitív számot adj meg!` |

**Továbbfejlesztési lehetőségek:**

- Új szállítási mód: személyes átvétel (0 Ft, bármekkora tömegre). Mit kellett ehhez a főprogramban átírni?
- Az interfész kapjon egy `int DeliveryDays { get; }` tulajdonságot is, és a program a legolcsóbb mellett a leggyorsabbat is írja ki.

---

## 24.3 Ősosztály vagy interfész?

<!-- revízió: készül -->
*Új feladat, a revízió során készül el.*

---

## 24.4 Cserélhető rész

<!-- revízió: készül -->
*Új feladat, a revízió során készül el.*

---

## 24.5 Záró feladat

<!-- revízió: készül -->
*Új feladat, a revízió során készül el.*

---

## Összefoglalás

- **Interfész:** szerződés arról, mit tud az osztály. Őse csak egy lehet egy osztálynak, interfésze több is.
- `IComparable<T>`: a `Sort()` ebből tudja a sorrendet.

A fejezet mintái egy programban:

```csharp
#nullable disable
List<Subscription> subscriptions =
[
    new Magazine("Kertbarát", 1_290),
    new GymPass("Lendület Terem", 14_900, true),
    new GymPass("Iramlat", 9_900, false),
];

foreach (Subscription subscription in subscriptions)
{
    Console.WriteLine(subscription);                         // mindegyik a saját YearlyFee-jével számol
}

subscriptions.Sort();                                        // az IComparable szerint: éves díj
Console.WriteLine($"Legolcsóbb: {subscriptions[0].Name}, legdrágább: {subscriptions[^1].Name}");
Console.WriteLine($"Összesen: {subscriptions.Sum(s => s.YearlyFee())} Ft");
Console.WriteLine($"Szaunával: {subscriptions.Count(s => s is GymPass g && g.HasSauna)} db");
foreach (IPausable pausable in subscriptions.OfType<IPausable>())
{
    Console.WriteLine(pausable.Pause(2));                    // csak az, amelyik „tudja”
}

interface IPausable                                          // képesség: szüneteltethető
{
    string Pause(int months);
}

abstract class Subscription : IComparable<Subscription>      // önmagában nem példányosítható
{
    public string Name { get; }
    public int MonthlyFee { get; }

    protected Subscription(string name, int monthlyFee)
    {
        Name = name;
        MonthlyFee = monthlyFee;
    }

    public abstract string Kind { get; }                     // a leszármazottnak kötelező
    public virtual int YearlyFee() => MonthlyFee * 12;       // a leszármazott felülírhatja
    public int CompareTo(Subscription other) => YearlyFee().CompareTo(other.YearlyFee());
    public override string ToString() => $"{Name} ({Kind}): {YearlyFee()} Ft/év";
}

class Magazine : Subscription
{
    public Magazine(string name, int monthlyFee) : base(name, monthlyFee)
    {
    }

    public override string Kind => "újság";
}

class GymPass : Subscription, IPausable
{
    public bool HasSauna { get; }

    public GymPass(string name, int monthlyFee, bool hasSauna) : base(name, monthlyFee)
    {
        HasSauna = hasSauna;
    }

    public override string Kind => "bérlet";
    public override int YearlyFee() => base.YearlyFee() - MonthlyFee;      // egy hónap ingyen
    public string Pause(int months) => $"{Name}: {months} hónapig szünetel.";
}
```

A kimenete:

```text
Kertbarát (újság): 15480 Ft/év
Lendület Terem (bérlet): 163900 Ft/év
Iramlat (bérlet): 108900 Ft/év
Legolcsóbb: Kertbarát, legdrágább: Lendület Terem
Összesen: 288280 Ft
Szaunával: 1 db
Iramlat: 2 hónapig szünetel.
Lendület Terem: 2 hónapig szünetel.
```

## Mit ír ki?

Először gondold végig, csak utána futtasd!

**1.**

```csharp
List<ISound> sounds = [new Dog(), new Alarm(), new Puppy()];
foreach (ISound sound in sounds)
{
    Console.WriteLine($"{sound.Sound()} {sound is Dog}");
}

interface ISound { string Sound(); }
class Dog : ISound { public virtual string Sound() => "vau"; }
class Puppy : Dog { public override string Sound() => $"kis {base.Sound()}"; }
class Alarm : ISound { public string Sound() => "ti-tá"; }
```

## Gyakorló feladatok

1. **Értesítések.** `INotifier` interfész egy `Send(string message)` metódussal; három megvalósítás: konzolra ír, fájlba ír, és egy olyan, amely csak megszámolja az üzeneteket. Mire jó a harmadik egy tesztben?
2. **Kedvezmények.** `IDiscount` interfész `int Apply(int price)` metódussal: százalékos, fix összegű (nem mehet 0 alá), és „nincs kedvezmény”. A főprogram írja ki, melyik adja a legkisebb árat egy adott termékre.
3. **Rendezhető túrák.** A `hikes.txt` (9. fejezet kapott programja) túrái legyenek rendezhetők táv szerint csökkenően, azonos távnál dátum szerint.
4. **Állatmenhely, másképp.** A 23.5 feladat állatai közül melyik osztály tudna még `IComparable` vagy saját interfész megvalósítója lenni? Tedd rendezhetővé őket a napi táp szerint.
5. **Jegypénztár, rendezve.** A 23. fejezet kapott programjának jegyei legyenek ár szerint rendezhetők a `Sort()` metódussal. Rendezés után az első `1 diákjegy`, az utolsó `csoport, 25 fő`.

<!-- pdf-page-break -->

# 25 – Tesztelhető kód, több projekt

| | |
|---|---|
| **Témakör** | a fájl formájának és az adatnak a szétválasztása (`Parse` metódus, külön értelmező osztály); számítás és kiírás külön; első egységtesztek (xUnit); közös osztálykönyvtár több projekthez |
| **Előfeltétel** | 10. fejezet: kivételkezelés; 18–20. fejezet: konstruktor, `private set`, statikus tag; 09. fejezet: fájlkezelés; 12–16. fejezet: LINQ |
| **Törzsfeladatok** | 25.2, 25.5 |
| **Becsült idő** | kb. 10 tanóra |
| **Forrás** | a 25.5 feladat Molnár Judit Zita gyűjtése alapján készült |

Honnan tudod, hogy a kódod **nem** hibás? Úgy, hogy olyan darabokra bontod, amelyeket egyenként, akár automatikusan is ki lehet próbálni.

**Olvasnivaló a fejezethez:** [Unit testing C# with xUnit](https://learn.microsoft.com/dotnet/core/testing/unit-testing-csharp-with-xunit) (Microsoft Learn).

---

## 25.1 Ki értelmezze a sort?

**Cél:** egy lemezgyűjtemény adatai két fájlban vannak, két különböző alakban. A program mindkettőt beolvassa ugyanabba a listába. Közben kiderül, miért jobb, ha az `Album` osztály **nem** tudja, hogyan néz ki a fájl. *(Gyorsabban haladóknak; a gondolat viszont mindenkinek hasznos.)*

**Adatfájlok** (UTF-8): az `albums.csv` fejléces, pontosvesszős; az `albums-old.txt` régi, kézzel írt lista, és az egyik sora hibás.

```text
Cim;Eloado;Ev;Perc
Hazafelé;Borostyán;2019;41
```

```text
Négy Évszak - Hóesés (2009), 47 perc
Zsebrádió - Két megálló (2012), 39 perc
```

**Minta kimenet:**

```text
albums-old.txt, 3. sor: nem „Előadó - Cím (év), hossz perc” alakú
8 album:
  Négy Évszak: Hóesés (2009), 47 perc
  Velvet Moon: Satellites (2011), 61 perc
  Zsebrádió: Két megálló (2012), 39 perc
  Réz Angéla: Üres peron (2017), 45 perc
  ...
```

> **Új elem: három megoldás ugyanarra**
>
> **1. A konstruktor kapja a sort** (9.4 feladat). Rövid, és egy kis programban megfelel:
>
> ```csharp
> public Album(string line) { string[] parts = line.Split(';'); Title = parts[0]; … }
> ```
>
> A baj akkor jön elő, amikor album **nem** a fájlból készül. Ha a felhasználó gépeli be az adatokat, össze kellene ragasztani belőlük egy pontosvesszős sort, csak hogy a konstruktor szétszedhesse.
>
> **2. Külön metódus értelmezi a sort** (`Parse`). A konstruktor az adatokat kapja, és mellé kerül egy **statikus metódus**, amely egy sorból albumot készít. Statikus, mert a hívásakor még nincs album: éppen most készül. A neve azért `Parse`, mert ugyanazt teszi, mint az `int.Parse`: szövegből értéket.
>
> ```csharp
> public static Album Parse(string line)
> {
>     string[] parts = line.Split(';');
>     return new Album(parts[0], parts[1], int.Parse(parts[2]), int.Parse(parts[3]));
> }
> ```
>
> A főprogramban a beolvasás ugyanolyan rövid marad: `albums.Add(Album.Parse(line));`
>
> **3. Külön osztály értelmezi a sort** (`AlbumParser`). Ha kétféle fájl van, az `Album` osztályban két értelmező metódus állna, pedig egyiknek sincs köze ahhoz, hogy **mi** egy album. Ezért kiköltöznek:
>
> ```csharp
> static class AlbumParser
> {
>     public static Album FromCsv(string line) { … }
>     public static Album FromOldFormat(string line) { … }
> }
> ```
>
> **Miért éri meg?**
>
> - Az `Album` csak azt tudja, mi egy album. Nem kell hozzányúlni, ha a fájlban pontosvessző helyett vessző lesz, vagy ha az adat holnaptól adatbázisból jön.
> - Az értelmezés fájl nélkül is kipróbálható: `AlbumParser.FromCsv("A;B;2020;30")`.
> - A hibaüzenet a **forrásra** mutathat: melyik fájl, hányadik sor.
>
> **Melyiket válaszd?** Egy vizsgafeladatban, egyetlen fájllal, az 1. vagy a 2. bőven elég. A 3. akkor kell, ha több forrás van, vagy a program tovább él egy délutánnál.

**Működés:**

1. Készíts `Album` osztályt: négy csak olvasható tulajdonság (`Title`, `Performer`, `Year`, `Minutes`), konstruktor, `ToString`.
2. Készíts `AlbumParser` statikus osztályt a két metódussal. Mindkettő vizsgálja meg, hogy a darabolás után megfelelő számú mezőt kapott-e, és ha nem, dobjon `FormatException` kivételt érthető szöveggel.
3. A régi alakot egyetlen `Split` hívással is szét lehet szedni, ha több elválasztót adsz meg: `line.Split([" - ", " (", "), ", " perc"], StringSplitOptions.None)`. Írd ki a darabokat, mielőtt használnád őket: öt lesz, az utolsó üres.
4. Olvasd be mindkét fájlt ugyanabba a listába. A régi fájl hibás sorát a fájl nevével és a sor számával jelezd.
5. Írd ki az albumokat év szerint rendezve.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Albumok száma | 8: öt az egyik, három a másik fájlból |
| Az `albums-old.txt` 3. sora | hibaüzenet, mert hiányzik belőle az évszám |
| `AlbumParser.FromCsv("Cím;Előadó;2020")` | `FormatException: négy mező kell, 3 van` |
| Az `Album.cs` fájlban rákeresel a `Split` szóra | nincs találat: az osztály nem tud a fájlokról |

**Továbbfejlesztési lehetőségek:**

- Harmadik forrás: a felhasználó gépel be egy albumot. Melyik osztályhoz kell hozzányúlni?
- Írd meg a visszafelé vezető utat is: `AlbumParser.ToCsv(album)`, és mentsd a teljes listát az `albums-all.csv` fájlba.

---

## 25.2 Szétszedve: a pénztár

**Cél:** a 20.1 feladatban a bolt bevételét egy statikus tulajdonság gyűjtötte. Most két pénztár van, délelőtti és délutáni, külön bevétellel. A számolás, az adatok tárolása és a kiírás külön helyre kerül.

**Minta kimenet:**

```text
20 db alma: 8 400 Ft
4 db kenyér: 3 560 Ft
30 db alma: 11 970 Ft
8 db kenyér: sikertelen. Csak 6 db kenyér van raktáron.
0 db alma: érvénytelen mennyiség.
Délelőtt: 2 eladás, 11 960 Ft
Délután: 1 eladás, 11 970 Ft
Raktáron: 50 db alma, 6 db kenyér
```

> **Új elem: tesztelhető kód**
>
> Egy metódus akkor **tesztelhető**, ha magában, gépelés és képernyőnézés nélkül ki lehet próbálni. Három dolog rontja el:
>
> | Ami rontja | Miért? | Helyette |
> |---|---|---|
> | `Console.ReadLine` a számoló metódusban | valakinek gépelnie kell hozzá | az adatot **paraméterben** kapja |
> | `Console.WriteLine` a számoló metódusban | valakinek el kell olvasnia | az eredményt **visszaadja** |
> | statikus, változó adat (`Product.TotalRevenue`) | közös: az egyik próba átírja a másik eredményét | az adat egy **objektumba** kerül |
>
> A statikus bevétel helyett egy pénztár objektum:
>
> ```csharp
> public class Register
> {
>     public int Revenue { get; private set; }
>
>     public int Sell(Product product, int quantity)
>     {
>         product.Remove(quantity);               // ha nem lehet, kivételt dob, és innen már nem fut tovább
>         int price = PriceOf(product, quantity);
>         Revenue += price;
>         return price;
>     }
> }
> ```
>
> Két pénztár két objektum, mindkettőnek saját bevétele van. A `static` attól még jó szó: a `PriceOf` lehet statikus, mert **csak a paramétereitől függ**, és nem jegyez meg semmit.
>
> Figyeld meg a sorrendet a `Sell` metódusban: előbb jön az, ami elromolhat, és csak utána változik a bevétel. Ha a `Remove` kivételt dob, a pénztár érintetlen marad.

**Működés:**

1. `Product` osztály: `Name`, `UnitPrice` (egész), `Stock` (kívülről csak olvasható). A `Remove(int quantity)` csökkenti a készletet; nem pozitív mennyiségre `ArgumentOutOfRangeException`, a készletnél nagyobbra `InvalidOperationException`, a szövegében a készlettel.
2. `Register` osztály: `Revenue`, `SaleCount`, a statikus `PriceOf` és a `Sell`. A 10 000 Ft **fölötti** eladás 5% kedvezményt kap (`összeg * 95 / 100`).
3. A főprogramban két termék (alma: 420 Ft, 100 db; kenyér: 890 Ft, 10 db) és két pénztár van. Az öt eladás: délelőtt 20 alma, 4 kenyér; délután 30 alma, 8 kenyér, 0 alma.
4. A kiírás és a kivételek elkapása egy saját metódusba kerüljön a főprogramban, hogy ne kelljen ötször leírni.
5. Mindkét osztály elé írd oda: `public`. A következő feladatban szükség lesz rá.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| 30 alma | 30 · 420 = 12 600, 5% kedvezménnyel 11 970 Ft |
| 8 kenyér délután | sikertelen; a készlet 6 marad, a délutáni bevétel nem változik |
| A két bevétel | egymástól független: 11 960 és 11 970 Ft |
| A `Sell` metódusban a `Revenue += price` a `Remove` **elé** kerül | a sikertelen eladás is növeli a bevételt: délután 19 090 Ft |
| A `Product.cs` és a `Register.cs` fájlban rákeresel a `Console` szóra | nincs találat |

**Továbbfejlesztési lehetőségek:**

- A pénztár jegyezze meg az eladásait egy listában, és tudja kiírni a legnagyobbat.
- Írd át a 20.2 feladat `UnitConverter` számlálóját ugyanígy: a statikus számláló helyett egy `ConversionLog` objektum számoljon.

---

## 25.3 Első egységtesztek

**Cél:** az előző feladat „Ellenőrizd” táblázatát a gép ellenőrizze, egyetlen gombnyomásra, minden módosítás után.

**A futás eredménye** (a *Test Explorer* ablakban zöld pipák, parancssorból `dotnet test`):

```text
Passed!  - Failed:     0, Passed:     9, Skipped:     0, Total:     9
```

> **Új elem: egységteszt (unit test), xUnit**
>
> Az **egységteszt** egy kis metódus, amely a programod egy darabját próbálja ki, és maga dönti el, jó-e az eredmény. A teszteket egy külön projektbe írod, amely hivatkozik a programodra. Az itt használt tesztkeretrendszer az xUnit; a szoftvertesztelés tantárgyban részletesen tanulod.
>
> ```csharp
> public class ProductTests
> {
>     [Fact]
>     public void Remove_LessThanStock_DecreasesStock()
>     {
>         Product bread = new("kenyér", 890, 10);      // előkészítés (arrange)
>
>         bread.Remove(4);                             // a vizsgált művelet (act)
>
>         Assert.Equal(6, bread.Stock);                // ellenőrzés (assert): elvárt, tényleges
>     }
> }
> ```
>
> - A `[Fact]` jelzi, hogy ez egy teszt. A neve mondja el, mit vizsgál: *metódus_helyzet_elvárás*.
> - `Assert.Equal(elvárt, tényleges)`: ebben a sorrendben.
> - `Assert.Throws<InvalidOperationException>(() => bread.Remove(11));`: akkor sikeres, ha a művelet **pontosan** ilyen kivételt dob. A művelet lambdában áll, hogy a keretrendszer futtassa le, ne te.
> - Több adat ugyanahhoz a teszthez: `[Theory]`, és adatsoronként egy `[InlineData]`.
>
> ```csharp
> [Theory]
> [InlineData(1, 1000)]
> [InlineData(10, 10000)]      // pontosan a határ: még nincs kedvezmény
> [InlineData(11, 10450)]      // 11 000 Ft, 5% kedvezménnyel
> public void PriceOf_ReturnsPriceWithDiscount(int quantity, int expected)
> {
>     Product box = new("doboz", 1000, 50);
>
>     Assert.Equal(expected, Register.PriceOf(box, quantity));
> }
> ```
>
> Ismerős? Az „Ellenőrizd” táblázat két oszlopa: *mit csinálsz* → *mi az elvárt eredmény*.
>
> Bővebben: [egységtesztelés xUnit használatával](https://learn.microsoft.com/dotnet/core/testing/unit-testing-csharp-with-xunit)

**Működés:**

1. Nyisd meg az előző feladat megoldását, és adj hozzá új projektet: a *Solution Explorer* ablakban jobb klikk a megoldáson → *Add → New Project…* → **xUnit Test Project**; a neve legyen a programod neve és a `.Tests` végződés.
2. A tesztprojektben add meg a hivatkozást a programra: jobb klikk a tesztprojekten → *Add → Project Reference…*, és pipáld ki a programot.
3. Írd meg a `ProductTests` osztályt: sikeres eladás; a készletnél több (a kivétel **és** a változatlan készlet); 0 és −3 darab.
4. Írd meg a `RegisterTests` osztályt: a kedvezmény határa; két pénztár egymástól független; sikertelen eladásnál a bevétel nem változik.
5. Futtasd a teszteket: *Test → Run All Tests*.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Az összes teszt futtatása | 9 sikeres (a `[Theory]` minden adatsora külön számít) |
| A `Register` osztályban a kedvezmény feltétele `>` helyett `>=` | egy teszt elbukik: `Expected: 10000`, `Actual: 9500`; a másik nyolc jó marad. Pontosan a határérték leplezte le |
| Kiveszed a `public` szót a `Product` elől | fordítási hiba a tesztprojektben (`CS0122`): a `public` nélküli osztály csak a saját projektjében látszik |
| Az `Assert.Equal` két értékét felcseréled | jó eredménynél nincs különbség; hibánál viszont fordítva írja ki, mit várt, és mit kapott |

**Továbbfejlesztési lehetőségek:**

- Írj teszteket a 10.3 feladat `Donation` osztályához és a 25.1 feladat `AlbumParser` osztályához.
- Rontsd el szándékosan a `Remove` metódust háromféleképpen. Mindhárom hibát elkapja valamelyik teszt? Ha nem, írj hozzá egyet.

---

## 25.4 Közös osztálykönyvtár

<!-- revízió: készül -->
*Új feladat, a revízió során készül el.*

---

## 25.5 Kvízmester

*(a 2013. májusi emelt szintű, idegen nyelvű informatikaérettségi „Számok” feladata alapján, új kérdésekkel)*

**Cél:** záró feladat. Egy vetélkedő minden kérdésére egy egész szám a válasz. A kérdések egy fájlban vannak, témakörrel és pontszámmal. A program jellemzi a kérdéssort, feltesz egy véletlen kérdést a kért témakörből, és összeállít egy tízkérdéses feladatlapot.

**Adatfájl:** `quiz-questions.txt` (UTF-8, fejléc nélkül). Egy kérdés **két sor**: az első a kérdés szövege, a második a helyes válasz, a pontszám (1–3) és a témakör, szóközzel elválasztva.

```text
Melyik évben volt a mohácsi csata?
1526 1 történelem
Hány éle van egy kockának?
12 1 matematika
```

**Minta kimenet:**

```text
1. feladat: 24 kérdés van a fájlban.
2. feladat: 6 matematikakérdés: 1 pontos 3, 2 pontos 1, 3 pontos 2.
3. feladat: A válaszok 7 és 42195 közé esnek.
4. feladat: Témakörök: földrajz, informatika, kémia, matematika, sport, történelem
5. feladat: Milyen témakörből kér kérdést? «történelem»
    Melyik évben volt a mohácsi csata? «nem tudom»
    Egész számot kérek: «1514»
    A válasz 0 pontot ér.
    A helyes válasz: 1526
6. feladat: quiz-sheet.txt
```

A `quiz-sheet.txt` tartalma (a kérdések a véletlentől függnek):

```text
1 144 Mennyi 12 négyzete?
1 8 Hány bit egy bájt?
2 10 Mennyi az 1010 kettes számrendszerbeli szám tízes számrendszerben?
...
A feladatsorra összesen 15 pont adható.
```

> **Kapaszkodó: véletlen, amelyet ki lehet próbálni**
>
> Ha a sorsoló metódus maga hozza létre a `Random` objektumot, minden futásnál más jön ki, és nem tudod ellenőrizni. Ezért a véletlent is **paraméterként** kapja:
>
> ```csharp
> public static List<Question> Pick(List<Question> questions, int count, Random random)
> {
>     …
>     Question[] shuffled = [.. questions];        // másolat: az eredeti lista sorrendje marad
>     random.Shuffle(shuffled);                    // keverés (5.5 feladat)
>     return shuffled.Take(count).ToList();
> }
> ```
>
> A főprogram `new Random()` vagy próba közben `new Random(2026)` objektumot ad át (6.1 feladat). A keverés után az első néhány elem biztosan mind különböző: ismétlődést nem kell vizsgálni.

**Működés:**

1. Készíts `Question` osztályt (`Text`, `Answer`, `Points`, `Topic`). A konstruktor csak 1, 2 vagy 3 pontot fogadjon el. A statikus `Parse(string text, string details)` a két sorból készítsen kérdést; a `Score(int answer)` adja meg, hány pontot ér egy válasz.
2. Olvasd be a fájlt; egy lépésben két sort (9. fejezet, túranapló). Hány kérdés van?
3. Hány matematikakérdés van, és közülük hány ér 1, 2, illetve 3 pontot? Egész mondatban válaszolj.
4. Milyen határok közé esnek a válaszok? Milyen témakörök vannak, ismétlődés nélkül, névsorban?
5. Kérj be egy témakört, és sorsolj belőle egy kérdést; minden ilyen kérdésnek legyen esélye. Kérd be a választ (ha nem egész szám, kérd újra), és írd ki a kapott pontot; rossz válasznál a helyeset is. Nem létező témakörnél: `Ilyen témakör nincs.`
6. Készíts tíz **különböző** kérdésből álló feladatlapot a `quiz-sheet.txt` fájlba: soronként a pontszám, a válasz és a kérdés; az utolsó sorban az összes pont.
7. A sorsolás kerüljön külön, `QuizMaker` nevű statikus osztályba. Ha több kérdést kérnek, mint amennyi van, dobjon `ArgumentException` kivételt.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| 1–4. feladat | a minta értékei; a hat témakör kérdéseinek száma összesen 24 |
| `biológia` | `Ilyen témakör nincs.` |
| Jó válasz | a kérdés pontszáma, és a helyes válasz nem jelenik meg újra |
| A `quiz-sheet.txt` | 11 sor, minden kérdés egyszer; az utolsó sor összege egyezik a sorok elején álló számok összegével |
| A programot többször futtatod `new Random()` használatával | mindig más feladatlap; `new Random(2026)` használatával mindig ugyanaz |
| A `SheetSize` értéke 30 | `ArgumentException: Csak 24 kérdés van. (Parameter 'count')` |
| A fájlban egy pontszámot 5-re írsz át | `ArgumentOutOfRangeException` a beolvasáskor: `A pontszám 1, 2 vagy 3 lehet.` |

**Továbbfejlesztési lehetőségek:**

- Írj egységteszteket: `Parse` (jó és hibás sor), `Score` (jó és rossz válasz), `Pick` (nincs ismétlődés; túl sok kérdés).
- A feladatlap pontszáma legyen pontosan 20. (Keverj addig, amíg nem annyi, de legfeljebb ezerszer.)
- Tízkérdéses játék: a végén az elért pontszám és százalék.

---

## Összefoglalás

- Az adat osztálya ne tudja, hogyan néz ki a fájl: `Album.Parse(line)`, vagy külön `AlbumParser`.
- Tesztelhető kód: paraméterben kap, visszatérési értékben ad, nem ír a konzolra, és nincs közös, változó statikus adata.
- Egységteszt: előkészítés, művelet, `Assert`. Határérték mindig legyen köztük.

A fejezet mintái egy programban:

```csharp
#nullable disable
string[] lines = ["Kék Bolygó;12:30;45", "Kavicsok;14:00;", "Zsebrádió;25:10;50", "Mira Holm;16:15;-5", "Borostyán;18:00;60"];

List<Show> shows = [];
for (int i = 0; i < lines.Length; i++)
{
    try                                                         // soronként: egy hibás sor nem állítja meg a többit
    {
        shows.Add(Show.Parse(lines[i]));
    }
    catch (FormatException ex)                                  // hibás alak
    {
        Console.WriteLine($"{i + 1}. sor: {ex.Message}");
    }
    catch (ArgumentException ex)                                // jó alak, tiltott érték
    {
        Console.WriteLine($"{i + 1}. sor, {ex.ParamName}: szabálytalan érték");
    }
}
Console.WriteLine($"{shows.Count} jó sor, összesen {shows.Sum(s => s.Minutes)} perc");

class Show             // a rövidség kedvéért itt egy fájlban
{
    public string Performer { get; }
    public TimeOnly Start { get; }
    public int Minutes { get; }

    public Show(string performer, TimeOnly start, int minutes)
    {
        if (minutes <= 0)                                       // a szabály az osztályban: nem jöhet létre rossz objektum
        {
            throw new ArgumentOutOfRangeException(nameof(minutes));
        }
        Performer = performer;
        Start = start;
        Minutes = minutes;
    }

    public static Show Parse(string line)                       // a fájl formája külön metódusban
    {
        string[] parts = line.Split(';');
        return new Show(parts[0], TimeOnly.Parse(parts[1]), int.Parse(parts[2]));
    }
}
```

A kimenete:

```text
2. sor: The input string '' was not in a correct format.
3. sor: String '25:10' was not recognized as a valid TimeOnly.
4. sor, minutes: szabálytalan érték
2 jó sor, összesen 105 perc
```

## Gyakorló feladatok

1. **Piaci árak.** A 9.4 feladat `MarketItem` osztályában a konstruktor kapja a sort. Alakítsd át `Parse` metódusra, hogy a konstruktor az adatokat kapja.
2. **Átváltó, tesztekkel.** A 20.2 feladat `UnitConverter` osztályához írj egységteszteket: 0 °C, −40 °C, 100 km, 59 és 60 perc.
3. **Gépjárműadó, tesztekkel.** A 19.3 feladat `RatePerKw` metódusához írj egyetlen `[Theory]` tesztet, amely minden sávhatár mindkét oldalát kipróbálja.
4. **Szállítás, tesztekkel.** A 24.2 feladat három szállítási módjához írj teszteket az „Ellenőrizd” táblázat alapján.
5. **Mentés és visszaolvasás.** Mentsd a `Donation` listát fájlba, olvasd vissza, és írj tesztet arra, hogy ugyanannyi elemet és ugyanakkora összeget kapsz.

> **Vizsgaszemmel.** A tesztelhető kód a konzolos feladatban nem külön kérdés, de rövidebb és biztosabb megoldáshoz vezet.
>
> - **A számolás kerüljön metódusba vagy tulajdonságba.** Az osztály számít, a főprogram kérdez és kiír: így a kód rövidebb, és a tiszta kód elveinek is megfelel.
> - **Az egységteszt a szakma követelményei között is szerepel** (a KKK a manuális és az automatizált tesztelést is említi), a vizsgaremekhez biztosan kelleni fog.

<!-- pdf-page-break -->

# 26 – Adatbázis-kezelés (SQLite)

<!-- revízió: készül -->
*Új fejezet, a revízió során készül el.*

<!-- pdf-page-break -->

# 27 – Futásidő, keresés, rendezés, rekurzió

<!-- revízió: készül -->
*Új fejezet, a revízió során készül el.*

<!-- pdf-page-break -->

# 28 – Adatszerkezetek

<!-- revízió: készül -->
*Új fejezet, a revízió során készül el.*

<!-- pdf-page-break -->

# 29 – Vizsgafelkészítés

| | |
|---|---|
| **Témakör** | a szakmai vizsga konzolos feladata: pontok, idő, sorrend; megoldási váz; részpontok mentése, ha valami nem megy; három teljes, időre megoldható feladatsor pontozással |
| **Előfeltétel** | 08–09. és 12–17. fejezet (a 15. fejezet nélkül is megoldható) |
| **Törzsfeladatok** | 29.1, 29.2, és a 29.3–29.5 közül legalább kettő, időre |
| **Becsült idő** | kb. 8 tanóra |

Ebben a fejezetben nincs új eszköz. Azt gyakorlod, hogyan lesz a tudásodból **pont**, adott idő alatt, egyedül, idegen adatokkal.

**Mire számíts?** A szakma képzési és kimeneti követelményei (KKK) szerint a szakmai vizsga helyszínen megoldott része, az *Asztali- és webes szoftverfejlesztés, adatbázis-kezelés* **240 perces**, és összesen 65 pontot ér:

| Rész | Pont | Az időből arányosan |
|---|---|---|
| **konzolos asztali alkalmazás (Java vagy C#)** | **15** | **kb. 55 perc** |
| grafikus asztali alkalmazás (Java vagy C#) | 10 | kb. 37 perc |
| reszponzív weboldal | 10 | kb. 37 perc |
| backend (REST API) | 15 | kb. 55 perc |
| frontend (REST API kliens) | 15 | kb. 55 perc |

Az arányos idő csak számolás: a 240 percet te osztod be, a KKK részenként nem ír elő időt. Két dolog viszont következik belőle. A konzolos feladatra **nagyjából 55 perced** van, ha a többire is jutni akarsz. És egy pont kb. 3–4 percet ér: ha egy kétpontos kérdésen már negyedórája ülsz, a többi résztől veszed el az időt.

**A feladatsorokról.** A 29.3–29.5 feladatsor saját, kitalált feladat: a 15 ponthoz és az 55 perchez igazodik, de nem korábbi vizsgafeladat. A valódi feladatok szövege, sorrendje és pontozása ettől eltérhet.

---

## 29.1 Az első tíz perc

**Cél:** legyen egy vázad, amelyet gondolkodás nélkül le tudsz írni. Ha a beolvasás rutin, az idő a kérdésekre marad.

**A váz:**

```csharp
#nullable disable
using System.Globalization;                                     // ha van tizedespontos szám

const string DataFolder = "..\\..\\..\\data\\";

List<Item> items = [];
using StreamReader reader = new(DataFolder + "boardgames.csv");
reader.ReadLine();                                              // csak ha van fejléc
while (!reader.EndOfStream)
{
    string[] parts = reader.ReadLine().Split(',');              // az elválasztó a fájlból
    items.Add(new Item
    {
        Name = parts[0],
        Price = int.Parse(parts[4]),
        Rating = double.Parse(parts[5], CultureInfo.InvariantCulture),
    });
}
Console.WriteLine($"Beolvasva: {items.Count}");                 // ellenőrzés: egyezik a fájllal?

// 3. feladat

// 4. feladat

class Item             // a saját fájljába kerül: Item.cs
{
    public string Name { get; set; }
    public int Price { get; set; }
    public double Rating { get; set; }
}
```

**Az első tíz perc menete:**

1. **Olvasd végig a feladatot** (2 perc). Húzd alá: a projekt neve, a kimeneti fájl neve, és hogy mely oszlopokkal kell **számolni**.
2. **Nézd meg az adatfájlt** (1 perc). Van-e fejléc? Mi az elválasztó? Pont vagy vessző a tizedesjel? Van-e üres mező, `-` vagy szöveg a szám helyén?
3. **Projekt, adatfájl, osztály** (3 perc). A tulajdonságok a fájl oszlopainak sorrendjében.
4. **Beolvasás és darabszám** (3 perc). Futtasd. Ha a darabszám jó, a pontok harmada közel van.
5. **Mentés** (1 perc). Innentől mindig legyen egy működő változatod.

**Működés:** gyakorold a vázat időre. Válassz ki egy fájlt a `data` mappából, állíts be tíz percet, és írd meg hozzá az osztályt és a beolvasást **üres projektből, másolás nélkül**. Ismételd más-más fájllal, amíg bele nem férsz.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| `boardgames.csv` (fejléc, vessző, tizedespont) | 16 elem |
| `trains.csv` (időpont) | 51 elem |
| `coding-contest.csv` (pontosvessző) | 39 elem |
| `parcels.csv` (dátum és időpont, üres mező) | 80 elem |
| `market-prices.csv` (nincs fejléc, tizedesvessző, szóközök, üres sor) | 11 elem; aki ezt tíz perc alatt megírja, azt a vizsgán nem éri meglepetés |

---

## 29.2 Mentsd meg a részpontokat

**Cél:** nem minden kérdés fog menni. Itt azt gyakorlod, hogyan érjen pontot az is, ami nincs kész.

**Az alapszabályok:**

1. **Ami nem fordul le, az mindent magával ránt.** Egyetlen hibás sor miatt a jó kérdések sem futnak le. A hibás részt tedd megjegyzésbe (`Ctrl+K`, `Ctrl+C`), és írj mellé egy mondatot: mit szerettél volna.
2. **A kérdések többsége nem függ egymástól.** Ha a 4. nem megy, attól az 5. még mehet.
3. **Ha a beolvasás nem megy,** vegyél fel kézzel három objektumot a listába, és oldd meg a kérdéseket azokon. Így a lekérdezéseid láthatók és futtathatók.
4. **Hosszabban is jó.** Ha a LINQ nem jut eszedbe, írj ciklust. Ha a `GroupBy` nem megy, számolj szótárral (16.1 feladat).
5. **A kimenet számít.** A sorszám (`5. feladat:`), a kiírt szöveg és a tizedesjegyek száma olcsó pont: ezeken ne veszíts.

**Hibaüzenetből javítás.** Ezek a leggyakoribb üzenetek, és ez szokott mögöttük lenni:

| Üzenet | Rendszerint ez a baj |
|---|---|
| `CS1002: ; expected` | hiányzik a pontosvessző, sokszor az **előző** sor végéről |
| `CS0103: The name '…' does not exist` | elgépelt vagy másik blokkban létrehozott változó |
| `CS0029: Cannot implicitly convert type 'string' to 'int'` | kimaradt az `int.Parse` |
| `CS0029: … 'int' to '…'` (saját osztály) | `Min` vagy `Max` a `MinBy`, `MaxBy` helyett: az érték kell, vagy az elem? |
| `CS1061: 'IGrouping<…>' does not contain a definition for '…'` | a csoportnak `Key` tulajdonsága van, nem az elem tulajdonságai |
| `FormatException` a beolvasáskor | a fejlécet is számnak olvasod; rossz elválasztó vagy tizedesjel; üres mező |
| `IndexOutOfRangeException` a beolvasáskor | rossz elválasztó, üres sor a fájl végén, vagy eggyel nagyobb index |
| `FileNotFoundException`, `DirectoryNotFoundException` | a fájl nincs a projekt `data` mappájában, vagy hibás az útvonal |

A kapott program (a fejezet végén) pont erről szól: egy félbemaradt, le nem forduló megoldást kell tíz perc alatt működővé tenned.

---

<!-- pdf-page-break -->

## 29.3 Feladatsor: Naperőmű a tetőn

*(15 pont, 55 perc)*

Egy család napelemet szereltetett a háza tetejére, és egész nyáron feljegyezték, mennyi áramot termelt a rendszer, és mennyit fogyasztottak. A `solar.csv` fájl (UTF-8 kódolású, az első sora fejléc, az elválasztó vessző, a tizedesjel pont) soronként egy nap adatait tartalmazza, időrendben: a dátumot, a termelést és a fogyasztást kilowattórában (kWh), valamint az időjárást, amely `napos`, `felhős`, `borult` vagy `esős` lehet.

```text
Datum,Termeles_kWh,Fogyasztas_kWh,Idojaras
2026-06-01,31.0,13.5,napos
2026-06-02,31.8,16.1,napos
```

Készítsen konzolos alkalmazást `SolarRoof` néven, és oldja meg a következő feladatokat! A képernyőre írást igénylő feladatok eredménye előtt írja ki a feladat sorszámát! A kiírt szöveg eltérhet a mintától, az adatoknak viszont egyezniük kell vele.

1. Hozzon létre osztályt `SolarDay` néven, amely egy nap adatait tárolja! Az osztálynak legyen egy csak olvasható, számított tulajdonsága, amely a nap egyenlegét adja meg: a termelés és a fogyasztás különbségét!
2. Olvassa be a `solar.csv` fájl adatait, és tárolja el egy olyan listában, amelynek elemei az 1. feladatban létrehozott osztály példányai!
3. Írja ki, hány nap adata szerepel a fájlban, és mennyi volt az összes termelés és az összes fogyasztás! Írja ki azt is, mennyivel volt több a termelés!
4. Melyik napon termelt a legtöbbet a rendszer? Írja ki a dátumot, a termelést és az időjárást!
5. Hány olyan nap volt, amikor a fogyasztás **meghaladta** a termelést, tehát a hálózatról kellett áramot venni?
6. Kérjen be egy dátumot, és írja ki az aznapi időjárást és egyenleget! Ha a megadott napról nincs adat, írja ki a minta szerinti üzenetet!
7. Időjárásonként csoportosítva írja ki, hány ilyen nap volt, és átlagosan mennyit termelt ilyenkor a rendszer! A legnagyobb átlag legyen elöl!
8. Készítsen `monthly-balance.txt` néven szövegfájlt, amely havonta egy sorban tartalmazza a hónap sorszámát és a hónap egyenlegét!

**Minta:**

```text
3. feladat: 92 nap alatt 1859,8 kWh termelés, 1262,5 kWh fogyasztás
    A termelés 597,3 kWh-val több.
4. feladat: 2026. 08. 01., 33,8 kWh, napos
5. feladat: 26 napon kellett a hálózatról áramot venni.
6. feladat: Kérem a napot (éééé-hh-nn): «2026-07-15»
    felhős idő, egyenleg: 6,1 kWh
7. feladat:
    napos: 38 nap, átlagosan 30,2 kWh
    felhős: 28 nap, átlagosan 20,3 kWh
    borult: 4 nap, átlagosan 9,4 kWh
    esős: 22 nap, átlagosan 4,8 kWh
8. feladat: monthly-balance.txt
```

A `monthly-balance.txt` tartalma:

```text
6. hónap: 167,3 kWh
7. hónap: 306,5 kWh
8. hónap: 123,5 kWh
```

**Pontozás és időterv:**

| Feladat | Pont | Mire jár? | Időterv |
|---|---|---|---|
| 1. osztály | 2 | az adatok megfelelő típussal (1); a számított tulajdonság (1) | 6 perc |
| 2. beolvasás | 2 | a fájl megnyitása, fejléc, ciklus (1); darabolás, átalakítás, lista (1) | 8 perc |
| 3. összesítés | 2 | darabszám és a két összeg (1); a különbség (1) | 5 perc |
| 4. legtöbb | 2 | a megfelelő nap megkeresése (1); az adatainak kiírása (1) | 6 perc |
| 5. megszámlálás | 1 | a jó feltétel és a darabszám | 3 perc |
| 6. keresés | 2 | bekérés és keresés (1); a „nincs adat” eset (1) | 8 perc |
| 7. csoportosítás | 2 | csoportok, darabszám, átlag (1); sorrend (1) | 8 perc |
| 8. fájlba írás | 2 | a fájl létrejön, a sorok formája jó (1); a havi egyenlegek jók (1) | 7 perc |
| | **15** | ellenőrzés a mintával | 4 perc |

**Ellenőrizd (ha letelt az idő):**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| 6. feladat: `2026-09-01` | `Erről a napról nincs adat.` |
| 5. feladat, `>=` feltétellel | 27: június 21-én a termelés és a fogyasztás egyenlő volt, akkor nem kellett áramot venni |
| A három havi egyenleg összege | 597,3 kWh, ugyanannyi, mint a 3. feladatban |
| A darabszámok összege a 7. feladatban | 38 + 28 + 4 + 22 = 92 |

---

<!-- pdf-page-break -->

## 29.4 Feladatsor: Délelőtt a rádióban

*(15 pont, 55 perc)*

Egy helyi rádió minden lejátszott dalt naplóz. A `playlist.csv` fájl (UTF-8 kódolású, az első sora fejléc, az elválasztó vessző) egy délelőtt adásának dalait tartalmazza időrendben: a kezdés időpontját, az előadó nevét, a dal címét, a hosszát másodpercben, és hogy magyar nyelvű-e (`igen` vagy `nem`).

```text
Kezdet,Eloado,Cim,Masodperc,Magyar
06:00:00,The Paper Boats,Harbour Lights,219,nem
06:03:44,Borostyán,Hazafelé,214,igen
```

Készítsen konzolos alkalmazást `RadioPlaylist` néven, és oldja meg a következő feladatokat! A képernyőre írást igénylő feladatok eredménye előtt írja ki a feladat sorszámát!

1. Hozzon létre osztályt `Song` néven! Az adatait konstruktor állítsa be, és kívülről csak olvasni lehessen őket! Legyen egy metódusa, amely a dal hosszát `perc:másodperc` alakú szövegként adja vissza, a másodpercet mindig két számjeggyel (`3:05`)!
2. Olvassa be a `playlist.csv` fájl adatait egy `Song` típusú objektumokból álló listába!
3. Hány dal szólt, és mennyi volt a dalok összes hossza? Az időt `óra:perc:másodperc` alakban írja ki!
4. A rádió vállalta, hogy a dalok legalább 40%-a magyar nyelvű lesz. Írja ki a magyar dalok arányát egy tizedesjegyre, és hogy teljesítették-e a vállalást!
5. Melyik dal szólt a legtöbbször, és hányszor? Ha több ilyen dal is van, mindegyiket írja ki! (Egy dalt az előadó és a cím együtt azonosít.)
6. Kérje be egy előadó nevét, és sorolja fel, mikor melyik dala szólt, a dal hosszával együtt! Ha az előadótól nem játszottak semmit, írja ki: `Tőle nem játszottak dalt.`
7. A műsorszerkesztő szabálya szerint ugyanattól az előadótól két dal nem követheti egymást. Írja ki azokat az eseteket, amikor ezt megszegték: a második dal kezdését, az előadót és a két címet!
8. Készítsen `hourly-songs.txt` néven szövegfájlt, amely óránként egy sorban tartalmazza a dalok számát és az óra leghosszabb dalának címét!

**Minta:**

```text
3. feladat: 76 dal, összesen 4:32:42
4. feladat: A magyar dalok aránya 43,4%, a vállalást teljesítették.
5. feladat: A legtöbbször (9 alkalommal) játszott dal:
    Dana Reed: Tomorrow Maybe
6. feladat: Kérem az előadó nevét: «Zsebrádió»
    08:06 Holnapután (2:58)
    08:18 Két megálló (3:15)
    08:27 Két megálló (3:15)
    08:34 Két megálló (3:15)
    09:57 Holnapután (2:58)
    10:09 Két megálló (3:15)
    10:57 Holnapután (2:58)
7. feladat:
    07:20 Echo Garden: Open Window, Seventeen
    09:48 The Paper Boats: Harbour Lights, Slow Train
8. feladat: hourly-songs.txt
```

Az `hourly-songs.txt` eleje:

```text
6 óra: 13 dal, a leghosszabb: Hóesés
7 óra: 13 dal, a leghosszabb: Slow Train
8 óra: 13 dal, a leghosszabb: Letters
```

**Pontozás és időterv:**

| Feladat | Pont | Mire jár? | Időterv |
|---|---|---|---|
| 1. osztály | 2 | konstruktor és csak olvasható tulajdonságok (1); a hosszt adó metódus (1) | 8 perc |
| 2. beolvasás | 2 | a fájl megnyitása, fejléc, ciklus (1); darabolás, átalakítás, lista (1) | 7 perc |
| 3. összesítés | 2 | darabszám és összeg (1); az idő alakja (1) | 5 perc |
| 4. arány | 1 | az arány és a döntés | 4 perc |
| 5. leggyakoribb | 2 | csoportosítás két adat szerint (1); a legnagyobb darabszám, holtversennyel (1) | 8 perc |
| 6. keresés | 2 | bekérés és lista (1); a „nem játszottak” eset és a hossz alakja (1) | 7 perc |
| 7. szomszédok | 2 | szomszédos elemek összehasonlítása (1); a kért adatok kiírása (1) | 7 perc |
| 8. fájlba írás | 2 | a fájl létrejön, a sorok formája jó (1); óránkénti adatok (1) | 6 perc |
| | **15** | ellenőrzés a mintával | 3 perc |

**Ellenőrizd (ha letelt az idő):**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| 6. feladat: `zsebrádió`, kisbetűvel | `Tőle nem játszottak dalt.` (a feladat nem kért kis- és nagybetűtől független keresést) |
| 4. feladat, `(double)` nélkül | 0,0%: egész osztás |
| 7. feladat, ha a ciklus `i = 0`-val indul, és az `i - 1`. elemet nézi | `ArgumentOutOfRangeException` |
| Az `hourly-songs.txt` darabszámainak összege | 76 |

---

<!-- pdf-page-break -->

## 29.5 Feladatsor: Madárgyűrűzés

*(15 pont, 55 perc)*

Egy madárgyűrűző táborban a befogott madarakra egyedi számú gyűrű kerül, megmérik őket, és elengedik. Ha egy madarat később újra befognak, a gyűrűjéről felismerik, és ismét megmérik. A `ringing.csv` fájl (UTF-8 kódolású, az első sora fejléc, az elválasztó vessző, a tizedesjel pont) soronként egy **befogás** adatait tartalmazza, rendezetlenül: a gyűrű számát, a madár faját, a befogás napját és helyszínét, a szárny hosszát milliméterben és a madár tömegét grammban.

```text
Gyuruszam,Faj,Datum,Helyszin,Szarny_mm,Tomeg_g
HU4359,vörösbegy,2026-09-11,Arborétum,72,17.6
HU4401,kék cinege,2026-09-14,Tölgyes,68,12.5
```

Készítsen konzolos alkalmazást `BirdRinging` néven, és oldja meg a következő feladatokat! A képernyőre írást igénylő feladatok eredménye előtt írja ki a feladat sorszámát!

1. Hozzon létre osztályt `Catch` néven egy befogás adatainak tárolására!
2. Olvassa be a `ringing.csv` fájl adatait egy listába!
3. Hány befogás történt, és hány **különböző** madarat fogtak be?
4. Melyik a legnagyobb mért tömeg? Írja ki a madár gyűrűszámát, faját és tömegét!
5. Írja ki fajonként, hány különböző madarat fogtak be! A legtöbb egyedet számláló faj legyen elöl, azonos darabszám esetén a fajok neve döntsön!
6. Mely madarakat fogták be legalább háromszor? Írja ki a gyűrűszámukat, a fajukat és a befogások számát, a legtöbbször befogottal kezdve!
7. Kérjen be egy gyűrűszámot, és írja ki a madár befogásait időrendben (nap, helyszín, tömeg), majd az első és az utolsó mérés közötti tömegváltozást! Ha ilyen gyűrűszám nincs az adatok között, írja ki a minta szerinti üzenetet!
8. Készítsen `places.txt` néven szövegfájlt, amely helyszínenként egy sorban, ábécérendben felsorolja az ott befogott fajokat! Minden faj egyszer szerepeljen!

**Minta:**

```text
3. feladat: 78 befogás, 57 különböző madár
4. feladat: A legnehezebb madár: HU4114, zöldike, 29,7 g
5. feladat:
    széncinege: 16 madár
    vörösbegy: 12 madár
    kék cinege: 9 madár
    zöldike: 8 madár
    erdei pinty: 5 madár
    tengelic: 5 madár
    csuszka: 2 madár
6. feladat:
    HU4149 (vörösbegy): 4 alkalommal
    HU4324 (csuszka): 4 alkalommal
    HU4191 (vörösbegy): 3 alkalommal
    HU4387 (zöldike): 3 alkalommal
7. feladat: Kérem a gyűrűszámot: «HU4149»
    09. 18. Arborétum, 16,7 g
    09. 26. Arborétum, 18,1 g
    10. 12. Arborétum, 16,8 g
    11. 01. Arborétum, 18,3 g
    Tömegváltozás: +1,6 g
8. feladat: places.txt
```

A `places.txt` eleje:

```text
Arborétum: erdei pinty, kék cinege, széncinege, tengelic, vörösbegy, zöldike
Nádas: csuszka, erdei pinty, kék cinege, széncinege, tengelic, vörösbegy, zöldike
```

**Pontozás és időterv:**

| Feladat | Pont | Mire jár? | Időterv |
|---|---|---|---|
| 1. osztály | 1 | az adatok megfelelő típussal | 5 perc |
| 2. beolvasás | 2 | a fájl megnyitása, fejléc, ciklus (1); darabolás, átalakítás, lista (1) | 8 perc |
| 3. darabszámok | 2 | befogások (1); különböző madarak (1) | 5 perc |
| 4. legnehezebb | 1 | a megfelelő befogás megkeresése és kiírása | 4 perc |
| 5. fajonként | 3 | csoportosítás faj szerint (1); különböző madarak száma a csoportban (1); sorrend (1) | 10 perc |
| 6. visszatérők | 2 | csoportosítás és szűrés (1); a kért adatok, sorrend (1) | 7 perc |
| 7. egy madár | 2 | befogások időrendben, a „nincs ilyen” eset (1); tömegváltozás (1) | 8 perc |
| 8. fájlba írás | 2 | a fájl létrejön, helyszínenként egy sor (1); fajok ismétlődés nélkül, rendezve (1) | 6 perc |
| | **15** | ellenőrzés a mintával | 2 perc |

**Ellenőrizd (ha letelt az idő):**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| 5. feladat: a darabszámok összege | 57, a különböző madarak száma; ha 78-at kapsz, befogásokat számoltál, nem madarakat |
| 7. feladat: `HU0000` | `Ilyen gyűrűszámú madár nem szerepel az adatok között.` |
| A 7. feladatból kimarad a rendezés | a befogások összevissza sorrendben állnak, és a tömegváltozás is más lehet |
| A `places.txt` | 4 sor; a Patakpart sorában négy faj |

---

## Ellenőrzőlista a beadás előtt

- [ ] A program **lefordul**, és hiba nélkül végigfut.
- [ ] A projekt, az osztály és a kimeneti fájl neve **betűre** az, amit a feladat kér.
- [ ] Minden kiírás előtt ott a feladat sorszáma.
- [ ] A darabszámok, összegek, tizedesjegyek egyeznek a mintával.
- [ ] A bekérős feladatot létező **és** nem létező adattal is kipróbáltam.
- [ ] A kimeneti fájlt megnyitottam, és megnéztem.
- [ ] A nem működő részek megjegyzésben vannak, egy mondat magyarázattal.
- [ ] A **teljes** projektmappát adom be, nem csak a `Program.cs` fájlt.

## Kapott program: félbemaradt megoldás

A `ch29-unfinished.cs` fájl a jegyzet `given-programs` mappájában van, a `used-cars.csv` (14.7 feladat) kell hozzá. Ez egy félbemaradt vizsgamegoldás. **Nem fordul le.** Állíts be tíz percet, és tedd működővé.

```csharp
#nullable disable
const string FilePath = "..\\..\\..\\data\\used-cars.csv";

List<UsedCar> cars = [];
using StreamReader reader = new(FilePath);
while (!reader.EndOfStream)
{
    string[] parts = reader.ReadLine().Split(',');
    cars.Add(new UsedCar
    {
        Brand = parts[0],
        Model = parts[1],
        Year = int.Parse(parts[2]),
        Km = parts[3],
        Fuel = parts[4],
        Price = int.Parse(parts[5]),
    });
}

Console.WriteLine($"1. feladat: {cars.Count} autó");

UsedCar cheapest = cars.Min(c => c.Price);
Console.WriteLine($"2. feladat: A legolcsóbb: {cheapest.Brand} {cheapest.Model}, {cheapest.Price:N0} Ft")

Console.WriteLine($"3. feladat: Az átlagár: {car.Average(c => c.Price):N0} Ft");

Console.WriteLine("4. feladat:");
foreach (var g in cars.GroupBy(c => c.Fuel).OrderByDescending(g => g.Count()))
{
    Console.WriteLine($"    {g.Fuel}: {g.Count()} db");
}

class UsedCar
{
    public string Brand { get; set; }
    public string Model { get; set; }
    public int Year { get; set; }
    public int Km { get; set; }
    public string Fuel { get; set; }
    public int Price { get; set; }
}
```

**Előbb értsd meg:**

1. Fordítsd le. Hány hibát jelez a fordító? Javítsd ki, és fordítsd újra: miért lett több?
2. Mindegyik hibánál előbb olvasd el az üzenetet, keresd meg a 29.2 feladat táblázatában, és csak utána nézd a sort.

**Módosítsd:**

1. Javítsd ki a fordítási hibákat, majd azt, amitől futás közben leáll.
2. A legolcsóbb autóból kettő is van: írd ki mindegyiket.
3. Egészítsd ki az 5. feladattal: kérj be egy márkát, és írd ki az autóit ár szerint növekvő sorrendben; ha nincs ilyen, írj ki üzenetet.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Az első fordítás | egy hiba: `CS1002: ; expected` |
| A pontosvessző pótlása után | négy új hiba: kétszer `CS0029`, egyszer `CS0103`, egyszer `CS1061`. A fordító a típusokat csak akkor vizsgálja, ha a program szerkezete már rendben van |
| Mind az öt javítása után | lefordul, de futás közben leáll: `FormatException: The input string 'Evjarat' was not in a correct format.` |
| A hiányzó sor pótlása után | 34 autó; a legolcsóbb: Opel Astra, 890 000 Ft; átlagár: 3 303 235 Ft; benzin 21, dízel 9, hibrid 4 db |

## Gyakorló feladatok

**Villámkérdések.** Tíz egyperces kérdés tíz ismert fájlhoz. Vedd elő azt a projektet, amelyben a fájlt már beolvastad, és kérdésenként legfeljebb három percet adj magadnak. A helyes válasz a táblázat végén van, hogy azonnal lásd, jó-e.

| # | Fájl | Kérdés | Válasz |
|---|---|---|---|
| 1. | `trains.csv` | Hány nemzetközi vonat indult legalább 10 perc késéssel? | 2 |
| 2. | `trains.csv` | Melyik vonaton utaztak a legtöbben, és hová ment? | IC815, Debrecen (689 utas) |
| 3. | `theatre.csv` | Melyik műfaj hozta a legtöbb bevételt, és mennyit? | musical, 10 443 800 Ft |
| 4. | `used-cars.csv` | Hány 2015 utáni (2016-os vagy újabb) dízel van, és mennyi az átlagáruk? | 5 db, 3 462 000 Ft |
| 5. | `concerts.csv` | Hány koncert kezdődött 20:00-kor vagy később, és összesen hány nézővel? | 18 koncert, 98 418 néző |
| 6. | `rentals.csv` | Melyik kölcsönzés hozta a legtöbb bevételt? (Az első és az utolsó nap is számít.) | K111, parkettacsiszoló, 72 000 Ft |
| 7. | `matches.csv` | Hány mérkőzésen esett legalább négy gól? | 11 |
| 8. | `election.csv` | Melyik körzetben volt a legszorosabb a verseny az első két jelölt között? | 1. körzet, 17 szavazat |
| 9. | `boardgames.csv` | Hány játék játszható négy fővel legfeljebb 60 perc alatt? | 9 |
| 10. | `calls.csv` | Melyik napon telefonáltak összesen a legtöbbet, és mennyit? | 09. 14., 1:00:52 |

> **Vizsgaszemmel.** A felkészülés utolsó heteire:
>
> - **Időre gyakorolj.** Egy feladatsor óra nélkül megoldva mást mutat, mint 55 perc alatt. Írd fel, melyik kérdésnél hol tartottál.
> - **Üres projektből indulj,** a régi megoldásaid nélkül. A vázat fejből kell tudnod.
> - **Javítsd ki magad a pontozótáblával,** és írd össze, hol vesztettél pontot: nem tudtad, elnézted, vagy nem jutott rá idő? Mindháromnak más az orvossága.
> - **Oldd meg újra** egy hét múlva azt a feladatsort, amelyik nem sikerült.
> - **A hivatalos feladatsort olvasd úgy, mintha idegen lenne:** ami itt így volt, ott lehet másképp. Mindig az ottani szöveg számít.
