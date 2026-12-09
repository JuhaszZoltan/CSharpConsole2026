# C# konzolos programozás

<!-- pdf-cover-begin -->
<!-- pdf-only
<div class="cover-school">
<p>Budapesti Műszaki Szakképzési Centrum<br><strong><a href="https://www.verebelyszki.hu/">Verebélÿ László Technikum</a></strong></p>
<p>Nógrád Vármegyei Szakképzési Centrum<br><strong><a href="https://szentgyorgyi-nmszc.hu/">Szent-Györgyi Albert Technikum</a></strong></p>
</div>
<p class="cover-title">C# konzolos programozás</p>
<p class="cover-sub">Jegyzet és feladatgyűjtemény az első programtól a szakmai vizsgáig · .NET 10</p>
-->

<div class="credits">

Összeállította: [Juhász Zoltán](https://www.linkedin.com/in/juhaszzoltan/)

A 14. fejezet, valamint az 1–8., a 11. és a 12. fejezet egyes feladatai (a fejezet elején, a **Forrás** sorban felsorolva) **Molnár Judit Zita** feladatai és gyűjtései alapján készültek.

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
- A fejezetek egymásra épülnek: alapok (01–07.) → adatok fájlból (08.) → lekérdezések, LINQ (09–13.) → objektumorientált programozás mélyebben (14–15.) → kivételkezelés és vizsgafelkészítés (16–17.).
- A feladatok hétköznapi helyzetekről szólnak, és **kevés bennük a matematika**. A hangsúly azon van, hogy a program jól működjön, és a kódja olvasható legyen.
- A programok a konzolra írnak és onnan olvasnak. Grafikus felületről (GUI) a Windows Forms feladatgyűjtemény szól; az erre a jegyzetre épül.
- Mintamegoldás nincs. A leírás, a minta kimenet és az **Ellenőrizd** táblázat együtt egyértelművé teszi, mikor jó a program.

**Elnevezés, tiszta kód.** A kódot elsősorban embereknek írjuk (Clean Code, „tiszta kód”, Robert C. Martin nyomán): beszédes, angol nevek (`price`, `studentCount`), sorszámozott vagy egybetűs név (`a1`, `szam2`, `x`) nincs. A nevek a [C# elnevezési konvenciókat](https://learn.microsoft.com/dotnet/csharp/fundamentals/coding-style/identifier-names) (naming conventions) követik: PascalCase az osztálynak, a metódusnak és a tulajdonságnak (property), camelCase a mezőnek (field) és a lokális változónak; a kód formája a [C# kódolási konvenciókat](https://learn.microsoft.com/dotnet/csharp/fundamentals/coding-style/coding-conventions) (coding conventions). A program által kiírt szöveg magyar. Két szokásos kivétel van a beszédes név alól: a ciklusváltozó (`i`), és a lambdakifejezés paramétere, amely a típus kezdőbetűje (`t` mint train); ezekről a maguk helyén lesz szó.

**Miért .NET 10?** A .NET 10 hosszú távú támogatású (LTS, long-term support) kiadás: 2025 novemberében jelent meg, és 2028 novemberéig kap biztonsági javításokat ([támogatási szabályzat](https://dotnet.microsoft.com/platform/support/policy/dotnet-core)). Minden évfolyam az indulásakor legfrissebb LTS-verzióval kezd, és azon marad a képzés végéig. Így a tananyag, a géptermi gépek és a vizsga ugyanarra a verzióra épül.

**Miért modern C# (C# 14)?** A Visual Studio mai sablonjai, a Microsoft Learn példái és a munkahelyi kódok ezt a stílust használják. A régi forma is lefut, de új kódban a modernt írjuk. Ebben a jegyzetben például: a program a `Program.cs` első sorában kezdődik, `Main` metódus és `class Program` keret nélkül (top-level statements); string interpoláció (`$"Név: {name}"`) összefűzés helyett; `TryParse` a hibás bemenetre leálló `Convert` helyett; `List<T>` a tömb és a külön darabszám-számláló helyett; gyűjteménykifejezés (`List<int> numbers = [];`); LINQ a kézzel írt ciklusok helyett ott, ahol a kérdés egy sorban megfogalmazható.

**Felkészítés a tesztelésre (xUnit).**

- Minden feladat végén az **Ellenőrizd** táblázat tesztesetek (test case) listája: mit csinálsz → mi az elvárt eredmény (expected result). Van köztük tipikus eset, határérték (boundary value) és hibás bemenet is. Ez kézi tesztelés, de a gondolkodás ugyanaz, mint egy egységtesztnél (unit test).
- A 07. fejezettől az adat saját osztályba kerül, a 14. fejezettől a számolás is: az osztály metódusa számol, a `Program.cs` csak bekér és kiír. Ami nem ír a konzolra és nem olvas róla, azt automatikusan tesztelni lehet.
- A szoftvertesztelés tananyagrészben ezekből a programokból indulunk ki: a diákok kézzel tesztelik egymás programjait, és a számoló osztályokhoz **xUnit**-tesztet írnak. Az xUnit benne van a Visual Studio sablonjai között (*xUnit Test Project*), a .NET-es projektekben az egyik legelterjedtebb tesztkeretrendszer (test framework), és a vizsgán is használható.

**Milyen ipari gyakorlatra készít fel?** A C# elnevezési és kódolási konvencióira és a tiszta kódra; támogatott (LTS) keretrendszer és mai nyelvi stílus használatára; tesztesetekben gondolkodásra, ami az egységtesztelés alapja; adatok feldolgozására lekérdezésekkel (a LINQ gondolkodásmódja az SQL-é is); és az adatcserére UTF-8 kódolású, fejléces CSV-fájlokkal.

<!-- pdf-page-break -->

## Fejezetek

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
| 13 | LINQ 5.: vizsgaszintű feladatsorok | tervezett |
| 14 | Osztályok mélyebben: egységbe zárás, statikus tagok | lektorálásra vár |
| 15 | Öröklődés, polimorfizmus, interfész | lektorálásra vár |
| 16 | Kivételkezelés és tesztelhető kód | tervezett |
| 17 | Vizsgafelkészítés | tervezett |
| Extra A | Konzolgrafika és játékok | tervezett |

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

A fejezetek végén **összefoglalás** áll egy rövid mintaprogrammal, utána **„Mit ír ki?”** kérdések (a kódot fejben kell lefuttatnod), egy **kapott program**, amelyet előbb megértened, aztán módosítanod kell, végül **gyakorló feladatok**.

### Jelölések

| Jelölés | Jelentés |
|---|---|
| `«valami»` a minta kimenetben | ezt **te** gépeled be a program futása közben; a `«` és a `»` jelet nem kell beírni |
| `...` a minta kimenetben | itt több sor is megjelenik, csak a jegyzet nem közli mindet |
| `…` a kódban | ide a saját kódod kerül |

### Adatfájlok és kapott programok

- Az adatfájlok a jegyzet `data` mappájában vannak. Ahol egy feladat fájlt olvas, a fájlt a **saját projekted** `data` mappájába kell másolnod; a 8.1 feladat lépésről lépésre megmutatja, hogyan.
- A fejezetvégi kapott programok a `given-programs` mappában vannak (`ch01-pizza.cs`, `ch02-pin.cs`, …). Új projektet készítesz, és a fájl tartalmát a `Program.cs` fájlba másolod.
- **Egy osztály, egy fájl.** A fő program a `Program.cs` fájlban van, minden osztály a saját fájljában (*Solution Explorer → jobb klikk a projekten → Add → Class…*; a fájl neve egyezzen az osztály nevével).

<!-- pdf-page-break -->

# 01 – Első programok C#-ban: projekt, kiírás, bekérés, típusok, számolás

| | |
|---|---|
| **Témakör** | Visual Studio, konzolos projekt, fordítás és futtatás, fordítási hiba; kiírás (`Console.WriteLine`, `Console.Write`) és bekérés (`Console.ReadLine`); változó és típus (`string`, `int`, `double`, `decimal`, `bool`); konstans; string interpoláció és formázott kiírás; egész osztás, maradék, típuskényszerítés, kerekítés; szám bekérése (`Parse`, `TryParse`) |
| **Előfeltétel** | nincs; jó, ha programoztál már valamilyen nyelven |
| **Törzsfeladatok** | 1.1, 1.2, 1.3, 1.4, 1.5, 1.6 |
| **Becsült idő** | kb. 8 tanóra |
| **Forrás** | az 1.3 és az 1.4 feladat, valamint az 1. és az 5–8. gyakorló feladat Molnár Judit Zita feladatai alapján készült |

Ebben a fejezetben megírod az első C# programjaidat. Sok minden ismerős lesz: kiírás, bekérés, változó, számolás. A C# néhány dologban mégis szigorúbb, mint amit eddig megszoktál: minden változónak típusa van, és a típus nem változik; a programot futás előtt a fordító ellenőrzi; és két egész szám hányadosa egész szám. A feladatok ezekre a különbségekre épülnek, ezért akkor is oldd meg őket, ha elsőre könnyűnek tűnnek.

**Olvasnivaló a fejezethez** (csharptutorial.hu, *Helló C#! Helló Világ!*): [Ismerkedés a Visual Studióval, első C# programunk](https://csharptutorial.hu/docs/hellovilag-hellocsharp/2-a-nyelv-alapjai/ismerkedes-a-visual-studio-val-elso-c-programunk/), [Első programunk futtatása](https://csharptutorial.hu/docs/hellovilag-hellocsharp/2-a-nyelv-alapjai/elso-programunk-futtatasa/), [Alap típusok a C# nyelvben](https://csharptutorial.hu/docs/hellovilag-hellocsharp/2-a-nyelv-alapjai/alap-tipusok-a-c-nyelvben/), [Operátorok](https://csharptutorial.hu/docs/hellovilag-hellocsharp/2-a-nyelv-alapjai/operatorok/), [A konzol programozása](https://csharptutorial.hu/docs/hellovilag-hellocsharp/3-alkalmazaskeszites-alapjai/a-konzol-programozasa/), [Adatok konvertálása](https://csharptutorial.hu/docs/hellovilag-hellocsharp/3-alkalmazaskeszites-alapjai/adatok-konvertalasa/), [String interpolation](https://csharptutorial.hu/docs/hellovilag-hellocsharp/3-alkalmazaskeszites-alapjai/string-interpolation/), [Egész szám aritmetika](https://csharptutorial.hu/docs/hellovilag-hellocsharp/3-alkalmazaskeszites-alapjai/egesz-szam-aritmetika/), [Matematika](https://csharptutorial.hu/docs/hellovilag-hellocsharp/3-alkalmazaskeszites-alapjai/matematika/).

**A minta kimenetekről.** A keretes blokk azt mutatja, ami a konzolon megjelenik. «Így» jelöljük, amit **te** gépelsz be. A kiírásnak nem kell betűre egyeznie, de a számoknak és a neveknek igen.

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
> 1. Visual Studio → *Create a new project* → **Console App** (C#). A *Console App (.NET Framework)* nevű sablon a régi keretrendszeré, azt ne válaszd.
> 2. *Configure your new project*: a **Project name** legyen beszédes; a dátumos-sorszámos formát az órán megbeszélt módon használd (például `CLI26120901`). A *Location* az a mappa, ahol a projektjeidet tartod.
> 3. *Additional information*: a **Framework** legyen **.NET 10.0 (Long Term Support)**. A listában újabb verzió is lehet (például .NET 11.0), de a jegyzet a .NET 10-et használja. Ha a lapon van *Do not use top-level statements* jelölőnégyzet, maradjon üresen.
> 4. *Create*.
>
> A Visual Studio a projekt köré egy **megoldást** (solution) is készít. Egy megoldásban több projekt is lehet; most egy van. A Solution Explorer ablakban látod a projekt fájljait; a programod a `Program.cs` fájlban van.
>
> Bővebben: [Ismerkedés a Visual Studióval, első C# programunk](https://csharptutorial.hu/docs/hellovilag-hellocsharp/2-a-nyelv-alapjai/ismerkedes-a-visual-studio-val-elso-c-programunk/), [Oktatóanyag: konzolalkalmazás készítése](https://learn.microsoft.com/visualstudio/get-started/csharp/tutorial-console)

> **Új elem: a program szerkezete**
>
> Az új projekt `Program.cs` fájlja ennyi:
>
> ```csharp
> // See https://aka.ms/new-console-template for more information
> Console.WriteLine("Hello, World!");
> ```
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
> - A konzolablak a program végén nyitva marad, amíg le nem nyomsz egy billentyűt. A Ctrl+F5 hibakeresés (debugging) nélkül indít; a hibakeresésről a 02. fejezetben lesz szó.
> - **Fordítási hiba** (compile error): a hibás részt piros hullámos vonal húzza alá, és az **Error List** ablakban (*View → Error List*) megjelenik a hiba kódja (például `CS1002`), leírása és sora. A sorra duplán kattintva a Visual Studio odaugrik. Mindig az **első** hibával kezdd: egyetlen elírás több hibaüzenetet is okozhat.
>
> Bővebben: [Első programunk futtatása](https://csharptutorial.hu/docs/hellovilag-hellocsharp/2-a-nyelv-alapjai/elso-programunk-futtatasa/)

**Működés:**

1. Hozd létre a projektet a fenti lépésekkel.
2. A sablon sorai helyett írd meg a saját programodat: az első sor egy megjegyzés legyen (`// Az első programom`), utána három `Console.WriteLine` jöjjön a minta kimenet szerint. A harmadik sor egy szám, idézőjel nélkül.
3. Futtasd a programot.
4. Próbáld ki egyenként az Ellenőrizd táblázat hibáit: rontsd el a kódot, olvasd el az Error List üzenetét, aztán javítsd vissza.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Futtatás | három sor, az utolsó `2026` |
| Az első `Console.WriteLine` sor végéről elhagyod a `;` jelet | `CS1002: ; expected`; a program nem indul el |
| `Console.Writeline` (kis `l` betűvel) | `CS0117: 'Console' does not contain a definition for 'Writeline'` |
| `console.WriteLine` (kis `c` betűvel) | `CS0103: The name 'console' does not exist in the current context` |
| Elhagyod a szöveg záró idézőjelét | egyszerre három hiba: `CS1010: Newline in constant`, `CS1026: ) expected` és `CS1002: ; expected`; mindhármat ugyanaz az elírás okozza |
| `Console.WriteLine(2026);` helyett `Console.WriteLine("2026");` | a kimenet ugyanaz; az egyik szám, a másik szöveg (a különbség az 1.3 feladatban számít) |

**Továbbfejlesztési lehetőségek:**

- Írd ki a nevedet egy keretben: a keret felső és alsó sora `+----------+`, a nevedet `|` jelek fogják közre.
- Mi a kimenete a `Console.WriteLine(7 + 3);` és a `Console.WriteLine("7 + 3");` utasításnak? Előbb tippelj, aztán próbáld ki.
- Írd át a három `WriteLine` utasítást `Console.Write` utasításra. Mi változik?

---

## 1.2 Névjegy

**Cél:** a program bekéri a neved, az osztályod és a kedvenc tantárgyad, kiír belőlük egy keretes névjegyet, végül köszön, és megmondja, hány karakterből áll a neved.

**Minta kimenet:**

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
> - A `#nullable disable` sor a fájl **első** sora. Nélküle a fordító figyelmeztet (warning, zöld hullámos vonal), mert a `ReadLine()` elvileg „semmit” (`null`) is visszaadhat. A figyelmeztetés nem hiba, a program lefut, de a jegyzet programjai ezzel a sorral kezdődnek, hogy a fontos üzenetek ne vesszenek el a sok figyelmeztetés között.
>
> Bővebben: [Console.ReadLine](https://learn.microsoft.com/dotnet/api/system.console.readline), [String interpoláció](https://learn.microsoft.com/dotnet/csharp/language-reference/tokens/interpolated), [A konzol programozása](https://csharptutorial.hu/docs/hellovilag-hellocsharp/3-alkalmazaskeszites-alapjai/a-konzol-programozasa/)

> **Új elem: a szöveg hossza**
>
> A `name.Length` a szöveg karaktereinek száma. A szóköz is karakter: a `"Kiss Dorka"` hossza 10.

**Működés:**

1. Az első sor: `#nullable disable`.
2. Kérd be a három adatot három változóba: `name`, `className`, `subject`. Mindegyik `string`.
3. Írj ki egy üres sort: `Console.WriteLine();`.
4. Írd ki a keretet és a két adatsort interpolációval.
5. Az utolsó sorban köszönj, és írd ki a név hosszát.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Kiss Dorka, 11.B, informatika | a minta kimenet; a név 10 karakter, mert a szóköz is számít |
| A névnél csak Entert nyomsz | a névjegyben a név helye üres, és `A neved 0 karakter hosszú.` |
| A kérdésnél `Console.Write` helyett `Console.WriteLine` áll | a válasz a kérdés alatti sorba kerül |
| Elhagyod a `$` jelet: `"Szia, {name}!"` | szó szerint `Szia, {name}!` jelenik meg |
| Kitörlöd a `#nullable disable` sort | figyelmeztetés: `CS8600: Converting null literal or possible null value to non-nullable type.`; a program ettől még lefut. Írd vissza a sort |

**Továbbfejlesztési lehetőségek:**

- Kérd be a születési éved is, és írd ki a névjegyen.
- A keret olyan széles legyen, mint a leghosszabb sor. Egy adott jelből adott hosszú szöveget így kapsz: `new string('-', 20)`.
- Írd ki a nevet csupa nagybetűvel is: `name.ToUpper()`.

---

## 1.3 Pénzváltó

**Cél:** nyáron Ausztriába mész táborba. A program bekéri, hány eurót váltasz, és mennyi az árfolyam, majd kiírja, mennyi ez forintban, mennyi a 0,3%-os kezelési költség, és összesen mennyit kell fizetned.

**Minta kimenet:**

```text
Hány eurót váltasz? «120»
Árfolyam (Ft/euró): «392,5»
120 euró = 47100,0 forint
Kezelési költség: 141,3000 forint
Összesen fizetendő: 47241,3000 forint
```

A sok tizedesjegy furcsa, de ez is a feladat része: a következő feladatban rendbe teszed.

> **Új elem: számtípusok**
>
> | Típus | Mire való? | Példa |
> |---|---|---|
> | `int` | egész szám (kb. ±2,1 milliárdig) | `int euros = 120;` |
> | `double` | tört szám: mérés, számolás | `double height = 1.72;` |
> | `decimal` | pénz: pontos tizedes tört | `decimal rate = 392.5m;` |
> | `string` | szöveg | `string name = "Dorka";` |
>
> - A **kódban** a tizedesjel mindig pont (`1.72`), akármilyen nyelvű a gép. A `decimal` szám végére `m` betű kerül.
> - Miért kell pénzre külön típus? A `double` kettes számrendszerben tárolja a számot, és a 0,1 így nem írható le pontosan: a `0.1 + 0.2` eredménye `0,30000000000000004`. A `decimal` tízes számrendszerben számol: a `0.1m + 0.2m` pontosan `0,3`.
> - `int` és `decimal` együtt `decimal`, `int` és `double` együtt `double` eredményt ad. A `decimal` és a `double` nem keverhető: a fordító hibát jelez (`CS0019`).
> - A `const` kulcsszóval **konstanst** (constant) hozol létre: olyan értéket, amely a program futása alatt nem változik. A neve PascalCase: `const decimal FeeRate = 0.003m;`. Ha a kezelési költség változik, egyetlen helyen kell átírnod.
>
> Bővebben: [Beépített numerikus típusok](https://learn.microsoft.com/dotnet/csharp/language-reference/builtin-types/floating-point-numeric-types), [Alap típusok a C# nyelvben](https://csharptutorial.hu/docs/hellovilag-hellocsharp/2-a-nyelv-alapjai/alap-tipusok-a-c-nyelvben/)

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
4. Írd ki a három eredményt a minta szerint.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| 120 euró, 392,5 Ft/euró | `47100,0`, `141,3000` és `47241,3000` forint |
| 0 euró | minden összeg 0 (`0,0` és `0,0000`) |
| Az árfolyamot ponttal írod be: `392.5` | a program leáll: `FormatException: The input string '392.5' was not in a correct format.` |
| Az euróhoz tört számot írsz: `120,5` | a program leáll (`FormatException`): az `int` egész számot vár |
| Az árfolyam változója `decimal` helyett `double` | fordítási hiba: `CS0266: Cannot implicitly convert type 'double' to 'decimal'` |

**Továbbfejlesztési lehetőségek:**

- Számolj fordított irányba is: hány euró jár egy forintösszegért?
- Kérd be a kezelési költség mértékét is százalékban.
- Hány eurót kapsz 50 000 forintért, ha a kezelési költséget is ebből kell kifizetned?

---

## 1.4 Zöldséges nyugta

**Cél:** a piaci standon paradicsomot, paprikát és tojást árulnak. Az egységárak a programban állnak. A program bekéri a vásárolt mennyiségeket, és táblázatos nyugtát ír ki tételenként és összesen.

**Minta kimenet:**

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

```text
Hány éves vagy? «tizenhat»
Ezt nem tudom egész számként értelmezni: tizenhat
```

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
3. A hibaüzenetben szerepeljen, amit a felhasználó beírt.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| 16 | `Jövőre 17 éves leszel.` |
| `tizenhat` | hibaüzenet, és a program rendben véget ér |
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

```text
Táv (km): «42.5»
Átlagsebesség (km/h): «17»
Hányan mentek? «4»
Hibás adat: a táv és a sebesség szám, a létszám egész szám legyen.
```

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
3. Egyetlen `if` feltételben alakítsd át mindhármat `TryParse` segítségével (a táv és a sebesség `double`, a létszám `int`). Ha bármelyik hibás, az `else` ágban írj hibaüzenetet.
4. A menetidő órában: táv / sebesség. Váltsd át percre, kerekítsd egészre, és bontsd órára és percre egész osztással és maradékkal.
5. A víz: létszám × 0,5 × menetidő órában, egy tizedesjegyre kiírva. A kulacsok száma felfelé kerekítve.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| 42,5 km, 17 km/h, 4 fő | 2 óra 30 perc, 5,0 liter, 7 kulacs |
| 30 km, 20 km/h, 4 fő | 1 óra 30 perc, 3,0 liter, pontosan 4 kulacs (határeset: nem 5) |
| 25 km, 15 km/h, 2 fő | 1 óra 40 perc, 1,7 liter, 3 kulacs |
| A távot ponttal írod: `42.5` | hibaüzenet: magyar beállítású gépen a pont nem tizedesjel |
| A létszám `négy` | hibaüzenet |
| Sebesség 0 | értelmetlen eredmény (például `Víz összesen: ∞ liter`): a `double` nullával osztva végtelen. Ezt a 02. fejezetben elágazással kiszűröd |

**Továbbfejlesztési lehetőségek:**

- Minden teljes órányi kerekezés után 15 perc pihenő jár. Írd ki a teljes időt a pihenőkkel együtt.
- Kérd be a kulacs méretét is.
- Számold ki, hány kalóriát égetnek el összesen, ha egy ember óránként átlagosan 450 kalóriát használ el.

---

## Összefoglalás

- Új projekt: *Console App*, **.NET 10.0**. A program a `Program.cs` első sorától fut. Az első sor: `#nullable disable`.
- Futtatás előtt a fordító ellenőrzi a programot; fordítási hibánál nem indul el. Az Error List első hibájával kezdd.
- Kiírás: `Console.WriteLine` (új sort kezd), `Console.Write` (nem kezd új sort). Bekérés: `Console.ReadLine()`, amely mindig szöveget ad.
- Minden változónak típusa van, és az nem változik: `string`, `int`, `double`, `decimal` (pénz), `bool`. A kódban a tizedesjel pont, a `decimal` szám végén `m` áll. A konstans (`const`) nem változik, a neve PascalCase.
- Interpoláció: `$"…{x}…"`; formázás: `{x:F2}`, `{x:N0}`, igazítás: `{x,10}`, `{x,-10}`.
- Két egész hányadosa egész (`7 / 2` → `3`), a maradék `%`. Tört osztás: `(double)a / b`. Felfelé kerekítés: `(int)Math.Ceiling(…)`. A `Math.Round` ,5-nél a páros felé kerekít.
- Szöveg számmá: `int.Parse` (hibás bemenetnél leáll), `int.TryParse(text, out int n)` (nem áll le, `true` vagy `false`). A felhasználó magyar beállítású gépen tizedesvesszőt gépel.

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
    Console.WriteLine($"{name}: {count} jegy, {total:N0} Ft");
    Console.WriteLine($"Teli sor: {fullRows}, és még {extraSeats} szék");
    Console.WriteLine($"Összesen {rows} sorba kerültök.");
}
else
{
    Console.WriteLine($"Ez nem egész szám: {countText}");
}
```

A program kimenete `Kiss Dorka` és `27` bemenetre: `Kiss Dorka: 27 jegy, 67 230 Ft`, `Teli sor: 2, és még 3 szék`, `Összesen 3 sorba kerültök.`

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
4. Hibás bemenetre a program ne álljon le, hanem írjon hibaüzenetet (`TryParse`).

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Az eredeti program, 26 fő, 3 szelet | 78 szelet, 9 pizza, `39600 Ft`, fejenként `1523,0769230769230769230769231 Ft` |
| A módosított program, 26 fő, 3 szelet | 10 pizza, 2 szelet marad, `43 890 Ft`, fejenként `1 689 Ft` |
| 5 fő, 3 szelet | 2 pizza, 1 szelet marad, `9 570 Ft`, fejenként `1 914 Ft` |
| 24 fő, 2 szelet | pontosan 6 pizza, 0 szelet marad (határeset), `26 730 Ft`, fejenként `1 114 Ft` |
| A létszám `öt` | hibaüzenet |

## Gyakorló feladatok

1. **Postacím.** Kérd be az irányítószámot, a település nevét, a közterület nevét és jellegét (utca, tér, út), valamint a házszámot, és írd ki a címet egy sorban: `1234 Mintaváros, Fő utca 1.`
2. **Szobafestés.** Kérd be a szoba két oldalának hosszát és a falak magasságát méterben. Egy liter festék 8 m² falra elég, két rétegben festesz, a festék 2,5 literes dobozban kapható. Hány doboz kell? (Az ajtót és az ablakot ne vond le.) Például 4 × 3,5 m-es, 2,7 m magas szobához 5 doboz.
3. **Mértékegységek.** Kérj be egy sebességet km/h-ban, és írd ki m/s-ban két tizedesjegyre (osztás 3,6-tal; 50 km/h → 13,89 m/s). Kérj be egy hőmérsékletet Celsius-fokban, és írd ki Fahrenheitben (`C × 9 / 5 + 32`) és kelvinben (`C + 273,15`) egy tizedesjegyre. Mi a különbség, ha a Fahrenheit-értéket formázás nélkül írod ki?
4. **Kölcsönbringa.** A városi kölcsönbringa díja minden megkezdett fél óra után 450 Ft. Kérd be, hány percig bicikliztél, és írd ki a díjat. (65 perc → 3 fél óra → 1 350 Ft; 60 perc → 900 Ft.)
5. **Hordó és kancsó.** Kérd be egy hordó és egy kancsó térfogatát egész literben. Hány teli kancsó mérhető ki a hordóból, és mennyi víz marad benne? Mennyi a két térfogat hányadosa két tizedesjegyre? (180 és 7 liter: 25 kancsó, 5 liter marad, a hányados 25,71.)
6. **Bankjegyautomata.** Az automatából legfeljebb 300 000 forint vehető fel 10 000, 5 000 és 1 000 forintos címletekben. Kérj be egy ezerrel osztható összeget, és írd ki, melyik címletből hány darab kell, ha a lehető legkevesebb bankjegyet akarjuk kiadni. (287 000 Ft: 28 db 10 000-es, 1 db 5 000-es, 2 db 1 000-es.)
7. **Üzemidő.** Kérd be egy gép üzemidejét másodpercben, és írd ki nap, óra, perc, másodperc formában. (200 000 másodperc: 2 nap 7 óra 33 perc 20 másodperc.)
8. **Utazási költségtérítés.** Kérd be a megtett utat km-ben, az autó fogyasztását literben 100 km-en és az üzemanyag literenkénti árát; mindhárom lehet tört szám. Az üzemanyagköltség: út × fogyasztás × ár / 100. A térítés 100 km-ig az üzemanyagköltség, ennél hosszabb útnál ehhez hozzájön a megtett út 25-szöröse forintban (`if (distance > 100)`). Írd ki címmel, rendezett formában. (230 km, 6,8 l, 612,9 Ft/l: 15 336 Ft.)
9. **Zsebpénz.** Kérd be a heti zsebpénzt és egy kinézett fülhallgató árát. Hány hét alatt gyűlik össze az ára, és mennyi pénz marad utána? (Heti 3500 Ft, 24 990 Ft-os fülhallgató: 8 hét, 3 010 Ft marad.)
10. **Recept.** Egy palacsintarecept 4 főre szól: 300 g liszt, 0,5 l tej, 2 tojás. Kérd be a létszámot, és írd ki, mennyi kell az egyes hozzávalókból. A tojások számát kerekítsd felfelé. (6 főre: 450 g liszt, 0,75 l tej, 3 tojás.)

> **Vizsgaszemmel.** Ez a fejezet minden későbbi feladat alapja: a vizsgán ezek a lépések már gondolkodás nélkül kell, hogy menjenek.
>
> - **Kiírás minta szerint:** a vizsgafeladatok jellemzően megadják, milyen formában kell kiírni az eredményt (szöveg, mértékegység, tizedesjegyek száma). Tartsd be pontosan; erre való az interpoláció és a formázás (`F2`, `N0`).
> - **Bekérés:** a konzolos részben jellemzően van olyan részfeladat, amely egy adatot kér be a felhasználótól (például egy nevet vagy egy számot), és arra válaszol. A bekért adat szöveg: ha szám kell, alakítsd át.
> - **Egész osztás:** a hibás átlag leggyakoribb oka. Ha tört eredményt vársz, legalább az egyik oldal legyen `double`.
> - **Fordítási hiba:** a vizsgán senki nem mondja meg, mi a baj. Olvasd el az Error List első sorát, és azzal kezdd.

<!-- pdf-page-break -->

# 02 – Elágazások és ciklusok; hibakeresés lépésenként

| | |
|---|---|
| **Témakör** | elágazás (`if`, `else if`, `else`); összehasonlító és logikai operátorok (`&&`, `\|\|`, `!`); `switch` kifejezés és utasítás, relációs minta; feltételes operátor (`?:`); számlálós ciklus (`for`), elöl- és hátultesztelő ciklus (`while`, `do`–`while`); bemenet ellenőrzése ciklusban; véletlenszám (`Random.Shared`); egymásba ágyazott ciklusok; hibakeresés töréspontokkal |
| **Előfeltétel** | 01. fejezet: változók és típusok, `TryParse`, formázott kiírás |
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

```text
Pontszám (0–100): «101»
A pontszám 0 és 100 között legyen.
```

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
2. Ha nem egész szám, vagy nem 0 és 100 közötti, írj hibaüzenetet (`if`, `else if`).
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
| 101 és −1 | `A pontszám 0 és 100 között legyen.` |
| `hetven` | `Ez nem egész szám: hetven` |
| A relációs mintákat növekvő sorrendbe írod (`>= 43` először) | fordítási hiba: `CS8510: The pattern is unreachable`. A `>= 58` sorhoz sosem jutna el a program, mert minden ilyen pontszámot már a `>= 43` sor elvisz |

**Továbbfejlesztési lehetőségek:**

- Írd meg a jegy kiszámítását `if`–`else if` lánccal is, és hasonlítsd össze a kettőt.
- Írd ki azt is, hány pont hiányzott a következő jegyhez (jelesnél ne írj ki semmit).
- A ponthatárok legyenek konstansok.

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
> A ciklusváltozó (`i`) csak a cikluson belül létezik. Ha a ciklus után kiírnád, fordítási hiba: `CS0103: The name 'i' does not exist in the current context`.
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
> A gyűjtőváltozót (`total`) és a számlálót (`longRuns`) a ciklus **előtt** hozod létre. Ha a ciklusmagba tennéd, minden körben újra nulláról indulna.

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
| A `double total = 0;` sort a ciklusba teszed | fordítási hiba a ciklus utáni kiírásnál (`CS0103`): a `total` csak a cikluson belül létezik |

**Továbbfejlesztési lehetőségek:**

- Írd ki a leghosszabb edzést is (szélsőérték: a 06. fejezet témája, de már most megoldható).
- Az edzések számánál és a távnál is kezeld a hibás bemenetet (2.4).
- Írj visszaszámlálót: egy bekért számtól 1-ig írja ki a számokat, a végén `Rajt!`.

---

## 2.4 Eszközkölcsönzés

**Cél:** egy sportbolt napi 3500 forintért kölcsönöz hótalpat. A program bekéri, hány napra (1–14) és hány darabot (1–5) kérsz, és kiírja a díjat. Hibás bemenetnél nem áll le, és nem is lép tovább: addig kérdez újra, amíg jó választ nem kap.

**Minta kimenet:**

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
> - A `days` és a `valid` a ciklus **előtt** jön létre, mert a ciklus után is használod őket. Ezért az `out days` előtt nincs `int`.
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
2. Kérd be a napok számát `do`–`while` ciklussal; hibás válasznál írj hibaüzenetet.
3. Kérd be a darabszámot `while` ciklussal.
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
4. Hibás bemenetnél írj hibaüzenetet; ez nem számít tippnek.
5. Jó formájú tippnél növeld a számlálót, és írd ki, nagyobb vagy kisebb a gondolt szám.
6. A ciklus után írd ki a gondolt számot és a tippek számát.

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

**Cél:** a program kiírja a 10 × 10-es szorzótáblát rendezett oszlopokban.

**Minta kimenet:**

```text
   1   2   3   4   5   6   7   8   9  10
   2   4   6   8  10  12  14  16  18  20
   3   6   9  12  15  18  21  24  27  30
...
  10  20  30  40  50  60  70  80  90 100
```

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

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Futtatás | 10 sor, minden sorban 10 szám; az utolsó szám `100`, a jobb oldali oszlop egy vonalban |
| A `{row * column,4}` helyett `{row * column}` | a számok összefolynak (`12345678910`) |
| A `Console.WriteLine();` a belső ciklusba kerül | minden szám külön sorba kerül (100 sor) |
| A `Size` értéke 5 | 5 × 5-ös tábla, az utolsó szám 25 |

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
> | **Töréspont** (breakpoint) egy sorra | kattints a sor melletti szürke sávra, vagy állj a sorra, és nyomd meg az F9-et. Piros pötty jelenik meg. |
> | Indítás hibakereséssel | F5. A program a töréspontnál **megáll**; a sárga nyíl azt a sort mutatja, amely **következik**, még nem futott le. |
> | Egy sor végrehajtása | F10 (*Step Over*) |
> | Belépés a sorban hívott saját metódusba | F11 (*Step Into*); az 5. fejezettől lesz rá szükség |
> | Futás a következő töréspontig | F5 (*Continue*) |
> | Leállítás | Shift+F5 (*Stop Debugging*) |
>
> Megálláskor a változók értékét így látod:
>
> - Vidd az egeret a kódban egy változó fölé: kis ablakban megjelenik az értéke.
> - **Locals** ablak (*Debug → Windows → Locals*): az összes éppen létező változó, az értékükkel. A megváltozott érték pirossal jelenik meg.
> - **Watch** ablak (*Debug → Windows → Watch → Watch 1*): ide te írsz be változót vagy kifejezést, például `sum / GradeCount`, és a program minden lépés után kiszámolja.
>
> Bővebben: [Hibakeresés kezdőknek](https://learn.microsoft.com/visualstudio/debugger/debugging-absolute-beginners), [Töréspontok](https://learn.microsoft.com/visualstudio/debugger/using-breakpoints)

**Működés:**

1. Készíts új projektet, másold be a programot, és futtasd le a fenti jegyekkel. Nézd meg: hány jegyet kér, és mennyi az átlag?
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

---

## 2.8 Alapműveletek gyakorlása

**Cél:** fejszámolást gyakoroltató program. Menüből választhatod ki a műveletet; a program tíz feladatot ad véletlen számokkal, minden válaszról megmondja (színesen), hogy helyes-e, a végén pedig értékel. Ez a fejezet záró feladata.

A számok: összeadásnál 1 és 50 között; kivonásnál szintén, de az eredmény nem lehet negatív; szorzásnál 2 és 10 között; osztásnál az osztó 2 és 10 között van, az osztandó legfeljebb 100, és az eredmény mindig egész. Az értékelés: 10 jó válasz kitűnő, 9 nagyon jó, 8 jó, 7 közepes, 6 fejlődőképes, 6-nál kevesebb: „Neked készült ez a program!”.

**Minta kimenet** (a számok minden futásban mások):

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

A `helyes` zöld, a `helytelen` piros színnel jelenik meg.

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
> A `switch` kifejezés (2.1) egy **értéket** ad. Ha esetenként több utasítást kell végrehajtani, a `switch` **utasítás** (switch statement) kell. Minden `case` ága `break`-kel zárul. Ha egyik ág sem illeszkedik, és van `default:` ág, az fut le.
>
> Bővebben: [switch utasítás](https://learn.microsoft.com/dotnet/csharp/language-reference/statements/selection-statements#the-switch-statement)

> **Új elem: színes kiírás**
>
> ```csharp
> Console.ForegroundColor = ConsoleColor.Green;
> Console.WriteLine("    helyes");
> Console.ResetColor();
> ```
>
> A beállított szín a következő kiírásokra érvényes, amíg vissza nem állítod (`ResetColor`). A háttérszín: `Console.BackgroundColor`.
>
> Bővebben: [Console.ForegroundColor](https://learn.microsoft.com/dotnet/api/system.console.foregroundcolor)

**Működés:**

1. Konstans: a feladatok száma (10).
2. Írd ki a menüt, és kérd be a választást szövegként. Ha nem `1`, `2`, `3` vagy `4`, a program búcsúzzon el, és lépjen ki.
3. Ciklus tízszer: a `switch` utasítás a választás szerint előállítja a két számot, a műveleti jelet és a helyes eredményt.
   - Kivonásnál a második szám legfeljebb akkora, mint az első: `b = Random.Shared.Next(1, a + 1);`.
   - Osztásnál előbb az osztót és az eredményt sorsold ki, az osztandó a kettő szorzata.
4. Írd ki a feladatot sorszámmal, és kérd be a választ. Ha a válasz egész szám, és egyezik az eredménnyel, zölden írd ki, hogy helyes, és növeld a számlálót; egyébként pirossal, hogy helytelen, a jó válasszal együtt.
5. A ciklus után írd ki az eredményt és az értékelést (`switch` kifejezés).

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Menüpontnak `5`, `0` vagy `x` | `Nincs ilyen menüpont. Viszlát!`, és a program véget ér |
| Mind a tíz válasz jó | `Eredmény: 10/10, kitűnő` |
| Egy válasz helyett `hetven` | a program nem áll le; helytelen, `9/10, nagyon jó` |
| Két válasznál csak Enter | `8/10, jó` |
| Kivonás, többször lefuttatva | az eredmény soha nem negatív (lehet 0) |
| Osztás, többször lefuttatva | az osztandó legfeljebb 100, az eredmény mindig egész |
| Egy válasz után nincs `ResetColor()` | a következő feladat szövege is színes marad |

**Továbbfejlesztési lehetőségek:**

- A menü a feladatsor után jelenjen meg újra, és egy `0. Kilépés` menüpont zárja a programot.
- Legyen egy `5. Vegyes` menüpont, amely feladatonként véletlenszerűen választ műveletet.
- Mérd az időt: a feladatsor elején `DateTime start = DateTime.Now;`, a végén írd ki, hány másodperc telt el (`(DateTime.Now - start).TotalSeconds`).

---

## Összefoglalás

- Elágazás: `if`, `else if`, `else`; legfeljebb egy ág fut le. Összehasonlítás: `==`, `!=`, `<`, `<=`, `>`, `>=`; logikai műveletek: `&&`, `||`, `!` (rövidzárasak).
- `switch` kifejezés: egy értékből másik érték; relációs minta (`>= 88 => 5`), `_` minden másra; az első illeszkedő sor nyer. `switch` utasítás: esetenként több utasítás, `case … break;`.
- Feltételes operátor: `feltétel ? ha igaz : ha hamis`.
- `for`: kezdés; feltétel; léptetés. A ciklusváltozó csak a ciklusban létezik. Gyűjtőváltozó és számláló a ciklus előtt.
- `while`: a feltétel a kör előtt; `do`–`while`: a kör után, a mag legalább egyszer lefut. Bemenet ellenőrzése: `do`–`while` és `TryParse`.
- Véletlenszám: `Random.Shared.Next(min, max)`, a `max` nem jár bele. Teszteléshez rögzített érték.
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

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Az eredeti program, négy rossz PIN | négyszer kérdez; az utolsó üzenet `Még -1 próbálkozás.` |
| A módosított program, három rossz PIN | háromszor kérdez, a harmadik után csak `Hibás PIN-kód, csak a 112 hívható!` |
| `1111`, `4321` | `A telefon feloldva (2. próbálkozásra).` |
| `1111`, `2222`, `4321` | feloldva a 3. próbálkozásra: az utolsó lehetőség is érvényes |
| `123`, `1111`, `2222` | az első után `A PIN-kód 4 számjegyből áll.`; a harmadik után a záró üzenet |

## Gyakorló feladatok

1. **Bekérés ellenőrzéssel.** Írj egy-egy `do`–`while` ciklust, amely addig kér, amíg (a) 10 és 50 közötti; (b) háromjegyű pozitív; (c) páros; (d) 3-mal és 5-tel is osztható; (e) 5-tel vagy 7-tel osztható egész számot nem kap.
2. **Napok és hónapok.** Kérd be egy nap sorszámát (1–7), és írd ki a nevét (hétfő, …, vasárnap); kérd be egy hónap sorszámát (1–12), és írd ki a nevét. Más számra `Hibás adat` legyen a válasz (`switch` kifejezés, `_`).
3. **Településtípus.** Kérd be egy település nevét és lélekszámát. Írd ki a típusát: 5000 alatt község, 20 000 alatt kisváros, 100 000 alatt középváros, 1 000 000 alatt nagyváros, egyébként metropolisz. 0 vagy negatív lélekszámra `Hibás adat`.
4. **Számológép.** Kérj be két számot és egy műveleti jelet (`+`, `-`, `*`, `/`), és írd ki az eredményt (`switch` kifejezés a műveleti jelre). Nullával osztásnál és ismeretlen műveleti jelnél hibaüzenet jelenjen meg.
5. **Vásárlás.** Kérd be egy termék egységárát, a kívánt darabszámot és azt, mennyi pénzed van. Ha elég, írd ki, mennyi marad; ha nem, írd ki, hány darabra elég a pénzed.
6. **Apa és fia.** Kérj be két életkort 10 és 90 között (hibás bemenetnél újra). Nem tudni, melyik az apáé: a nagyobb. Írd ki, hány éves volt az apa, amikor a fia született; ha 18-nál fiatalabb vagy 50-nél idősebb, írd mellé: `bár ez nehezen hihető`.
7. **Páros számok.** Kérj be egy pozitív `a` számot, majd egy `b` számot, amely legalább 10-zel nagyobb `a`-nál (mindkettőt ellenőrzéssel). Írd ki az `[a; b]` intervallum páros számait egy sorba.
8. **Kockadobások.** Dobj 600-szor egy kockával (`Random.Shared.Next(1, 7)`), és írd ki, hányszor jött ki a hatos, és hányszor páros szám. Futtasd többször: mennyire térnek el az eredmények a várhatótól (100 és 300)?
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
> - **Hibakeresés:** ha a program rossz eredményt ad, ne találgass és ne írj át mindent: tegyél töréspontot, lépkedj, és nézd meg a változókat. Ez a leggyorsabb út a hibához.
> - **Végtelen ciklus:** ha a program „lefagy”, a ciklus feltétele sosem lesz hamis. Shift+F5 leállítja; utána nézd meg, mi változik a ciklusmagban.

<!-- pdf-page-break -->

# 03 – Tömb, lista, érték- és referenciatípus

| | |
|---|---|
| **Témakör** | tömb (`int[]`, `string[]`), indexelés, `Length`, `foreach`; `Array.Sort`; lista (`List<T>`): `Add`, `Insert`, `Remove`, `Count`, `Contains`, `IndexOf`, `Sort`; `string.Join`; kétdimenziós tömb (`bool[,]`, `GetLength`); érték- és referenciatípus; párhuzamos listák |
| **Előfeltétel** | 02. fejezet: elágazás, `for`, `do`–`while`, bekérés ellenőrzéssel |
| **Törzsfeladatok** | 3.1, 3.2, 3.3, 3.5, 3.6 |
| **Becsült idő** | kb. 8 tanóra |
| **Forrás** | a 3.1, 3.2, 3.3, 3.6 és 3.7 feladat, valamint az 1–5. gyakorló feladat Molnár Judit Zita feladatai alapján készült |

Eddig minden adatnak saját változója volt. Ha öt ember magasságát kell eltárolni, öt változó még elmegy, de ötszáznál már nem. Ebben a fejezetben egy névvel sok adatot tárolsz: **tömbben** (array), ha előre tudod, hány adat lesz, és **listában** (list), ha nem. A fejezet közepén kiderül egy fontos dolog is: a tömb és a lista másképp viselkedik értékadáskor, mint egy szám.

**Olvasnivaló a fejezethez** (csharptutorial.hu, *Helló C#! Helló Világ!*): [Lista](https://csharptutorial.hu/docs/hellovilag-hellocsharp/6-adatstrukturak/lista/), [Alap típusok a C# nyelvben](https://csharptutorial.hu/docs/hellovilag-hellocsharp/2-a-nyelv-alapjai/alap-tipusok-a-c-nyelvben/).

---

## 3.1 Magasságok

**Cél:** öt diák neve a programban van. A program bekéri a magasságukat, kiírja a neveket és a magasságokat táblázatosan, az átlagmagasságot, végül a neveket névsorban.

**Minta kimenet:**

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
4. Írd ki az átlagot egy tizedesjegyre (vigyázz az egész osztásra).
5. Rendezd a neveket, és `foreach` ciklussal írd ki őket egy sorban.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A minta kimenet magasságai | átlag 171,2 cm; névsorban Antal Máté az első |
| A második ciklus feltétele `i <= names.Length` | a táblázat után leáll: `IndexOutOfRangeException` |
| A rendezés után kiírod a táblázatot még egyszer | a nevek névsorban állnak, a magasságok a régi helyükön: a táblázat **hamis** (Antal Máté 168 cm) |
| Az átlagnál `sum / heights.Length` | `171,0`: egész osztás |

Az utolsó előtti sor tanulsága: két, egymáshoz index alapján tartozó tömb (párhuzamos tömbök) könnyen szétcsúszik. A 07. fejezetben a nevet és a magasságot egy objektumba tesszük, és ez a hiba eltűnik.

**Továbbfejlesztési lehetőségek:**

- Írd ki, ki a legmagasabb, és hány centi.
- Írd ki a táblázatot magasság szerint növekvő sorrendben úgy, hogy a nevek is velük mozogjanak: `Array.Sort(heights, names);` (a második tömböt az első szerint rendezi).
- Hány diák magasabb az átlagnál?

---

## 3.2 Névsor

**Cél:** a program legfeljebb 10 nevet kér be; üres sorra (Enter) előbb is abbahagyja. A végén névsorba rendezve, sorszámozva kiírja a neveket, és megmondja, ki az első és az utolsó.

**Minta kimenet:**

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
3. Rendezd a listát, és írd ki sorszámozva.
4. Ha van név, írd ki az elsőt és az utolsót.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A minta kimenet nevei | 4 név névsorban; első Antal Máté, utolsó Zsigmond Ede |
| Elsőre Enter | `0 név, névsorban:`, és nincs „Első” sor (üres listán a `names[0]` leállna) |
| 11 nevet próbálsz beírni | a 10. után már nem kérdez |
| `Név1`, `Név2`, …, `Név10` | a `Név10` a `Név1` után áll: a szövegek karakterenként hasonlítódnak össze, a számértéküket nem nézi |
| Az `if (name != "")` vizsgálat nélkül | az üres sor is bekerül a listába, a rendezés után az elejére |

**Továbbfejlesztési lehetőségek:**

- Ha egy név már szerepel a listán, ne vedd fel újra, és szólj (`Contains`).
- A végén kérj be egy nevet, és írd ki, hányadik a névsorban (`IndexOf`), vagy hogy nincs a listán.
- Írd ki a neveket fordított sorrendben is (`for` ciklus visszafelé, vagy `names.Reverse()`).

---

## 3.3 Lottó

**Cél:** ötöslottó-húzás. A program bekér öt különböző tippet 1 és 90 között, kihúz öt különböző számot, és kiírja őket növekvő sorrendben, majd a találatok számát.

**Minta kimenet** (a kihúzott számok itt rögzítettek, teszteléshez):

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
2. Kérd be a tippeket egy listába. Hibás vagy ismételt tippnél szólj, és kérd újra.
3. Húzd ki az öt számot a fenti minta szerint, és rendezd őket. **Teszteléshez** a húzás helyett írd ideiglenesen: `List<int> drawn = [80, 7, 42, 13, 55];`.
4. Írd ki a kihúzott számokat `string.Join` segítségével.
5. Számold meg, hány tipp szerepel a kihúzott számok között.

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
2. Ciklusban kérd be a helyet. Ha nem üres: darabold, és ellenőrizd, hogy két szám jött-e, a határokon belül. Ha a hely foglalt, szólj; ha szabad, foglald le. A felhasználó 1-től számoz, a tömb 0-tól: vonj le egyet.
3. Rajzold ki a termet: fejléc a székszámokkal, alatta soronként a jelek. Közben számold a szabad helyeket.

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
> - **Referenciatípus** (reference type): a tömb, a lista és a saját osztályok (07. fejezet). A változó csak egy **hivatkozást** (referenciát) tárol arra a helyre, ahol az adat a memóriában van. A `second = first` a hivatkozást másolja le, nem a tömböt: utána **ugyanarra az egy tömbre** mutat mindkét név. Amit az egyiken át módosítasz, a másikon át is látszik.
> - Igazi másolat: `int[] copy = [.. first];` (a `..` a `first` elemeit rakja az új tömbbe; listánál ugyanígy: `List<string> copy = [.. colors];`).
> - A `==` referenciatípusnál azt nézi, **ugyanaz-e** a két tömb, nem azt, hogy egyformák-e az elemeik.
> - A `string` referenciatípus, de **nem módosítható** (immutable): a `+=` nem az eredeti szöveget írja át, hanem új szöveget hoz létre. Ezért úgy viselkedik, mintha értéktípus volna.
> - Ha a változónak új tömböt adsz (`second = [7, 8, 9];`), az a régi tömböt nem változtatja meg: a `second` innentől egy másik tömbre mutat.
>
> Bővebben: [Érték- és referenciatípusok](https://learn.microsoft.com/dotnet/csharp/fundamentals/types/#value-types-and-reference-types)

**Működés:**

1. Írd le papírra, szerinted mit ír ki a program a hét sorban.
2. Futtasd le, és hasonlítsd össze. Ahol tévedtél, olvasd el újra az „Új elem” dobozt.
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

---

## 3.6 Traffipax

**Cél:** az út mellé szerelt sebességmérő rögzíti az elhaladó járművek rendszámát és sebességét; a megengedett sebesség 90 km/h. A program legfeljebb 10 jármű adatait kéri be; üres rendszámnál abbahagyja (sebességet ekkor már nem kér). A végén kiírja a gyorshajtók rendszámát, sebességét és a túllépést, vagy azt, hogy nem volt gyorshajtó.

**Minta kimenet:**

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
> Két lista, amelyek azonos indexű elemei összetartoznak: a `plates[2]` rendszámú autó sebessége a `speeds[2]`. Ez működik, de figyelni kell, hogy a két lista mindig együtt bővüljön, és sose rendezd csak az egyiket (3.1). A 07. fejezetben egy jármű adatai egyetlen objektumba kerülnek, és egy lista elég lesz.

**Működés:**

1. Konstansok: a sebességhatár (90) és a járművek legnagyobb száma (10).
2. Ciklus: kérd be a rendszámot; ha nem üres, kérd be a sebességet (pozitív egész, ellenőrzéssel), és tedd mindkettőt a saját listájába.
3. Írd ki a mért járművek számát, majd `for` ciklussal a gyorshajtókat. Számold meg őket; ha nem volt, írd ki, hogy nem volt gyorshajtó.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A minta kimenet bemenetei | 4 jármű, 2 gyorshajtó; a 90 km/h-s KLM-777 nem gyorshajtó (`>`) |
| Egyetlen autó, 85 km/h | `Nem volt gyorshajtó.` |
| Elsőre Enter | `Mért járművek: 0`, `Nem volt gyorshajtó.` |
| 10 autó után | a program nem kér 11. rendszámot |
| A sebességnél `0` vagy `-50` | újra kérdez |

**Továbbfejlesztési lehetőségek:**

- Írd ki a leggyorsabb járművet és az átlagsebességet.
- A bírság: 10 km/h túllépésig 30 000 Ft, 30 km/h-ig 50 000 Ft, felette 100 000 Ft (`switch` kifejezés). Írd ki a gyorshajtók mellé.
- Ugyanaz a rendszám többször is szerepelhet. Írd ki, melyik autó volt a legtöbbször gyorshajtó.

---

## 3.7 Szekrénysor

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
- Írd ki a szekrénysor állapotát 10 × 10-es rácsban (`#` nyitott, `.` zárt).

---

## Összefoglalás

- Tömb: `int[] a = [1, 2, 3];` vagy `new int[5]`. Mérete rögzített (`Length`), az index 0-tól `Length - 1`-ig megy. Rendezés: `Array.Sort(a)`.
- Lista: `List<string> names = [];`, bővül (`Add`, `Insert`), szűkül (`Remove`, `RemoveAt`), elemszám: `Count`. Keresés: `Contains`, `IndexOf`. Rendezés: `names.Sort()`. Utolsó elem: `names[^1]`.
- Bejárás: `for`, ha kell az index; `foreach`, ha csak az elemek. Kiírás egy sorban: `string.Join(", ", names)`.
- Kétdimenziós tömb: `bool[,] t = new bool[5, 8];`, elem: `t[sor, oszlop]`, méretek: `GetLength(0)`, `GetLength(1)`.
- Értéktípus (`int`, `double`, `bool`): az értékadás másol. Referenciatípus (tömb, lista, osztály): az értékadás a hivatkozást másolja, a két név ugyanarra az adatra mutat. Másolat: `[.. first]`. A `string` nem módosítható.
- Párhuzamos listák: azonos indexű elemek tartoznak össze. Működik, de könnyű elrontani; a 07. fejezetben az objektumlista váltja fel.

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
```

A program kimenete: `Megfelelt: 2 fő (Anna, Csilla)`, `scores[1] = 10`, `2 × 3, utolsó elem: 5`.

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
6. **Torpedó.** Egy 10 × 10-es `char[,]` tábla minden eleme legyen `'.'`. Helyezz el rajta véletlenszerűen 10 hajót (`'H'`, két hajó nem kerülhet ugyanarra a mezőre), és rajzold ki a táblát sor- és oszlopjelöléssel (`A`–`J`, `1`–`10`).
7. **Lista műveletei.** Indulj a `["hétfő", "kedd", "csütörtök", "péntek"]` listából. Szúrd be a szerdát a helyére (`Insert`), fűzd a végére a szombatot és a vasárnapot, töröld a pénteket (`Remove`), és írd ki a listát minden lépés után. Melyik index lett a csütörtöké?
8. **Fordított sorrend.** Kérj be számokat 0-ig egy listába, és írd ki őket fordított sorrendben, `for` ciklussal visszafelé haladva.
9. **Mi lett vele?** Írj programot, amely egy tömböt két külön változón keresztül módosít, és egy másolaton keresztül is. Írd ki az eredményt, és magyarázd el megjegyzésben, miért ez lett (3.5).
10. **Hőmérsékleti napló.** Egy hét minden napján négyszer mérték a hőmérsékletet (`double[7, 4]`, a mérések legyenek a programban megadva). Írd ki naponként az átlagot és a napi legnagyobb ingadozást (a legnagyobb és a legkisebb mérés különbsége).

> **Vizsgaszemmel.**
>
> - **Lista a tömb helyett:** a vizsgafeladatok adatainak száma jellemzően előre nem ismert (egy fájl ismeretlen számú sora), ezért az adatokat listába olvassuk. Tömbbel csak akkor dolgozz, ha a méret biztosan rögzített (például a hét napjai).
> - **Index és darabszám:** a `for` ciklus feltétele `i < lista.Count`, nem `<=`. Az utolsó elem indexe `Count - 1`.
> - **Párhuzamos listák helyett objektumlista:** a vizsgán az adatokat saját osztály példányaiba olvassuk be (07–08. fejezet). Ez a fejezet megmutatta, miért: két lista könnyen szétcsúszik.
> - **Referencia:** ha egy listát átadsz egy másik változónak, nem másolatot kapsz. Ha másolat kell, kérd kifejezetten (`[.. lista]`).

<!-- pdf-page-break -->

# 04 – Szövegek

| | |
|---|---|
| **Témakör** | a `string` mint karakterek sora (`Length`, indexelés, `^1`); `char` és a `char.Is…` vizsgálatok; szövegmetódusok (`ToUpper`, `ToLower`, `Trim`, `Contains`, `StartsWith`, `EndsWith`, `IndexOf`, `Replace`); tartomány (`s[1..3]`, `s[..2]`, `s[^2..]`) és `Substring`; darabolás (`Split` több elválasztóval, `StringSplitOptions`); `ToCharArray`, `new string(…)`; `StringBuilder`; `Random.Shared.Shuffle` |
| **Előfeltétel** | 03. fejezet: tömb, lista, `foreach`, `Array.Sort`, `string.Join`; a `string` nem módosítható (3.5); 02. fejezet: `switch` kifejezés, `do`–`while` |
| **Törzsfeladatok** | 4.1, 4.2, 4.3, 4.4, 4.6, 4.7 |
| **Becsült idő** | kb. 8 tanóra |
| **Forrás** | a 4.1–4.5 és a 4.7 feladat, valamint az 1–7. gyakorló feladat Molnár Judit Zita feladatai alapján készült |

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

---

## 4.2 Budapesti kerület

**Cél:** a budapesti irányítószám második és harmadik számjegye a kerület sorszáma (1137: XIII. kerület). A program bekér egy irányítószámot, ellenőrzi, és kiírja a kerületet római számmal.

**Minta kimenet:**

```text
Budapesti irányítószám: «1137»
XIII. kerület
```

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
4. Ha érvényes, a 2–3. számjegyből (`zip[1..3]`) számot csinálj. Ha 1 és 23 közé esik, írd ki a tömb megfelelő elemét (vigyázz: a tömb 0-tól indexel), különben azt, hogy nincs ilyen kerület.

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
3. Darabold szóközöknél (üres darabok nélkül). Ha nem pontosan két darab jött, vagy a vezetéknév 3-nál, a keresztnév 2-nél rövidebb, írj hibaüzenetet.
4. Írd ki a három javaslatot tartományokkal (`[..2]`, `[^2..]`, `[..3]`); a véletlen szám 100 és 999 között legyen (`Random.Shared.Next(100, 1000)`).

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
4. Írd ki a két rendezett szöveget, majd hasonlítsd össze őket.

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
2. Kérd be a darabszámot ellenőrzéssel (1.6, 2.4: `while` ciklus `TryParse`-szal és határokkal).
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
> - A 08. fejezetben a fájl minden sorát így daraboljuk, csak ott egyetlen elválasztóval (`','` vagy `';'`).
> - A `Contains` szövegrészt keres: a `"hullámokat"` szóban is megtalálja a `"hullám"` részt.
>
> Bővebben: [Szöveg darabolása a Split metódussal](https://learn.microsoft.com/dotnet/csharp/how-to/parse-strings-using-split)

**Működés:**

1. Konstansba tedd a szöveget (hosszú szöveg több sorban: `"…" + "…"`).
2. Darabold mondatokra, és írd ki a darabszámot.
3. Egy `foreach` ciklusban minden mondatot darabolj szavakra (üres darabok nélkül), összegezd a szavak számát, és jegyezd meg a legtöbb szóból álló mondatot (szélsőérték, részletesen a 06. fejezetben).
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
4. Számold a jó válaszokat; rossz válasznál írd ki a szót.
5. A végén írd ki az eredményt és a százalékot egészre kerekítve.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A minta kimenet válaszai (a keverést megjegyzésbe téve) | `Jó válasz: 8/10 (80%)` |
| `LY`, ` ly ` | elfogadja: a `Trim` és a `ToLower` miatt |
| Csak a `j`-t cseréled | `mosolyog`: az ly-os szavakban ott a megoldás |
| A százaléknál `correct / words.Length * 100` | `(0%)`: a `8 / 10` egész osztás, az eredménye 0 |

**Továbbfejlesztési lehetőségek:**

- A szavak száma legyen 20, és a program minden körben csak 10-et kérdezzen közülük.
- Akasztófa (szorgalmi): lásd a 7. gyakorló feladatot.

---

## Összefoglalás

- A `string` karakterek (`char`) sora: `Length`, `s[0]`, `s[^1]`, `foreach (char c in s)`. Nem módosítható: minden metódus új szöveget ad.
- Gyakori metódusok: `ToUpper`, `ToLower`, `Trim`, `Contains`, `StartsWith`, `EndsWith`, `IndexOf` (ha nincs: −1), `Replace`.
- Részszöveg: tartomány `s[1..3]` (a vég már nincs benne), `s[..2]`, `s[^2..]`; vagy `s.Substring(kezdet, hossz)`.
- Darabolás: `Split(elválasztó)`; több elválasztóval tömbben; `RemoveEmptyEntries`, `TrimEntries`. Összefűzés: `string.Join`.
- Karaktertömb: `ToCharArray()`, rendezés `Array.Sort`, vissza `new string(tömb)`. A karakterek rendezése kód szerint történik.
- `char` vizsgálatok: `char.IsLetter`, `char.IsDigit`, `char.IsUpper`, `char.IsWhiteSpace`.
- Sok hozzáfűzés ciklusban: `StringBuilder` (`Append`, `ToString`).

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

1. Darabold a nevet szóközöknél, az üres darabok nélkül. Ha kettőnél kevesebb névtag jött, írj hibaüzenetet.
2. A monogram minden névtag első betűjéből álljon (`Kovács Anna Mária`: `K.A.M.`).
3. Minden névtagot alakíts át nagy kezdőbetűsre, a többi betűt kisbetűsre (`char.ToUpper(part[0]) + part[1..].ToLower()`).
4. A keresztnév az első névtag utáni összes névtag legyen, szóközzel összefűzve (`string.Join(" ", parts[1..])`: a tartomány tömbön is működik).

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Az eredeti program, `Kovács Anna` | `Monogram: K. .`, `keresztnév:  Anna` (két szóköz) |
| Az eredeti program, `Kovács` | `IndexOutOfRangeException` |
| A módosított program, `  kovács   anna  mária ` | `Monogram: K.A.M.`, `Vezetéknév: Kovács, keresztnév: Anna Mária` |
| A módosított program, `Kovács` | `Legalább két névtag kell.` |

## Gyakorló feladatok

1. **Ritkítva.** Kérj be egy szót, és írd ki ritkítva, a betűk közé szóközt téve (`alma` → `a l m a`). A végén ne legyen szóköz.
2. **Függőlegesen és átlósan.** Kérj be egy szót, és írd ki betűnként egymás alá, majd átlósan: minden betű eggyel több szóközzel beljebb, mint az előző (`new string(' ', i)`).
3. **Keret.** Kérj be egy szöveget, és írd ki csillagokból álló keretben: a keret felső és alsó sora a szöveg hosszánál 4-gyel hosszabb, a szöveg előtt és után `* ` és ` *` áll.
4. **Szavanként.** Kérj be egy mondatot, és írd ki szavanként külön sorba, mindegyik mellé a hosszát. Végül írd ki a leghosszabb szót.
5. **Különböző karakterek.** Kérj be egy szöveget, és írd ki, hány különböző karakter van benne, és melyek ezek (gyűjtsd egy listába azokat, amelyek még nincsenek benne).
6. **Nagy kezdőbetűk.** Kérj be egy mondatot, és írd ki úgy, hogy minden szava nagybetűvel kezdődjön, a többi betűje kisbetű legyen.
7. **Akasztófa (szorgalmi).** A program egy szólistából véletlenszerűen választ egy szót, és vonalakkal (`_ _ _ _`) kiírja. A játékos betűket tippel; a jó tipp betűi megjelennek a helyükön, a rossz tippeket a program számolja, és ki is írja. Hat rossz tipp után vége a játéknak. A már tippelt betűt ne számolja újra.
8. **Palindrom.** Döntsd el egy beírt mondatról, hogy visszafelé olvasva ugyanaz-e, ha a szóközöket és a kis- és nagybetűket nem nézzük (`Indul a görög aludni` → palindrom).
9. **Caesar-kód.** Kérj be egy szöveget kisbetűkkel, ékezet nélkül, és told el minden betűjét az angol ábécében hárommal (`a` → `d`, `x` → `a`). Ami nem betű, maradjon változatlan. Utána írd ki a visszafejtett szöveget is. (Ötlet: `(char)('a' + (c - 'a' + 3) % 26)`.)
10. **E-mail-cím.** Kérj be egy e-mail-címet, és döntsd el, formailag jó-e: pontosan egy `@` van benne, előtte nem üres, utána van pont, de nem közvetlenül a `@` után és nem a végén, és nincs benne szóköz. Ha rossz, írd ki az első hibát.

> **Vizsgaszemmel.**
>
> - **Darabolás:** a vizsgafeladatok forrásfájljának minden sorát jellemzően `Split` bontja mezőkre (08. fejezet). Nézd meg az elválasztót a fájlban, mielőtt elkezded.
> - **Tartomány és `Substring`:** a kódokból, azonosítókból (rendszám, irányítószám, dátum szövegként) gyakran egy részt kell kivágni. Írd fel papírra az indexeket, és ne feledd: a tartomány vége már nincs benne.
> - **Kis- és nagybetű:** a `Contains`, a `StartsWith` és a `==` megkülönbözteti őket. Ha a feladat nem kéri, hasonlíts kisbetűsítve.
> - **Üres szöveg:** mielőtt `s[0]`-t vagy `s[^1]`-et írsz, gondold végig, lehet-e üres a szöveg.

<!-- pdf-page-break -->

# 05 – Metódusok

| | |
|---|---|
| **Témakör** | saját metódus a `Program.cs` végén (`static`); paraméter és argumentum; visszatérési érték (`return`), `void`; egysoros metódus (`=>`); `bool`, `string`, `List<int>` visszatérés; több visszatérési érték: tuple és `out`; érték és referencia átadása; konstans a metódusban; refaktorálás: metódus kiemelése; léptetés metódusba (F11) |
| **Előfeltétel** | 04. fejezet: szövegek; 03. fejezet: tömb, lista, érték- és referenciatípus (3.5); 02. fejezet: `switch` kifejezés, ciklusok, szökőév (2.2) |
| **Törzsfeladatok** | 5.1, 5.2, 5.3, 5.4, 5.5, 5.8 |
| **Becsült idő** | kb. 8 tanóra |
| **Forrás** | az 5.2–5.8 feladat és az 1–9. gyakorló feladat Molnár Judit Zita feladatai alapján készült |

Az eddigi programjaid felülről lefelé futottak, és ha valamit kétszer kellett csinálni (például ellenőrzötten bekérni egy számot), a kódot lemásoltad. Ebben a fejezetben a kód egy darabjának nevet adsz: ez a **metódus** (method). Egyszer megírod, és ahányszor kell, meghívod. A metódus kap adatot (paraméter), és visszaadhat eredményt (visszatérési érték). Jó metódusnevekkel a program főrésze úgy olvasható, mint egy tartalomjegyzék.

**Olvasnivaló a fejezethez:** [Metódusok](https://learn.microsoft.com/dotnet/csharp/methods), [Helyi függvények](https://learn.microsoft.com/dotnet/csharp/programming-guide/classes-and-structs/local-functions) (Microsoft Learn).

---

## 5.1 Hullámvasút

**Cél:** a vidámpark hullámvasútjára az ülhet fel, aki legalább 10 éves és legalább 140 cm magas. A program bekéri, hányan állnak a sorban (1–6), majd mindenkinek az életkorát és a magasságát, ellenőrzötten. Mindenkiről megmondja, felülhet-e, a végén összesít.

**Minta kimenet:**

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

> **Új elem: saját metódus**
>
> ```csharp
> int visitors = ReadInt("Hány fő áll a sorban (1–6)? ", 1, 6);         // hívás
>
> static int ReadInt(string prompt, int min, int max)                   // fej
> {                                                                     // törzs
>     Console.Write(prompt);
>     int number;
>     while (!int.TryParse(Console.ReadLine(), out number) || number < min || number > max)
>     {
>         Console.Write($"{min} és {max} közötti egész számot írj: ");
>     }
>     return number;                                                    // eredmény
> }
> ```
>
> - A metódus **feje** (header) sorrendben: `static`, a visszatérési érték típusa (`int`), a név (PascalCase, igével kezdődik: `ReadInt`, `PrintTitle`), zárójelben a **paraméterek** típussal. A **törzs** kapcsos zárójelek között áll.
> - A metódust a nevével és zárójelben az **argumentumokkal** hívod: `ReadInt("Életkor: ", 3, 99)`. Az argumentumok sorrendben a paraméterekbe kerülnek: `prompt = "Életkor: "`, `min = 3`, `max = 99`.
> - A `return` befejezi a metódust, és az utána álló értéket adja vissza a hívás helyére. Ha a metódus nem ad vissza semmit (csak kiír, rajzol, módosít), a típusa `void`, és nem kell `return`.
> - A metódusokat a `Program.cs` **végére** írjuk, a főprogram után; a főprogram ettől még felülről indul. Előbb is hívhatod, mint ahol a metódus áll.
> - A `static` azt jelenti: a metódus nem látja a főprogram változóit, mindent paraméterként kap. Így a metódus magában is érthető, és bárhonnan hívható. (A konstansokat látja: 5.7.)
>
> Bővebben: [Metódusok](https://learn.microsoft.com/dotnet/csharp/methods), [Felső szintű utasítások](https://learn.microsoft.com/dotnet/csharp/fundamentals/program-structure/top-level-statements)

> **Jó tudni: metódus kiemelése (refaktorálás).** Ha egy kódrészletből utólag csinálnál metódust, a Visual Studio megteszi helyetted: jelöld ki a sorokat, nyomd meg a **Ctrl + .** billentyűt (Quick Actions and Refactorings), és válaszd az **Extract method** lehetőséget. A szükséges paramétereket és a visszatérési értéket magától kitalálja; a nevet utána írd át beszédesre (**Ctrl + R, Ctrl + R**: átnevezés minden előfordulásnál). A program működése nem változik, csak a szerkezete: ez a **refaktorálás** (refactoring).
>
> Bővebben: [Metódus kiemelése](https://learn.microsoft.com/visualstudio/ide/reference/extract-method)

**Működés:**

1. Konstansok: a legkisebb életkor (10) és magasság (140).
2. Írj `void PrintTitle(string title)` metódust: kiírja a címet, alá annyi `=` jelet, ahány karakteres a cím (`new string('=', title.Length)`).
3. Írd meg a `ReadInt` metódust a fenti formában.
4. A főprogram: cím, a létszám bekérése, majd `for` ciklusban az életkor és a magasság bekérése `ReadInt` hívásokkal, döntés, számlálás.
5. A végén írd ki, hányan ülhetnek fel, és hányan nem.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A minta kimenet bemenetei | `Felülhet: 2 fő, nem ülhet fel: 1 fő.` |
| Létszám: `7`, `0`, majd `1`; 10 év, 139 cm | kétszer kér újra; `Sajnos nem ülhet fel.` |
| A `ReadInt` végéről törlöd a `return number;` sort | fordítási hiba: `CS0161: 'ReadInt(string, int, int)': not all code paths return a value` |
| `ReadInt("Életkor: ", 3)` (hiányzik egy argumentum) | fordítási hiba: `CS7036: There is no argument given that corresponds to the required parameter 'max'…` |
| Megszámolod, hányszor szerepel a programban a bekérő ciklus | egyszer; a metódus nélkül háromszor kellene leírni |

**Továbbfejlesztési lehetőségek:**

- Írj `bool AskYesNo(string question)` metódust, amely `i` vagy `n` választ fogad el, és a program a végén kérdezze meg, jön-e még egy csoport.
- Emeld ki a döntést egy `bool CanRide(int age, int height)` metódusba (5.3).

---

## 5.2 Osztályzat és hónap

**Cél:** két metódus. A `GradeName` a számjegyes osztályzathoz (1–5) a szöveges nevét adja, érvénytelen számra ezt jelzi. A `MonthNumber` a hónap nevéhez a sorszámát adja (kis- és nagybetűtől, a szélein álló szóközöktől függetlenül), ismeretlen névre 0-t. A főprogram több argumentummal is kipróbálja őket.

**Minta kimenet:**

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

> **Új elem: egysoros metódus és `return` ciklusból**
>
> ```csharp
> static string GradeName(int grade) => grade switch
> {
>     1 => "elégtelen",
>     // …
>     5 => "jeles",
>     _ => "érvénytelen osztályzat",
> };
> ```
>
> - Ha a metódus törzse egyetlen kifejezés, a kapcsos zárójelek és a `return` helyett `=>` is írható (expression-bodied member). A `switch` kifejezés (2.1) erre tökéletes: a metódus a kiválasztott ág értékét adja vissza.
> - A `return` bárhol állhat, ciklus belsejében is: amint megvan az eredmény, a metódus azonnal véget ér, a ciklus hátralevő része nem fut le. Ha a ciklus végig nem talál semmit, a ciklus utáni `return 0;` fut le.
> - A visszaadott 0 itt azt jelenti: nincs ilyen hónap. Ez a „nincs eredmény” jelzése, mint a 4. fejezetben az `IndexOf` −1-e.
>
> Bővebben: [Kifejezéstörzsű tagok](https://learn.microsoft.com/dotnet/csharp/programming-guide/statements-expressions-operators/expression-bodied-members)

**Működés:**

1. A `GradeName` `switch` kifejezéssel, `=>` törzzsel.
2. A `MonthNumber` egy tömbben tárolja a hónapneveket. A kapott nevet tisztítsd meg (`Trim`, `ToLower`), majd keresd meg a tömbben; ha megvan, add vissza az index + 1-et.
3. A főprogram `for` ciklussal 0-tól 6-ig kiírja az osztályzatok nevét, és egy tömb neveivel kipróbálja a `MonthNumber`-t.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A minta kimenet | 0 és 6: `érvénytelen osztályzat`; `„ december ”`: 12. hónap |
| A `_` ág nélkül | figyelmeztetés: `CS8509`; futáskor a `GradeName(0)` hívásnál `SwitchExpressionException` (*Unmatched value was 0.*) |
| A `MonthNumber`-ben `return i;` | minden hónap eggyel kisebb, a január `nincs ilyen hónap` lesz |
| A ciklus utáni `return 0;` nélkül | fordítási hiba: `CS0161` |

**Továbbfejlesztési lehetőségek:**

- Írj fordított irányú `string MonthName(int number)` metódust.
- A `MonthNumber` fogadja el a rövidítést is (`jan`, `febr`, `márc`): elég, ha a hónap neve így kezdődik (`StartsWith`).

---

## 5.3 Háromszög

**Cél:** a program bekéri egy háromszög három oldalát (pozitív valós számok), és ha szerkeszthető belőlük háromszög, kiírja a kerületét és a területét két tizedesjegyre.

**Minta kimenet:**

```text
A háromszög oldalai:
a = «3»
b = «4»
c = «5»
Kerület: 12,00
Terület: 6,00
```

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
> - A paraméter neve lehet ugyanaz, mint a főprogram egy változójáé (`a`, `b`, `c`): a metódusban a paraméter számít.
> - A `Math` osztály metódusai: `Math.Sqrt(x)` négyzetgyök, `Math.Pow(x, y)` hatvány, `Math.Abs(x)` abszolút érték, `Math.Min`, `Math.Max`, `Math.Round(x, 2)`.
>
> Bővebben: [Math osztály](https://learn.microsoft.com/dotnet/api/system.math)

**Működés:**

1. Írj `double ReadPositive(string prompt)` metódust (a `ReadInt` mintájára, `double.TryParse`-szal), és kérd be vele az oldalakat.
2. Írd meg az `IsTriangle`, a `Perimeter` (egysoros) és az `Area` metódust.
3. A főprogram csak bekér, dönt és kiír: a számolás a metódusokban van.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| `3`, `4`, `5` | kerület 12,00, terület 6,00 |
| `1`, `2`, `3` | `nem szerkeszthető háromszög` (1 + 2 nem nagyobb 3-nál) |
| `0`, `-2`, `három`, majd `2,5`, `2,5`, `2,5` | háromszor kér újra; kerület 7,50, terület 2,71 |
| Töréspont az `Area` hívásánál, majd **F11** (*Step Into*, 2.7) | a végrehajtás belép az `Area`-ba, onnan a `Perimeter`-be; a *Locals* ablakban a paraméterek értéke látszik. Az **F10** a hívást egy lépésben hajtja végre. |

**Továbbfejlesztési lehetőségek:**

- Írj `string TriangleType(double a, double b, double c)` metódust: szabályos, egyenlő szárú vagy általános.
- Döntsd el, derékszögű-e a háromszög. (A valós számok miatt ne `==`-vel hasonlíts, hanem azt nézd, hogy a különbség abszolút értéke kisebb-e 0,0001-nél.)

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

- Írj `int[] Permutation(int n)` metódust, amely az 1, 2, …, *n* számok egy véletlen sorrendjét adja vissza (4. gyakorló feladat).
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

> **Új elem: lista visszatérési érték és korai `return`**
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
> ```
>
> - A metódus listát is visszaadhat: a hívó megkapja a kész listát, és azt csinál vele, amit akar (kiírja, megszámolja, összegzi).
> - Az `IsPrime` metódus az első osztónál `return false;`-szal kilép: fölösleges tovább keresni. Elég a szám négyzetgyökéig keresni (`d * d <= n`), mert ha *n*-nek van osztója a gyöke fölött, akkor van alatta is.
> - Az 1 nem prímszám, ezért a metódus első sora: `if (n < 2) { return false; }`.

**Működés:**

1. Kérd be a számot a `ReadInt` metódussal (5.1; másold át).
2. Írd meg a `Divisors` metódust, és írd ki az eredményét `string.Join`-nal.
3. Írd meg az `IsPrime` metódust a fenti két gondolattal.
4. Gyűjtsd listába a prímeket 1-től 50-ig, és írd ki őket.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| `360` | 24 osztó, nem prímszám |
| `97` | `Osztói (2 db): 1, 97`, prímszám |
| `1` | `Osztói (1 db): 1`, nem prímszám |
| Az `IsPrime` helyett `Divisors(n).Count == 2` | ugyanaz az eredmény, egyszerűbb kód, de nagy számnál lassabb (minden osztót végignéz) |
| Az `n < 2` vizsgálat nélkül | az 1 prímnek látszik: a ciklus egyszer sem fut le |

**Továbbfejlesztési lehetőségek:**

- Írj `int DivisorCount(int n)` metódust, és keresd meg 1 és 1000 között azt a számot, amelynek a legtöbb osztója van.
- Írj `int Gcd(int a, int b)` metódust a legnagyobb közös osztóra (5. gyakorló feladat).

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

> **Új elem: konstans a metódusban**
>
> ```csharp
> const string LowVowels = "aáoóuú";
> const string HighVowels = "eéiíöőüű";
>
> static string VowelHarmony(string word)
> {
>     // … LowVowels.Contains(c) …
> }
> ```
>
> - A `static` metódus a főprogram **változóit** nem látja, a **konstansait** viszont igen. Ami a program egészére rögzített (betűkészlet, határérték), azt konstansba teszed a program elején, és a metódusok használhatják.
> - Ha a `LowVowels` változó lenne (`string lowVowels = …`), a fordító nem engedné: `CS8421: A static local function cannot contain a reference to 'lowVowels'.` Ilyenkor paraméterként add át.
> - A `string.Contains` egy karaktert is kereshet: `"aáoóuú".Contains(c)`. Ezzel egyetlen feltételben vizsgálod, hogy a karakter mély magánhangzó-e.

**Működés:**

1. Konstansba tedd a mély és a magas magánhangzókat.
2. A `VowelHarmony` két `bool` változóban jegyzi meg, talált-e mély, illetve magas magánhangzót (kisbetűsítve vizsgálj).
3. A ciklus után négy eset: mindkettő → vegyes, csak mély, csak magas, egyik sem. Mindegyik ág `return`-nel ér véget.
4. A főprogram egy szótömbön `foreach` ciklussal hívja meg, a szót 8 karakter szélesen, balra igazítva írja ki.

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

Ez a fejezet záró feladata: új elem nincs benne, a metódusok egymásra épülnek.

**Működés:**

1. Másold át a `ReadInt` metódust (5.1).
2. Írd meg a következő metódusokat; mindegyik a korábbiakat használja:
   - `bool IsLeapYear(int year)`: a 2.2 szabálya;
   - `int DaysInYear(int year)`: 365 vagy 366 (egysoros);
   - `int DaysInMonth(int year, int month)`: tömbből, szökőévben a február 29;
   - `int DayOfYear(int year, int month, int day)`: az előző hónapok napjai összeadva, plusz a nap;
   - `double YearPercent(int year, int month, int day, int hour, int minute)`: az eltelt percek és az év perceinek aránya százalékban.
3. A nap bekérésénél a felső határ a `DaysInMonth(year, month)`.
4. A főprogram csak bekér és kiír.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| 2026. 12. 09. 19:30 | 343. nap, 93,92% |
| 2024. 02. `30`, majd `29`, 12:00 | a 30-at nem fogadja el (`Nap (1–29)`); 60. nap, 16,26% |
| 2026. 01. 01. 0:00 | 1. nap, 0,00% |
| 2024. 07. 02. 0:00 | 184. nap, 50,00%: a szökőév pontosan fele |
| 2100. 12. 31. 23:59 | `nem szökőév` (100-zal osztható, 400-zal nem); 100,00%, mert a hiányzó egy perc két tizedesjegyre kerekítve eltűnik |
| A `DayOfYear`-ben `m <= month` | minden nap egy hónappal később lesz, decemberben a százalék 100 fölé megy |

A 08. fejezetben a `DateTime` típus ezt egyszerűbben tudja (`DayOfYear`, `DateTime.IsLeapYear`). Most az a cél, hogy lásd, hogyan épül fel egy nagyobb feladat kis, egyenként kipróbálható metódusokból.

**Továbbfejlesztési lehetőségek:**

- Írd ki azt is, hány nap van hátra az évből, és hány nap van hátra a születésnapodig.
- Írj `string DayName(int year, int month, int day)` metódust, amely megmondja, a hét melyik napjára esik a dátum. (Ötlet: 2026. január 1. csütörtök; számold ki, hány nap telt el azóta, és vedd a 7-tel való osztás maradékát.)

---

## Összefoglalás

- Metódus: `static` + visszatérési típus + név + paraméterek, törzs kapcsos zárójelben. A `Program.cs` végére írjuk.
- Hívás: név és argumentumok: `ReadInt("Kor: ", 3, 99)`. Az argumentumok sorrendben a paraméterekbe kerülnek.
- `return` érték: befejezi a metódust. `void`: nincs visszatérési érték. Egysoros törzs: `=> kifejezés;`.
- `bool` metódus: `Is…`, `Has…`, `Can…` név, `return feltétel;`.
- Több eredmény: tuple (`(double Perimeter, double Area)`), a hívó szétbontja; régebbi forma az `out` paraméter.
- Értéktípusú paraméter másolat; tömb és lista paraméter a hívó adatára mutat, a metódus módosíthatja. A `string` nem módosítható: az új szöveget vissza kell adni.
- A `static` metódus a főprogram változóit nem látja, a konstansait igen.
- Refaktorálás: kijelölés, **Ctrl + .**, *Extract method*; léptetés metódusba: **F11**.

> **Jó tudni: túlterhelés.** A beépített metódusoknak gyakran több változata van ugyanazzal a névvel, más paraméterekkel: `Math.Round(x)` és `Math.Round(x, 2)`, vagy a `Console.WriteLine` szöveggel, számmal, paraméter nélkül. Ez a **túlterhelés** (overloading). A `Program.cs` végére írt metódusoknál ez nem megy: két azonos nevű metódusra a fordító `CS0128` hibát ad (*A local variable or function named 'Area' is already defined in this scope*). Osztályban már írhatsz túlterhelt metódusokat; a 14. fejezetben több konstruktor is lesz ugyanabban az osztályban.

A fejezet mintái egy programban:

```csharp
#nullable disable
int[] scores = [12, 18, 7, 20];
Console.WriteLine($"Átlag: {Average(scores):F2}");       // hívás: név, zárójelben az argumentum
(int min, int max) = MinMax(scores);                     // két érték egyszerre
Console.WriteLine($"Legkisebb: {min}, legnagyobb: {max}");
AddBonus(scores, 2);                                     // a tömböt a metódus módosítja
Console.WriteLine($"Pótponttal: {string.Join(", ", scores)}");
Console.WriteLine(IsPassed(scores[2]) ? "A 3. dolgozat megfelelt." : "A 3. dolgozat nem felelt meg.");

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

static void AddBonus(int[] numbers, int bonus)           // void: nincs visszatérési érték
{
    for (int i = 0; i < numbers.Length; i++)
    {
        numbers[i] += bonus;
    }
}

static bool IsPassed(int score) => score >= 10;          // egysoros metódus
```

A program kimenete: `Átlag: 14,25`, `Legkisebb: 7, legnagyobb: 20`, `Pótponttal: 14, 20, 9, 22`, `A 3. dolgozat nem felelt meg.`

## Mit ír ki?

Előbb gondold végig papíron, utána futtasd le. Mindhárom blokk egy-egy önálló program; a metódusok a végén állnak.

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
    if (x > 0)
    {
        return "pozitív";
    }
    if (x < 0)
    {
        return "negatív";
    }
    return "nulla";
}
```

A 2. blokkban a `numbers = [20, 20];` sor a paramétert egy **új** tömbre állítja át; ettől a hívó tömbje már nem változik. Gondold végig, mi történt előtte a `numbers[0] = 10;` sornál.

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
    if (score >= 18)
    {
        return "jeles";
    }
    if (score >= 15)
    {
        return "jó";
    }
    if (score >= 12)
    {
        return "közepes";
    }
    if (score >= 9)
    {
        return "elégséges";
    }
    return "elégtelen";
}
```

**Előbb értsd meg:**

1. A 3. dolgozat 7 pontos maradt, pedig a program 2 pótpontot adott rá. Miért? Lépj be az `AddBonus`-ba **F11**-gyel, és figyeld a `score` és a `points[2]` értékét.
2. Az átlag 14, pedig 72 / 5 = 14,4. A metódus `double` értéket ad vissza; hol veszett el a tizedes rész?
3. A `Grade` metódusban nincs `else`. Miért működik mégis helyesen?

**Módosítsd:**

1. Az `AddBonus` adja vissza az új pontszámot, és kapja paraméterként a pótpont mennyiségét is. A pontszám nem lehet több 20-nál (konstans; `Math.Min`). Adj 2 pótpontot a 3. és 6-ot az 5. dolgozatra.
2. Javítsd az átlagot, és írd ki egy tizedesjegyre.
3. Írj `int CountGrade(int[] scores, string grade)` metódust, amely megszámolja, hány dolgozat kapott adott jegyet (a `Grade` metódust használja), és írd ki a jelesek számát.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Az eredeti program | a 3. dolgozat 7 pont, átlag 14 pont |
| A módosított program | a 3. dolgozat 9 pont, az 5. dolgozat 20 pont (nem 21); átlag 15,8 pont; jeles dolgozat: 3 db |

## Gyakorló feladatok

1. **Véletlen jelszó.** Írj `char RandomUpper()` metódust, amely az angol ábécé egy véletlen nagybetűjét adja vissza (kódjuk 65–90; `(char)Random.Shared.Next(65, 91)`). Erre építve írj `string Password(int length)` metódust, és írj ki vele egy 6 karakteres jelszót.
2. **Tömbfeltöltés és kiírás.** Írj `void Fill(int[] numbers, int max)` metódust, amely a kapott tömböt 1 és `max` közötti véletlen egészekkel tölti fel, és `void Print(int[] numbers)` metódust, amely egy sorba írja az elemeket. Próbáld ki egy 10 és egy 100 elemű tömbbel, különböző `max` értékekkel.
3. **Intervallum.** Írj metódust, amely egy feltöltött tömb legszűkebb intervallumát adja meg, vagyis a legkisebb és a legnagyobb elemét (tuple).
4. **Permutáció.** Írj `int[] Permutation(int n)` metódust, amely az 1, 2, …, *n* számok egy véletlen sorrendjét adja vissza (az 5.5 `Shuffle` mintájára, `int[]` tömbre).
5. **Legnagyobb közös osztó.** Írj `int Gcd(int a, int b)` metódust az euklideszi algoritmussal: amíg `b` nem 0, `(a, b) = (b, a % b)`; az eredmény `a`. Erre építve írj `int Lcm(int a, int b)` metódust a legkisebb közös többszörösre.
6. **Hányszor szerepel?** Írj `int CountOf(int[] numbers, int value)` metódust, amely megszámolja, hányszor szerepel egy érték a tömbben. A főprogram egy 50 elemű, 1–10 közötti véletlen számokkal feltöltött tömbre minden értéket megszámol.
7. **Egyező karakterek.** Írj metódust, amely két szöveget kap, és visszaadja, hány helyen áll bennük ugyanaz a karakter (a rövidebb hosszáig): `sátortábor` és `bátorság` → 5; `ágy` és `vágy` → 0.
8. **Párosak előre.** Írj metódust, amely egy egész elemű tömbből új tömböt készít: elöl a páros elemek, utánuk a páratlanok, mindkét csoport az eredeti sorrendben. Az eredeti tömb ne változzon.
9. **Prím, amely 1-re végződik.** Írj metódust, amely egy *n* pozitív egészhez (1–6) visszaadja az első olyan *n* jegyű prímszámot, amely 1-re végződik (az 5.6 `IsPrime` metódusával). Mi legyen az eredmény *n* = 1 esetén?
10. **Refaktorálás.** Vedd elő a 2.8 vagy a 4.1 feladat megoldását, és emeld ki belőle a jól elkülöníthető részeket metódusokba (**Ctrl + .**, *Extract method*). A főprogram végül néhány beszédes nevű hívásból álljon. Ellenőrizd, hogy a kimenet ugyanaz maradt.

> **Vizsgaszemmel.**
>
> - **Ismétlődő bekérés és kiírás metódusba:** a konzolos vizsgafeladat jellemzően sok, egymáshoz hasonló részfeladatból áll (például „írja ki … a képernyőre” minta szerint). Ha ugyanazt a kódot másodszor írnád le, készíts belőle metódust.
> - **A metódus ne írjon ki, hanem adjon vissza:** a számolást végző metódus eredményt adjon vissza, a kiírás a főprogramban legyen. Így a metódust máshol is felhasználhatod, és könnyű ellenőrizni (16. fejezet: tesztelés).
> - **Beszédes név:** a metódus neve igével kezdődik, és megmondja, mit csinál (`CountGrade`, `IsTriangle`). Az értékelésnél a kód olvashatósága is számít.
> - **Minden ág adjon vissza értéket:** a `CS0161` hiba azt jelenti, hogy van olyan út a metódusban, amelyiken nincs `return`.

<!-- pdf-page-break -->

# 06 – Programozási tételek ciklussal

| | |
|---|---|
| **Témakör** | ismételhető véletlen (`new Random(mag)`); a programozási tételek ciklussal: összegzés, átlag, megszámlálás; szélsőérték (érték és hely); eldöntés („van-e”, „mind”) és kilépés a ciklusból (`break`); keresés („nincs” = −1); kiválasztás; kiválogatás és másolás új listába; feltételes szélsőérték; szomszédos elemek; gyakoriság tömbbel; rendezés (`Sort`, `Reverse`), buborékrendezés |
| **Előfeltétel** | 05. fejezet: metódusok, `ReadInt`; 03. fejezet: tömb, lista, `foreach`; 02. fejezet: ciklusok, bekérés ellenőrzéssel |
| **Törzsfeladatok** | 6.1, 6.2, 6.3, 6.4, 6.5, 6.6, 6.8 |
| **Becsült idő** | kb. 10 tanóra |
| **Forrás** | a 6.1–6.6 és a 6.8 feladat, valamint az 1. gyakorló feladat Molnár Judit Zita feladatai alapján készült |

Sok programozási feladat ugyanarra a néhány kérdésre vezethető vissza: mennyi összesen, hány ilyen van, melyik a legnagyobb, van-e ilyen, hol van, melyek azok. Ezekre a kérdésekre bevált megoldási minták vannak: a **programozási tételek** (nevezetes algoritmusok; angolul az egyes algoritmusok nevén: summation, counting, maximum selection, linear search…). Mindegyiknek van egy állandó váza (kezdőérték, ciklus, feltétel, frissítés), és csak a feltétel vagy az adat változik.

Ebben a fejezetben a tételeket ciklussal írod meg, számokon és szavakon, hogy a váz jól látsszon. A 08. fejezet objektumlistán használja őket, a 09–12. fejezet pedig megmutatja, hogyan írja le ugyanezt egy sorban a LINQ. Mindkettő erre a fejezetre épít.

**Olvasnivaló a fejezethez** (csharptutorial.hu, *Helló C#! Helló Világ!*): [Elemek előfordulásainak megszámolása](https://csharptutorial.hu/docs/hellovilag-hellocsharp/7-algoritmusok/elemek-elofordulasainak-megszamolasa/), [Legkisebb, legnagyobb elem kiválasztása](https://csharptutorial.hu/docs/hellovilag-hellocsharp/7-algoritmusok/legkisebb-legnagyobb-elem-kivalasztasa/), [Lineáris keresés](https://csharptutorial.hu/docs/hellovilag-hellocsharp/7-algoritmusok/linearis-kereses/).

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

```text
19 28 74 80 74 13 56 70 53 34 74 22 37 44 17 30 45 16 46 65 … 80 12 22 72 37 31 29

Van 10 éves, helyezése: 53.
Van-e kiskorú (14 év alatti): igen
Van-e fiatalkorú (14–17 éves): igen
Mindenki elmúlt 12 éves: nem
A nagykorúak (84 fő) átlagéletkora: 49,4 év
```

> **Új elem: eldöntés, keresés, kilépés a ciklusból (`break`)**
>
> ```csharp
> bool hasChild = false;                   // eldöntés: „van-e?”
> foreach (int age in ages)
> {
>     if (age < 14)
>     {
>         hasChild = true;
>         break;                           // megvan: kilépés a ciklusból
>     }
> }
>
> int position = -1;                       // keresés: „hol van?”, −1 = nincs
> for (int i = 0; i < ages.Length; i++)
> {
>     if (ages[i] == 10)
>     {
>         position = i;
>         break;
>     }
> }
> ```
>
> - A `break` azonnal befejezi a ciklust; a program a ciklus utáni utasítással folytatódik. Ha már tudjuk a választ, fölösleges továbbmenni.
> - **Eldöntés:** a jelzőváltozó (flag) `false`-ról indul, és az első találatnál `true` lesz.
> - **„Mind ilyen?”** ugyanez fordítva: a jelző `true`-ról indul, és az első **ellenpéldánál** (`age < 12`) lesz `false`. „Mindenki elmúlt 12” = „nincs 12 évesnél fiatalabb”.
> - **Keresés:** a „van-e, és ha igen, hol?” kérdés. Az index −1-ről indul, ez jelenti, hogy nincs ilyen (mint az `IndexOf`, 4.3). A ciklus után ezt **meg kell vizsgálni**, mielőtt az indexet használod.
> - **Kiválasztás:** ha biztosan tudod, hogy van ilyen elem, a „nincs” ág elhagyható: `int i = 0; while (ages[i] != 10) { i++; }`. Ha mégsem lenne, a program `IndexOutOfRangeException`-nel leáll.
>
> Bővebben: [Lineáris keresés](https://csharptutorial.hu/docs/hellovilag-hellocsharp/7-algoritmusok/linearis-kereses/), [break utasítás](https://learn.microsoft.com/dotnet/csharp/language-reference/statements/jump-statements#the-break-statement)

**Működés:**

1. Töltsd fel és írd ki a tömböt (`random.Next(8, 81)`).
2. Keresés: a 10 éves helyezése, vagy hogy nincs ilyen.
3. Két eldöntés (kiskorú, fiatalkorú) és egy „mind” (mindenki elmúlt 12).
4. Feltételes összegzés és megszámlálás egy ciklusban: a 18 évesek és idősebbek életkorának összege és száma, majd az átlaguk.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A 2026-os maggal | a minta kimenet |
| 10 helyett 81 évest keresel | `Nincs 81 éves.` |
| A keresésből elhagyod a `break` sort | most ugyanaz az eredmény (egy 10 éves van), de a ciklus végigmegy mind a 100 elemen; több 10 évesnél az **utolsó** helyezését írná ki |
| A „mind” jelzője `false`-ról indul | mindig `nem` a válasz, akkor is, ha mindenki elmúlt 12 |
| A keresésnél a `position >= 0` vizsgálat nélkül írod ki a helyezést | 81 évesre `helyezése: 0.`: hibás válasz, hibaüzenet nélkül |

**Továbbfejlesztési lehetőségek:**

- Írd ki az utolsó 10 évest is (keresés hátulról: `for (int i = ages.Length - 1; i >= 0; i--)`).
- Írj `bool Any(int[] numbers, int min, int max)` metódust, amely eldönti, van-e a tömbben `min` és `max` közötti elem, és használd a kiskorú és a fiatalkorú kérdéshez.

---

## 6.4 Hegycsúcsok

**Cél:** egy vonal mentén, egyenlő távolságonként megmérték a terep tengerszint feletti magasságát (méterben); a mérések a programban vannak. Hegycsúcs az a mérés, amely mindkét szomszédjánál magasabb. A program kiírja a csúcsokat, a számukat, és a legalacsonyabb csúcsot. A két szélső mérés nem lehet csúcs, mert csak egy szomszédja van.

**Minta kimenet:**

```text
Mérések (m): 120 135 158 142 160 160 155 171 168 170 190 185 140 152 150
  csúcs: 3. mérés, 158 m
  csúcs: 8. mérés, 171 m
  csúcs: 11. mérés, 190 m
  csúcs: 14. mérés, 152 m
Hegycsúcsok száma: 4
A legalacsonyabb csúcs: 152 m (14. mérés)
```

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
3. A ciklus után írd ki a darabszámot és a legalacsonyabb csúcsot, vagy hogy nincs csúcs.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A fenti mérések | 4 csúcs; a legalacsonyabb 152 m (14. mérés); a `160 160` fennsík nem csúcs, mert egyik eleme sem nagyobb mindkét szomszédjánál |
| A ciklus `i = 0`-tól indul | `IndexOutOfRangeException`: az `elevations[i - 1]` a −1. elem |
| A feltételből elhagyod a `lowestPeakIndex == -1 ||` részt | az első csúcsnál `IndexOutOfRangeException` |
| Csupa növekvő mérés (`[100, 110, 120]`) | `Hegycsúcsok száma: 0`, `Nincs hegycsúcs a mérésekben.` |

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
> - **Másolás:** az új lista ugyanannyi elemű, mint a régi, de minden elem átalakítva kerül bele. A 11. fejezetben ez lesz a leképezés (`Select`).
> - Szavaknál a szélsőérték a hosszra vonatkozik, de magát a **szót** érdemes megjegyezni: `if (w.Length > longest.Length) { longest = w; }`, kezdőértéknek az első szó.

**Működés:**

1. Bekérés `do`–`while` ciklussal listába (mint a 3.2-ben).
2. Ha nincs szó, írd ki, és ne számolj tovább. Különben egy ciklusban: a hosszak összegzése és a leghosszabb szó.
3. Kiválogatás az átlagnál hosszabb szavakra, másolás nagybetűsítve; mindkét listát írd ki `string.Join`-nal.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A minta szavai | `narancssárga`, átlag 6,14; az átlagnál hosszabb csak a `narancssárga` |
| `körte`, `szilva`, `barack` | leghosszabb: `szilva` (holtversenyben az első); átlag 5,67; átlagnál hosszabb: `szilva, barack` |
| Elsőre Enter | `Nem írtál be szót.` (különben az `words[0]` leállna, az átlagnál pedig 0-val osztanál) |

**Továbbfejlesztési lehetőségek:**

- Válogasd ki egy harmadik listába a magánhangzóval kezdődő szavakat.
- Írd ki a szavakat hosszuk szerint csoportosítva (előbb az 1 betűsek, aztán a 2 betűsek, …).

---

## 6.6 Jegyek gyakorisága

**Cél:** egy 12 fős csoport dolgozatjegyeit rögzítjük. A program jegyeket kér be (0-ra befejezi, legfeljebb 12-t fogad el; érvénytelen számra újra kérdez), majd kiírja a jegyek számát és átlagát, a leggyengébb és a legjobb jegyet, jegyenként a darabszámot csillagokkal, végül a leggyakoribb jegyet.

**Minta kimenet:**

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
> - Ha az értékek nem kis számok (szavak, nevek, dátumok), a gyakoriságot szótárral (`Dictionary`) számoljuk; a 12. fejezetben látod.

**Működés:**

1. Bekérés `do`–`while` ciklussal listába, az 5.1 `ReadInt` metódusával (0 és 5 között). A 0 nem kerül a listába.
2. Ha nincs jegy, írd ki. Különben egy ciklusban töltsd a gyakoriságtömböt, és összegezz.
3. A leggyengébb jegy az első olyan index 1-től felfelé, ahol a darabszám nem 0 (kiválasztás: biztosan van, mert van legalább egy jegy); a legjobb ugyanez 5-től lefelé.
4. A gyakoriságot csillagokkal írd ki (`new string('*', db)`), és közben keresd meg a módusz indexét.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A minta bemenete | 7 jegy, átlag 4,00; 2 és 5; leggyakoribb: 5 |
| Elsőre `0` | `Nem vittél be jegyet.` |
| Tizenkétszer `3` | a 12. után nem kérdez tovább; leggyengébb és legjobb: 3 |
| `new int[6]` helyett `new int[5]` | az első 5-ösnél `IndexOutOfRangeException` |

**Továbbfejlesztési lehetőségek:**

- Ha több jegy is a leggyakoribb, mindegyiket írd ki.
- Írd ki a jegyek mellé a százalékos arányukat is.

---

## 6.7 Sorba rakva

**Cél:** egy futóverseny nyolc versenyzőjének neve és ideje (másodpercben) két tömbben van. A program kiírja az időket növekvő és csökkenő sorrendben, a dobogósok idejét és a mediánt, végül a teljes eredménylistát névvel, perc:másodperc alakban. Az eredménylistát saját rendezéssel készíti, és kiírja, hány cserére volt szükség.

**Minta kimenet:**

```text
Idők növekvő sorrendben: 698 715 715 733 762 770 801 845
A dobogó idői: 698, 715, 715 mp
Medián: 747,5 mp
Csökkenő sorrendben: 845 801 770 762 733 715 715 698
Eredménylista (buborékrendezés, 12 csere):
 1. Dénes Panna    11:38
 2. Antal Máté     11:55
 3. Erdős Bence    11:55
 4. Gál Rita       12:13
 5. Kovács Lili    12:42
 6. Hegedűs Ákos   12:50
 7. Bodnár Zsófi   13:21
 8. Fekete Ádám    14:05
```

> **Új elem: rendezés**
>
> - Beépített rendezés: `list.Sort()` (lista), `Array.Sort(array)` (tömb), növekvő sorrendbe, helyben. A csökkenő sorrendhez utána `list.Reverse()`.
> - A rendezés az eredeti adatot módosítja. Ha az eredeti sorrend is kell, előbb másolj: `List<int> sorted = [.. times];` (3.5).
> - A **medián** a rendezett sor középső eleme; páros elemszámnál a két középső átlaga.
> - Két összetartozó tömböt együtt rendez az `Array.Sort(times, runners)` (3.1). Saját rendezésnél neked kell mindkettőben cserélni.
>
> **Buborékrendezés** (bubble sort): a szomszédos elemeket páronként összehasonlítja, és ha rossz sorrendben vannak, kicseréli őket. Egy kör után a legnagyobb elem a végére „buborékozik”, a következő kör már eggyel rövidebb.
>
> ```csharp
> for (int end = times.Length - 1; end > 0; end--)
> {
>     for (int i = 0; i < end; i++)
>     {
>         if (times[i] > times[i + 1])
>         {
>             (times[i], times[i + 1]) = (times[i + 1], times[i]);   // csere (5.5)
>         }
>     }
> }
> ```
>
> Saját rendezést a gyakorlatban ritkán írunk: a beépített gyorsabb és kipróbált. A buborékrendezés azért hasznos, mert megmutatja, mi történik egy rendezés belsejében.
>
> Bővebben: [List&lt;T&gt;.Sort](https://learn.microsoft.com/dotnet/api/system.collections.generic.list-1.sort)

**Működés:**

1. A nevek és az idők két tömbben (gyűjteménykifejezéssel).
2. Másold az időket listába, rendezd, írd ki; a dobogó az első három elem, a medián a 4. és az 5. átlaga.
3. Fordítsd meg a listát, és írd ki újra.
4. Az eredménylistához másold le mindkét tömböt, és rendezd őket buborékrendezéssel úgy, hogy a cserénél a nevek is cserélődjenek. Számold a cseréket.
5. Az időt perc:másodperc alakban írd ki (`time / 60` és `time % 60`, a másodperc két számjegyen: `:00`).

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A fenti adatok | a minta kimenet; 12 csere |
| A buborékrendezésnél `>` helyett `<` | fordított eredménylista: Fekete Ádám az első |
| A neveket nem cseréled | az idők rendezettek, de rossz név tartozik hozzájuk |
| A rendezés után kiírod az eredeti `times` tömböt | változatlan: a rendezés a másolatokon történt |

**Továbbfejlesztési lehetőségek:**

- Írd meg a minimumkiválasztásos rendezést (10. gyakorló feladat), és hasonlítsd össze a cserék számát.
- Holtversenynél (azonos idő) a versenyzők ábécérendben kövessék egymást.

---

## 6.8 Kockadobás-statisztika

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
| eldöntés | Van-e ilyen? | `found = false` | ha feltétel: `true`, `break` | `found` |
| „mind” | Mind ilyen? | `all = true` | ha **nem** felel meg: `false`, `break` | `all` |
| keresés | Van-e, és hol? | `index = -1` | ha feltétel: `index = i`, `break` | −1 vagy az index |
| kiválasztás | Hol van? (biztosan van) | `i = 0` | `while` amíg nem az | `i` |
| kiválogatás | Melyek azok? | üres lista | ha feltétel: `Add` | új lista |
| másolás | Mindegyik átalakítva | üres lista | `Add(átalakítás)` | új lista |
| gyakoriság | Melyikből hány? | `new int[max + 1]` | `freq[x]++` | tömb |

- A tételek **egymásba építhetők**: feltételes összegzés (csak a nagykorúak), feltételes szélsőérték (csak a csúcsok között, −1 = még nincs), szélsőérték a gyakoriságtömbön (módusz).
- **Üres adatsor:** átlag, szélsőérték és kiválasztás előtt nézd meg, van-e egyáltalán elem.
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

bool hasFull = false;                           // eldöntés: false, találatnál true és kilépés
foreach (int p in points)
{
    if (p == 20)
    {
        hasFull = true;
        break;
    }
}
int firstFail = -1;                             // keresés: -1, találatnál az index és kilépés
for (int i = 0; i < points.Length; i++)
{
    if (points[i] < 10)
    {
        firstFail = i;
        break;
    }
}
Console.WriteLine($"Van teljes pontszám: {hasFull}; első bukás: {(firstFail == -1 ? "nincs" : firstFail + 1 + ". dolgozat")}");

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
```

A program kimenete: `Összeg: 81, megfelelt: 4, legjobb: 20 (4. dolgozat)`, `Van teljes pontszám: True; első bukás: 3. dolgozat`, `Legalább 15 pont, növekvő sorrendben: 15, 18, 20`.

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
bool hasOdd = false;
foreach (int x in b)
{
    if (x % 2 == 1)
    {
        hasOdd = true;
        break;
    }
}
int index = -1;
for (int i = 0; i < b.Length; i++)
{
    if (b[i] > 8)
    {
        index = i;
        break;
    }
}
int k = 0;
while (b[k] < 5)
{
    k++;
}
Console.WriteLine($"A: {hasOdd}");
Console.WriteLine($"B: {index}");
Console.WriteLine($"C: {k}");
```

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
2. **Párosak és páratlanok.** Tölts fel egy 30 elemű tömböt 1 és 100 közötti véletlen számokkal, és válogasd szét őket két listába. Írd ki mindkét listát rendezve, és a két lista elemszámát.
3. **Ingadozás.** Egy hét napi középhőmérséklete a programban van. Melyik két egymást követő nap között volt a legnagyobb a változás, és mennyi (`Math.Abs`)?
4. **Leghosszabb növekvő szakasz.** Egy 20 elemű véletlen számsorban keresd meg a leghosszabb, szigorúan növekvő, egymás utáni elemekből álló szakaszt. Írd ki a kezdetét és a hosszát.
5. **Prímek kiválogatása.** Tölts fel egy 50 elemű tömböt 1 és 200 közötti véletlen számokkal, és válogasd ki a prímeket egy listába az 5.6 `IsPrime` metódusával. Van-e köztük 100-nál nagyobb?
6. **Kiválasztás vagy keresés?** Egy tömbben 20 véletlen szám van 1 és 100 között. Keresd meg az első 7-tel osztható számot (keresés), majd az első olyat, amely nagyobb a tömb legkisebb eleménél (kiválasztás). Miért biztos, hogy a másodiknál van találat? Biztos-e?
7. **Magánhangzóval kezdődik.** Kérj be szavakat üres sorig. Hány szó kezdődik magánhangzóval? Van-e köztük palindrom (4. fejezet, 8. gyakorló feladat)? Válogasd ki a 3 betűnél rövidebb szavakat.
8. **Betűgyakoriság.** Kérj be egy angol nyelvű mondatot, és számold meg a betűk gyakoriságát egy 26 elemű tömbben (az index: `c - 'a'`, kisbetűsítve; ami nem `a`–`z`, kimarad). Írd ki a leggyakoribb betűt, és az összes előforduló betűt a darabszámával.
9. **Összefuttatás.** Két rendezett listából (például két osztály dolgozatpontjai) készíts egyetlen rendezett listát úgy, hogy mindkét listán csak egyszer haladsz végig (két index, mindig a kisebb elem kerül át).
10. **Minimumkiválasztásos rendezés.** Írj metódust, amely egy tömböt úgy rendez, hogy minden lépésben megkeresi a hátralévő rész legkisebb elemét, és az első helyére cseréli. Számold a cseréket, és hasonlítsd össze a buborékrendezéssel (6.7) ugyanazon az adaton.

> **Vizsgaszemmel.**
>
> - **Ismerd fel a tételt:** a konzolos vizsgafeladat kérdései jellemzően egy-egy tételre vezethetők vissza („hány”, „mennyi összesen”, „melyik a legnagyobb”, „volt-e”, „melyik az első”, „írja ki azokat”). Írd a kérdés mellé a tétel nevét, mielőtt kódolsz.
> - **A „nincs ilyen” eset:** ha a feladat azt írja, „ha nincs ilyen, írja ki, hogy …”, az keresés, nem kiválasztás. A −1 vizsgálata nélkül a program rossz eredményt ad vagy leáll.
> - **Szélsőérték kezdőértéke:** az első elem, nem 0. A 0 negatív adatnál (hőmérséklet, eltérés) hibás eredményt ad.
> - **Holtverseny:** ha a feladat nem mondja meg, melyiket kell kiírni, jellemzően az első is jó; ha azt mondja, „az összeset”, akkor előbb a szélsőérték, utána kiválogatás.
> - A LINQ-os megoldás (09–12. fejezet) ugyanezeket a tételeket írja le rövidebben; a gondolkodás ugyanaz.

<!-- pdf-page-break -->

# 07 – Saját típus: osztály és objektum

| | |
|---|---|
| **Témakör** | saját osztály (`class`) külön fájlban; tulajdonság (`{ get; set; }`); példányosítás (`new`), objektuminicializáló; konstruktor; a `ToString` felüldefiniálása (`override`); metódus az osztályban; objektumlista és a programozási tételek; a változó hivatkozást tárol; `struct` és `class`; `null`, `NullReferenceException`; `int?` |
| **Előfeltétel** | 06. fejezet: programozási tételek; 05. fejezet: metódusok; 03. fejezet: lista, érték- és referenciatípus (3.5), párhuzamos listák (3.6) |
| **Törzsfeladatok** | 7.1, 7.2, 7.3, 7.4, 7.5, 7.6 |
| **Becsült idő** | kb. 8 tanóra |
| **Forrás** | a 7.1, 7.2, 7.3 és 7.5 feladat, valamint az 1. gyakorló feladat Molnár Judit Zita feladatai alapján készült |

A 3.6-ban egy autó rendszáma és sebessége két külön listában volt, és könnyű volt összekeverni őket. Ebben a fejezetben saját **típust** készítesz: egy **osztályt** (class), amely egy dolog összes adatát egyben tartja. Egy termék neve, ára és készlete egy **objektumban** (object) van, és a program objektumok listájával dolgozik. Ez a fejezet az osztályt „adattartó dobozként” használja; a 14. fejezetben az objektum maga is vigyáz az adataira.

**Olvasnivaló a fejezethez** (csharptutorial.hu, *Helló C#! Helló Világ!*): [Osztály létrehozása](https://csharptutorial.hu/docs/hellovilag-hellocsharp/5-osztalyok-objektumok/osztaly-letrehozasa/), [Tulajdonságok](https://csharptutorial.hu/docs/hellovilag-hellocsharp/5-osztalyok-objektumok/tulajdonsagok/), [Konstruktor, példányosítás](https://csharptutorial.hu/docs/hellovilag-hellocsharp/5-osztalyok-objektumok/metodusok-konstruktor-peldanyositas/), [Az object osztály három felüldefiniálható metódusa](https://csharptutorial.hu/docs/hellovilag-hellocsharp/5-osztalyok-objektumok/az-object-osztaly-harom-feluldefinialhato-metodusa/).

---

## 7.1 Két termék

**Cél:** egy raktárprogram két termék adatait kéri be: név, egységár, készlet, szállító. Utána kiírja, melyik a drágább és mennyivel, melyikből kell rendelni (amelyikből 5-nél kevesebb van), és hogy ugyanaz-e a két termék szállítója (kis- és nagybetűtől függetlenül).

**Minta kimenet:**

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

> **Új elem: egy osztály, egy fájl**
>
> Minden osztály a saját fájljába kerül, a fájl neve az osztály neve (`Product.cs`). Visual Studióban: *Solution Explorer → jobb klikk a projekten → Add → Class…*, a név `Product`.
>
> - A fájl első sora itt is `#nullable disable`. Nélküle minden szöveges tulajdonságra figyelmeztetést kapsz: `CS8618: Non-nullable property 'Name' must contain a non-null value when exiting constructor.`
> - A Visual Studio a fájlba jellemzően egy `namespace ProjektNeve` sort (névteret) és az osztály elé `internal` szót is ír. A jegyzet mintái névtér nélkül készülnek: töröld a `namespace` sort (és ha kapcsos zárójeles, a hozzá tartozó zárójeleket). Ha meghagyod, a `Program.cs` elejére (a `#nullable disable` után) kell egy `using ProjektNeve;` sor, különben a `Product` nevet a fordító nem találja: `CS0246: The type or namespace name 'Product' could not be found`.
> - Az `internal` maradhat: a projekten belül ugyanúgy elérhető.

**Működés:**

1. Készítsd el a `Product` osztályt a fenti négy tulajdonsággal, külön fájlban.
2. A `Program.cs`-ben írj `Product ReadProduct(int number)` metódust: bekéri egy termék adatait (az árat és a készletet a `ReadInt` metódussal, 5.1), és egy új `Product` objektumot ad vissza (`return new Product { … };`).
3. Hívd meg kétszer, és az objektumok tulajdonságaival válaszolj a kérdésekre. Ha az árak egyformák, azt írd ki.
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
- Nézz utána a `record` típusnak (`record Product(string Name, int UnitPrice);`): mit ír ki a `Console.WriteLine` egy `record` objektumra, és mit ad két egyforma adatú `record` összehasonlítása `==`-vel? (9. gyakorló feladat)

---

## 7.2 Égitestek

**Cél:** a Naprendszer néhány égitestjének adatai (név, ami körül kering, keringési távolság km-ben, átmérő km-ben) a programban vannak. A program kiírja az égitestek számát és átlagos átmérőjét, a legnagyobb égitestet minden adatával, a bolygókat (a Nap körül keringőket), végül bekéri egy égitest nevét, és megszámolja, hány égitest kering körülötte a listában.

**Minta kimenet:**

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
> - Ha az osztálynak van paraméteres konstruktora, a paraméter nélküli `new CelestialBody { … }` már nem működik (szintén `CS7036`). Válassz: konstruktor vagy inicializáló. A 08. fejezetben mindkettőt látod.
> - A **távolság** `long`: a Neptunusz 4,5 milliárd km-re van, ez nem fér el `int`-ben (legfeljebb kb. 2,1 milliárd).
>
> Bővebben: [Konstruktorok](https://learn.microsoft.com/dotnet/csharp/programming-guide/classes-and-structs/constructors)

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
3. Egy ciklusban: az átmérők összegzése és a legnagyobb átmérőjű **objektum** (6.5: a szélsőérték maga az objektum, kezdőértéke az első).
4. Kiválogatással írd ki a bolygók nevét, végül a bekért névre végezz megszámlálást (kisbetűsítve).

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A fenti adatok, `Jupiter` | 17 égitest, átlag 24 763 km; 8 bolygó; 4 hold |
| `Vénusz` | `A listában 0 égitest kering körülötte.` |
| A `ToString` nélkül | `A legnagyobb: CelestialBody` |
| `new CelestialBody("Merkúr", "Nap")` | fordítási hiba: `CS7036: There is no argument given that corresponds to the required parameter 'distance'…` |
| A távolság `int` | fordítási hiba a Szaturnusznál, az Uránusznál és a Neptunusznál: a szám nem fér el `int`-ben |

**Továbbfejlesztési lehetőségek:**

- Írd ki a Jupiter holdjait távolság szerint növekvő sorrendben (a 6.7 buborékrendezése objektumlistán: a `Distance` alapján hasonlíts, és az objektumokat cseréld).
- Melyik hold kering a bolygójához a legközelebb?

---

## 7.3 Iskolai pályázat

**Cél:** egy városi pályázaton iskolák versenyeznek. Az iskolák pontszáma: létszám / 100 + tanulmányi átlag + 2 × matematikaátlag + 3 × informatikaátlag. A program kiírja az iskolák pontszámát táblázatosan, majd a nyertest. Ha holtverseny van, minden nyertest kiír, és azt is, mennyit kap egy iskola, ha az 1 000 000 Ft-os díjon egyenlően osztoznak.

**Minta kimenet:**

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
> - A számolás egy helyen van; ha a képlet változik, csak itt kell átírni.

> **Jó tudni: számított tulajdonság.** Ha a metódus csak egy értéket számol a tulajdonságokból, tulajdonságként is leírhatod, `=>` jellel:
>
> ```csharp
> public double Score => Students / 100.0 + Average + 2 * MathAverage + 3 * ItAverage;
> ```
>
> Ilyenkor zárójel nélkül használod, mint bármelyik tulajdonságot: `school.Score`. Ha mégis zárójelet írsz (`school.Score()`), a fordító `CS1955` hibát ad (*Non-invocable member 'School.Score' cannot be used like a method*). A két alak ugyanazt az eredményt adja; a 08. fejezettől a számított tulajdonság a gyakoribb.

**Működés:**

1. Készítsd el a `School` osztályt (név, létszám, három átlag) és a `Score()` metódust.
2. Hozd létre a listát objektuminicializálókkal (a fenti táblázat).
3. Egy ciklusban írd ki a táblázatot, és keresd meg a legnagyobb pontszámot.
4. Kiválogatással gyűjtsd ki a legnagyobb pontszámú iskolák nevét, és írd ki őket. Holtversenynél a díj megosztását is.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A fenti adatok | két nyertes, 30,50 ponttal; 500 000 Ft iskolánként |
| A Platán informatikaátlaga 4,25 | egy nyertes (Tölgyfa Gimnázium), nincs holtverseny-sor |
| A képletben `Students / 100` | egész osztás: a Szélmalom 29,25 pontot kap a 29,75 helyett |

A valós számok `==` összehasonlítása kockázatos (5.3). Itt működik, mert az adatok negyedekre végződnek, és ezeket a `double` pontosan ábrázolja. Általános esetben az eltérés abszolút értékét hasonlítsd egy kis számhoz.

**Továbbfejlesztési lehetőségek:**

- Írd ki az iskolákat pontszám szerint csökkenő sorrendben (2. gyakorló feladat).
- Az önkormányzat a matematika súlyát is változtatni akarja: a `Score` kapja meg paraméterként a két súlyt.

---

## 7.4 Ugyanaz vagy másik?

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

Point a = new() { X = 1, Y = 2 };
Point b = a;
b.X = 5;
Console.WriteLine($"5. {a.X} {b.X}");

Product nothing = null;
Console.WriteLine($"6. {nothing == null}");

int? weight = null;
Console.WriteLine($"7. {weight.HasValue}");
weight = 70;
Console.WriteLine($"8. {weight.HasValue} {weight}");

static void Restock(Product product, int amount)
{
    product.Stock += amount;
}
```

A `Product` osztály (`Name`, `UnitPrice`, `Stock`) és a `Point` struktúra külön fájlban van:

```csharp
#nullable disable
struct Point
{
    public int X { get; set; }
    public int Y { get; set; }
}
```

> **Új elem: a változó hivatkozást tárol; `struct`, `null`**
>
> - Az osztály **referenciatípus** (3.5): a `Product same = pen;` nem másol objektumot, hanem a második változó is ugyanarra az objektumra mutat. Amit az egyiken át módosítasz, a másikon át is látszik. Ugyanez igaz a listában tárolt objektumra és a metódusnak átadott objektumra (5.5).
> - Két objektum `==` összehasonlítása azt nézi, **ugyanaz** az objektum-e, nem azt, hogy egyformák-e az adataik.
> - A `struct` (struktúra) majdnem olyan, mint az osztály, de **értéktípus**: az értékadás az egész adatot lemásolja, mint egy `int`-nél. Kis, összetartozó adatokra (pont, szín, dátum) való. A `DateTime` és a `TimeOnly` is struktúra. Ebben a jegyzetben saját típusnak szinte mindig osztályt készítünk.
> - A `null` azt jelenti: a változó nem mutat semmilyen objektumra. Osztály típusú változó lehet `null`; ha ilyenkor egy tulajdonságát kérdezed (`nothing.Name`), a program leáll: `NullReferenceException: Object reference not set to an instance of an object.`
> - Struktúra és `int` nem lehet `null` (`Point p = null;` fordítási hiba: `CS0037`). Ha mégis jelezni kell, hogy „nincs érték”, a típus után `?` kerül: `int? weight = null;`. A `HasValue` megmondja, van-e értéke.
>
> Bővebben: [Struktúrák](https://learn.microsoft.com/dotnet/csharp/language-reference/builtin-types/struct), [Null értékű értéktípusok](https://learn.microsoft.com/dotnet/csharp/language-reference/builtin-types/nullable-value-types), [Null típus](https://csharptutorial.hu/docs/hellovilag-hellocsharp/5-osztalyok-objektumok/null-tipus/)

**Működés:**

1. Írd le a nyolc tippedet indoklással.
2. Készítsd el a projektet (`Product.cs`, `Point.cs`, `Program.cs`), és futtasd. Ahol tévedtél, olvasd el újra az „Új elem” dobozt.
3. Írd a `Console.WriteLine($"6. …")` sor után: `Console.WriteLine(nothing.Name);`. Mi történik?

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A program | `1. 0`, `2. True False`, `3. 350`, `4. 20`, `5. 1 5`, `6. True`, `7. False`, `8. True 70` |
| `nothing.Name` kiírása | `NullReferenceException` |
| `Point p = null;` | fordítási hiba: `CS0037: Cannot convert null to 'Point' because it is a non-nullable value type` |
| A `Point` elé `struct` helyett `class` | `5. 5 5`: osztálynál a két változó ugyanarra az objektumra mutat |

**Továbbfejlesztési lehetőségek:**

- Írj `Product Copy(Product original)` metódust, amely új objektumot ad vissza ugyanazokkal az adatokkal. Ellenőrizd, hogy a másolat módosítása nem hat az eredetire.
- Írj `bool SameData(Product a, Product b)` metódust, amely az adatokat hasonlítja össze.

---

## 7.5 Árukészlet

**Cél:** egy papírbolt tíz termékének neve a programban van; az egységár (200–2000 Ft), a készlet (0–50 db) és a szállító (négy cég közül) véletlen, 2033-as maggal. A program kiírja a termékeket, a legolcsóbbat, az átlagárat, bekér egy szállítót, és megmondja, hány termék származik tőle. Végül kilistázza, miből kell rendelni (5 db alatti készlet), mennyit (a készlet 15 db-ra egészüljön ki), és kitől.

**Minta kimenet:**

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
3. Írd ki a listát (`Console.WriteLine(product)`), majd: legolcsóbb, átlagár, megszámlálás a bekért szállítóra, végül kiválogatás a `NeedsOrder` alapján.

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

## 7.6 Könyvtár

**Cél:** egy iskolai könyvtár kis programja. A könyvek (cím, szerző, kiadás éve) a programban vannak. Menüből választható: a könyvek listája sorszámmal és állapottal; kölcsönzés sorszám alapján; visszahozás; statisztika (hány könyv van kint és bent, melyiket kölcsönözték a legtöbbször); kilépés. Kikölcsönzött könyvet nem lehet újra kikölcsönözni, és csak kikölcsönzött könyvet lehet visszahozni.

**Minta kimenet** (részlet):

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
3. A `Program.cs`-ben a lista és a menü: `do`–`while` ciklus, benne `switch` utasítás. A sorszámot a `ReadInt` kéri be (1-től a könyvek számáig), a könyv a `books[sorszám - 1]`.
4. A statisztika egy ciklusban: megszámlálás (kint lévők) és szélsőérték (legtöbbször kölcsönzött). Ha még senki nem kölcsönzött, azt írd ki.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Kölcsönzés: 2, 2; visszahozás: 5; kölcsönzés: 5, 1; lista; statisztika | a fenti kimenet |
| Elsőre a statisztika | `Kint van: 0 könyv, bent: 6`, `Még senki nem kölcsönzött.` |
| A `Borrow`-ban nincs `if (IsBorrowed)` vizsgálat | ugyanaz a könyv többször is „kikölcsönözhető”, a számláló minden alkalommal nő |
| Sorszám: `7` vagy `0` | a `ReadInt` újra kér |

**Továbbfejlesztési lehetőségek:**

- Új menüpont: keresés a szerző nevének részletére (`Contains`), a találatok sorszámmal (10. gyakorló feladat).
- A könyvtár tárolja, ki kölcsönözte a könyvet (`Reader` tulajdonság), és egy olvasó legfeljebb két könyvet vihet el egyszerre.

---

## Összefoglalás

- Osztály: saját típus, külön fájlban, első sora `#nullable disable`. Tulajdonság: `public string Name { get; set; }`.
- Objektum: `new`. Inicializálóval: `new() { Name = "toll", Stock = 10 }`; konstruktorral: `new Book("Tüskevár", "Fekete István", 1957)`.
- Konstruktor: az osztály nevét viseli, nincs visszatérési típusa, a paramétereit a tulajdonságokba írja.
- `public override string ToString()`: az objektum szöveges alakja; a `Console.WriteLine(obj)` ezt hívja.
- Az osztály metódusa (nem `static`) az objektum saját adataival dolgozik: `school.Score()`, `book.Borrow()`.
- Objektumlista: `List<Product>`, és rajta a 06. fejezet minden tétele; szélsőértéknél az objektumot jegyezd meg.
- Az objektumváltozó hivatkozás: az értékadás nem másol, a `==` azt nézi, ugyanaz-e az objektum. A `struct` értéktípus, másolódik.
- `null`: nincs objektum; tagjának elérése `NullReferenceException`. Értéktípusnál `int?` jelzi, hogy hiányozhat az érték.

A fejezet mintái egy programban (a `Pet` osztály a `Pet.cs` fájlban):

```csharp
#nullable disable
class Pet                                              // osztály: saját típus
{
    public string Name { get; set; }                   // tulajdonságok
    public int Age { get; set; }

    public Pet(string name, int age)                   // konstruktor
    {
        Name = name;
        Age = age;
    }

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

Előbb gondold végig papíron, utána futtasd le. A blokkok osztályai (`Counter`, `Pet`, `PointS`, `PointC`) a kód alatt állnak; a `Program.cs` végén is lehetnek, a felső szintű utasítások után.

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
PointS p = new() { X = 1 };
PointS q = p;
q.X = 5;
PointC r = new() { X = 1 };
PointC s = r;
s.X = 5;
Console.WriteLine($"A: {p.X} {r.X}");
PointC t = null;
Console.WriteLine($"B: {t == null}");
int? missing = null;
Console.WriteLine($"C: {missing.HasValue} {missing == null}");

struct PointS
{
    public int X { get; set; }
}
class PointC
{
    public int X { get; set; }
}
```

## Kapott program: bevásárlókosár

A `ch07-shopping-cart.cs` fájl a jegyzet `given-programs` mappájában van. Készíts új projektet, a program szövegét másold a `Program.cs` fájlba, és futtasd le, mielőtt bármit átírsz. Itt az osztály kivételesen a `Program.cs` végén áll, hogy a program egy fájlban legyen.

```csharp
// Kapott program a 7. fejezethez: bevásárlókosár.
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
2. **Pályázat sorrendben.** A 7.3 iskoláit írd ki pontszám szerint csökkenő sorrendben (buborékrendezés az objektumlistán, 6.7).
3. **Holdak sorrendben.** A 7.2 égitestjei közül válogasd ki a Jupiter holdjait egy új listába, rendezd távolság szerint, és írd ki őket.
4. **Készletérték.** A 7.5 termékeihez írj `int StockValue()` metódust (egységár × készlet). Melyik termék készlete ér a legtöbbet? Szállítónként mennyi a készlet értéke? (Szállítónként: a szállítók tömbjén menj végig, és mindegyikre összegezz.)
5. **Diákok jegyei.** Készíts `Student` osztályt névvel és a jegyek listájával (`List<int> Grades { get; set; } = [];`), és `double Average()` metódussal. Hozz létre négy diákot jegyekkel, és írd ki a legjobb átlagút. Mi történik, ha egy diáknak nincs jegye?
6. **Dobókocka.** Készíts `Die` osztályt: `Sides` tulajdonság (alapból 6), `int Roll()` metódus, amely dob és meg is jegyzi a dobást (`LastRoll`), és `int RollCount` számláló. Dobj egy 6 és egy 20 oldalú kockával 10-10-szer.
7. **Pontok.** Készíts `Point` struktúrát (`X`, `Y`) és `double DistanceFromOrigin()` metódust (`Math.Sqrt`). Tölts fel egy listát 10 véletlen ponttal (−10 és 10 között), és add meg az origótól legtávolabbi pontot.
8. **Névjegyek.** Készíts `Contact` osztályt (név, telefon, e-mail). A program kérjen be egy névrészletet, és írja ki az összes olyan névjegyet, amelynek nevében ez szerepel (kis- és nagybetűtől függetlenül); ha nincs találat, azt.
9. **Osztály vagy record?** Írd meg a `Product` típust `record`-ként is (`record ProductRecord(string Name, int UnitPrice);`). Hozz létre két egyforma adatú objektumot mindkét típusból, és írd ki a `==` eredményét és az objektumot magát. Mi a különbség?
10. **Könyvtár, folytatás.** A 7.6 programját egészítsd ki keresés menüponttal (szerző nevének részlete), és a lista mutassa, hányszor kölcsönözték az egyes könyveket.

> **Vizsgaszemmel.**
>
> - **Egy sor = egy objektum:** a konzolos vizsgafeladat jellemzően egy adatfájl soraiból készít objektumlistát (08. fejezet). Az osztály tulajdonságai a fájl oszlopai, megfelelő típussal (szám `int` vagy `double`, igen/nem `bool`).
> - **Beszédes nevek:** az osztály neve egyes számú főnév (`Book`), a lista neve többes számú (`books`), a ciklusváltozó egyes számú (`book`).
> - **`ToString` már az elején:** ha megvan, egyetlen sorral kiírhatsz egy objektumot, és hibakereséskor is látod az adatait.
> - **Szélsőértéknél az objektum:** a legnagyobb értéket adó objektumot jegyezd meg, ne csak az értéket; a feladat jellemzően a hozzá tartozó többi adatot is kéri.

<!-- pdf-page-break -->

# 08 – Fájlkezelés: adatok beolvasása és mentése

| | |
|---|---|
| **Témakör** | szövegfájl beolvasása (`StreamReader`, `File.ReadAllLines`); a `data` mappa és a relatív útvonal; sor darabolása (`Split`) és átalakítása; objektumlista fájlból; tizedesjel és területi beállítás; dátum és idő (`DateTime`, `TimeSpan`); fájlba írás és hozzáfűzés (`StreamWriter`); karakterkódolás |
| **Előfeltétel** | 07. fejezet: saját osztály, tulajdonság, objektumlista; 06. fejezet: programozási tételek ciklussal; 04. fejezet: `Split`, `Trim`; 03. fejezet: `List<T>` |
| **Törzsfeladatok** | 8.1, 8.2, 8.3, 8.5, 8.6 |
| **Becsült idő** | kb. 10 tanóra |
| **Forrás** | a 8.7 feladat Molnár Judit Zita feladata alapján készült |

Eddig minden adatot a billentyűzetről kértél be, vagy beírtál a programba. Egy valódi program adatai fájlban vannak: a program elindul, beolvassa őket, dolgozik velük, és az eredményt gyakran fájlba is menti. Ebben a fejezetben ezt a három lépést tanulod meg. A vizsgafeladatok konzolos része jellemzően ezzel kezdődik: ha a beolvasás nem megy, a többi részfeladathoz hozzá sem tudsz kezdeni.

A fejezet feladataiban a kérdésekre még **ciklussal** válaszolsz (összegzés, megszámlálás, szélsőérték: 06. fejezet). A következő fejezetekben ugyanezeket a kérdéseket LINQ-val egy sorban írod majd le; ahhoz viszont már biztos kézzel kell beolvasnod.

**Olvasnivaló a fejezethez** (csharptutorial.hu, *Helló C#! Helló Világ!*): [Fájlkezelés bevezető](https://csharptutorial.hu/docs/hellovilag-hellocsharp/9-fajl-es-konyvtar-kezeles/fajlkezeles-bevezeto/), [Szöveges fájlkezelés](https://csharptutorial.hu/docs/hellovilag-hellocsharp/9-fajl-es-konyvtar-kezeles/szoveges-fajlkezeles-textreader-es-writer-segitsegevel/), [Fájlok kezelése](https://csharptutorial.hu/docs/hellovilag-hellocsharp/9-fajl-es-konyvtar-kezeles/fajlok-kezelese/), [Encoding](https://csharptutorial.hu/docs/hellovilag-hellocsharp/9-fajl-es-konyvtar-kezeles/encoding/), [Dátumok kezelése, formázása](https://csharptutorial.hu/docs/hellovilag-hellocsharp/3-alkalmazaskeszites-alapjai/datumok-kezelese-formazasa/), [Globalizáció](https://csharptutorial.hu/docs/hellovilag-hellocsharp/3-alkalmazaskeszites-alapjai/globalizacio/).

**A minta kimenetekről.** A keretes blokk azt mutatja, ami a konzolon megjelenik. «Így» jelöljük, amit **te** gépelsz be. A kiírásnak nem kell betűre egyeznie, de a számoknak és a neveknek igen.

**Az adatfájlok.** A fejezet minden fájlja a jegyzet `data` mappájában van. A nevek kitaláltak, az adatok véletlenszerűek; néhány sort szándékosan úgy állítottunk be, hogy a tipikus hibák kiderüljenek (a `data\README.md` felsorolja, melyik sor mit tesztel).

---

## 8.1 Kórustagok

**Cél:** az iskolai kórus névsora a `choir.txt` fájlban van, soronként egy névvel. A program beolvassa a neveket egy listába, kiírja, hányan vannak, és sorszámozva felsorolja őket.

**Minta kimenet:**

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
3. Írd ki, hány tagja van a kórusnak (a lista `Count` tulajdonsága).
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

---

## 8.2 Vízhőmérséklet

**Cél:** a strand úszómestere július első három hetében minden reggel megmérte a tó vizének hőmérsékletét. A `pool-temperatures.txt` első sora egy cím, utána soronként egy mérés áll, tizedes**ponttal**. A program kiírja a címet, a mérések számát, az átlagot, a legalább 24 fokos reggelek számát és a legmelegebb reggelt.

**Minta kimenet:**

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
5. Az átlagot és a hőmérsékletet egy tizedesjegyre írd ki: `{average:F1}`.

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

## 8.3 Társasjátékok

**Cél:** a társasjátékklub nyilvántartása a `boardgames.csv` fájlban van. Egy sor egy játék: cím, legkevesebb és legtöbb játékos, játékidő percben, ár forintban, értékelés. A program a sorokból **objektumokat** készít, és öt kérdésre válaszol.

A fájl eleje:

```text
Cim,MinFo,MaxFo,Perc,Ar_Ft,Ertekeles
Kincses Sziget,2,4,45,8990,7.8
Sárkányvadászok,1,5,60,13990,8.4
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
> A kapcsos zárójeles rész az **objektuminicializáló** (object initializer, 7.1): a `new` után rögtön értéket ad a felsorolt tulajdonságoknak. A `parts` tömb elemei szövegek; ami szám, azt át kell alakítani (`int.Parse`, `double.Parse`).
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

## 8.4 Piaci árak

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
> A darabolás az osztályba is kerülhet: a konstruktor (7.2) megkapja a fájl egy sorát, és maga szedi szét.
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
> A pénzösszegeket **`decimal`** típusban tároljuk: a `double` a tizedes törteket csak közelítőleg ábrázolja, a `decimal` pontosan. A `decimal` literál végére `m` betű kerül: `899.5m`.
>
> Bővebben: [decimal típus](https://learn.microsoft.com/dotnet/csharp/language-reference/builtin-types/floating-point-numeric-types), [konstruktor](https://learn.microsoft.com/dotnet/csharp/programming-guide/classes-and-structs/constructors)

**Működés:**

1. Készíts `MarketItem` osztályt: `Name`, `Unit` (mértékegység), `Price` (`decimal`), `IsOrganic` (`bool`: a negyedik mező `igen` vagy `nem`). A konstruktor egy sort kap.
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
- A konstruktor dobjon érthető hibát, ha a sorban nem négy mező van: `throw new FormatException($"Hibás sor: {line}");`.

---

## 8.5 Szerszámkölcsönző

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
> DateTime returned = DateTime.Parse("2026-10-19");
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
2. Az osztály két **számított tulajdonságot** is kap (07. fejezet): `Days` (a megkezdett napok száma) és `Fee` (a fizetendő díj). Gondold végig: ha valaki még aznap visszahozza az eszközt, a két dátum különbsége 0 nap, pedig egy napot fizet.
3. Olvasd be a fájlt egy `List<Rental>` listába.
4. Válaszolj az 1–5. kérdésre: a kölcsönzések száma; az összes bevétel; a leghosszabb kölcsönzés (holtversenynél az első); hány eszközt adtak ki októberben; mely eszközöket hozták vissza szombaton vagy vasárnap.
5. A 6. kérdésnél a felhasználó megad egy napot; a program felsorolja, mely eszközök voltak aznap kölcsönben (a kiadás és a visszahozás napját is beleértve). Ha egy sem: `Ezen a napon minden eszköz bent volt.` A bemenetet `DateTime.TryParse` ellenőrizze; ha nem dátum: `Ez nem dátum.`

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

- Írd ki, melyik eszközfajta hozta a legtöbb bevételt.
- Írd ki, a hét melyik napján adták ki a legtöbb eszközt (egy hételemű tömb számlálónak; az index: `(int)date.DayOfWeek`).
- Hány napig állt a raktárban a láncfűrész két kölcsönzés között?

---

## 8.6 Mentés fájlba

**Cél:** a klub pénztárosa a 8.3 feladat nyilvántartásából külön fájlt kér a legfeljebb 8000 Ft-os játékokról, ugyanabban a formában, mint az eredeti. A program minden futásáról egy sort jegyez a `log.txt` naplóba is.

**Minta kimenet:**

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
> - A `using` itt is ugyanaz, mint a 8.1 feladatban: gondoskodik a fájl bezárásáról. Íráskor ez nem kényelmi kérdés. A `StreamWriter` előbb a memóriában gyűjti a sorokat, és csak bezáráskor írja ki mindet. `using` nélkül a fájl üres maradhat (próbáld ki!).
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

1. Új projektet készíts; a `Game` osztályt és a beolvasást a 8.3 feladatból vedd át. A fejlécsort most ne dobd el, hanem tedd el egy változóba.
2. A három fájl útvonala és az árhatár legyen konstans. A mappa külön konstans, a fájlnevek hozzáfűzve: `const string DataFolder = "..\\..\\..\\data\\";`.
3. Írd a `budget-games.csv` fájlba a fejlécet, majd a legfeljebb 8000 Ft-os játékokat, ugyanolyan sorrendben és formában, mint az eredeti fájlban. Közben számold, hány játékot mentettél.
4. A `log.txt` fájl végére fűzz egy sort: a futás időpontja (`DateTime.Now`), az árhatár és a mentett játékok száma.
5. Írd ki a konzolra, hány játékot olvastál be, és hányat mentettél.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Futtatás | 16 beolvasva, 7 mentve |
| A `budget-games.csv` megnyitva | fejléc és 7 sor; az Erdei Ösvény (pontosan 8000 Ft) benne van, a Gyémántbánya (8001 Ft) nincs |
| Az értékelés a fájlban | `6.5`, ponttal; minden sorban 6 mező |
| A programot háromszor futtatod | a `budget-games.csv` ugyanaz marad (felülírás), a `log.txt` három soros (hozzáfűzés) |
| A `budget-games.csv` fájlt adod meg a 8.3 programjának | hibátlanul beolvassa: 7 játék |
| Az `append: true` paramétert kitörlöd | a `log.txt` mindig egysoros |
| A mentésnél elhagyod a `using` szót (`StreamWriter writer = new(TargetFile);`) | a fájl létrejön, de üres maradhat |

**Továbbfejlesztési lehetőségek:**

- Az árhatárt a felhasználó adja meg; a fájl neve tartalmazza a határt (`games-under-8000.csv`).
- A mentett fájl új, hetedik oszlopot kap: az egy játékosra jutó ár a legnagyobb létszámnál, egész forintra kerekítve.
- A program a végén olvassa vissza a mentett fájlt, és írja ki, hány sora van (`File.ReadAllLines`).

---

## 8.7 Hívásnapló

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

**Működés:**

1. Készíts `Call` osztályt: `Number`, `Start`, `End`. A számolást számított tulajdonságok végzik: `Duration` (időtartam), `BilledMinutes` (megkezdett percek), `IsPeak` (csúcsidős-e), `Type` (`mobil`, `budapesti` vagy `vidéki`), `MinuteRate` (percdíj), `Fee` (a hívás díja). A díjak `decimal` típusúak.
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
- Melyik számot hívták a legtöbbször? (Segít egy második lista a már látott számokról; a 12. fejezetben erre jobb eszközt kapsz.)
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
- Ami a fájlból kiszámítható (napok száma, díj), azt nem tároljuk külön, hanem számított tulajdonság adja.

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

## Kapott program: túranapló

A `ch08-hikes.cs` fájl a jegyzet `given-programs` mappájában van, a hozzá tartozó `hikes.txt` a `data` mappában. Készíts új projektet, a program szövegét másold a `Program.cs` fájlba, és futtasd le, mielőtt bármit átírsz.

```csharp
// Kapott program a 08. fejezethez: túranapló. Egy túra adatai három sorban állnak.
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
10. **Saját adatfájl.** Készíts saját CSV-fájlt legalább 10 sorral és 4 mezővel egy téged érdeklő témáról (filmek, játékok, edzések). Írj hozzá osztályt, beolvasást és három kérdést.

> **Vizsgaszemmel.** A vizsgafeladatok konzolos része jellemzően azzal indul, hogy egy kapott szövegfájlt be kell olvasnod egy saját osztály példányainak listájába. A többi részfeladat erre a listára épül.
>
> - **Legyen rutin a beolvasás:** `data` mappa, relatív útvonal, fejléc átugrása, `Split`, átalakítás, lista.
> - **Előbb nézd meg a fájlt:** mielőtt kódot írsz, nyisd meg, és nézd meg az elválasztót, a fejlécet és a tizedesjelet.
> - **Ellenőrizd az elemszámot:** beolvasás után rögtön írasd ki a lista elemszámát, és vesd össze a fájl sorainak számával. Ha egyezik, mehetsz tovább.
> - **Fájlba írás:** gyakori záró részfeladat. A kért fájlnevet és a sorok formáját betűre tartsd be, mert a javító a fájlt nézi meg.

<!-- pdf-page-break -->

# 09 – LINQ 1.: lambda, megszámlálás, összegzés, szélsőérték

| | |
|---|---|
| **Témakör** | mi a LINQ; lambdakifejezés; megszámlálás (`Count`), összegzés (`Sum`), átlag (`Average`), szélsőérték (`Min`, `Max`, `MinBy`, `MaxBy`); szűrés az összesítés előtt (`Where`); üres sorozat; számított kifejezés a lambdában |
| **Előfeltétel** | 08. fejezet: CSV-fájl beolvasása objektumlistába; 07. fejezet: saját osztály, `ToString()`; 06. fejezet: megszámlálás, összegzés, szélsőérték ciklussal |
| **Törzsfeladatok** | 9.1, 9.2, 9.3, 9.4, 9.6 |
| **Becsült idő** | kb. 10 tanóra |

A 06. fejezetben megtanultad a programozási tételeket (más néven nevezetes algoritmusokat): megszámlálás, összegzés, szélsőérték-kiválasztás. Mindegyik ugyanarra a sémára épül: kezdőérték, ciklus, feltétel, frissítés. A 08. fejezet feladataiban ezeket már objektumlistán használtad, és észrevehetted, hogy újra meg újra ugyanazt a négy-öt sort írod le.

A **LINQ** (Language Integrated Query, nyelvbe épített lekérdezés) ezeket a ciklusokat készen adja. Neked csak azt kell megmondanod, **mit** keresel; azt, hogy **hogyan** kell végigmenni a listán, a LINQ tudja. A „hány vonat késett?” kérdésből egyetlen sor lesz:

```csharp
int late = trains.Count(t => t.Delay > 0);
```

A LINQ nem új tudás a tételek helyett, hanem rövidebb írásmód ugyanarra. Ha egy LINQ-sor eredményében bizonytalan vagy, írd meg mellé ciklussal is: a két számnak egyeznie kell. Aki adatbázis-kezelést tanult, annak ismerős lesz: a LINQ a listákon azt tudja, amit az SQL a táblákon. A fejezet végén táblázat mutatja a három írásmódot egymás mellett.

A LINQ-t öt fejezetben tanulod meg, ugyanabban a sorrendben, ahogy a tételeket:

| Fejezet | Miről szól? | Tipikus kérdés |
|---|---|---|
| 09 | megszámlálás, összegzés, átlag, szélsőérték | Hány? Mennyi összesen? Melyik a legnagyobb? |
| 10 | eldöntés, kiválasztás, keresés | Van-e? Mind olyan? Melyik az első? Nincs ilyen? |
| 11 | kiválogatás, leképezés, rendezés | Melyek azok? Milyen sorrendben? Az első három? |
| 12 | csoportosítás és szótár | Kategóriánként hány? Melyik kategória a legnagyobb? |
| 13 | vizsgaszintű feladatsorok | minden együtt |

**Olvasnivaló a fejezethez** (csharptutorial.hu, *Helló C#! Helló Világ!*): [Lambdakifejezések](https://csharptutorial.hu/docs/hellovilag-hellocsharp/8-nyelvi-szolgaltatasok/lambda-kifejezesek/), [LINQ bevezető](https://csharptutorial.hu/docs/hellovilag-hellocsharp/8-nyelvi-szolgaltatasok/linq-bevezeto/), [LINQ alap műveletek](https://csharptutorial.hu/docs/hellovilag-hellocsharp/8-nyelvi-szolgaltatasok/linq-alap-muveletek/), [Legkisebb, legnagyobb elem kiválasztása](https://csharptutorial.hu/docs/hellovilag-hellocsharp/7-algoritmusok/legkisebb-legnagyobb-elem-kivalasztasa/).

**A fejezet adatfájlja.** A 9.1–9.5 feladat (és az egész 10. fejezet) a `trains.csv` fájllal dolgozik: egy pályaudvarról egy napon induló 51 vonat adatai, indulási idő szerint rendezve. A járatszámok, az adatok kitaláltak.

```text
Jaratszam,Tipus,Celallomas,Indulas,Vagany,Kocsik,Utasok,Jegyar_Ft,Keses_perc
EC824,nemzetközi,Pozsony,05:05,1,7,377,8400,0
IC774,InterCity,Sopron,05:32,10,9,455,4990,0
```

A típus négyféle lehet: `személy`, `gyors`, `InterCity`, `nemzetközi`. A jegyár a teljes útra szól, a késés az indulás késése percben (0, ha pontosan indult).

Minden feladathoz új projektet készíts, és a beolvasást **írd meg újra**, ne másold: mire a fejezet végére érsz, fejből fog menni.

---

## 9.1 Hány vonat késett?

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
>     if (train.Delay > 0) late++;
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
> bool IsLate(Train t)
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
2. Írd felül a `ToString()` metódust; a 9.3 feladattól használni fogod. Például: `EC955 (nemzetközi) Kolozsvár, 06:17, 5. vágány, 8 kocsi, 371 utas, késés: 47 perc`.
3. Olvasd be a `trains.csv` fájlt egy `List<Train>` listába (8.3 feladat), és írd ki a járatok számát.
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

---

## 9.2 Utasok és kocsik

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

1. Új projekt; a `Train` osztály és a beolvasás ugyanaz, mint a 9.1 feladatban.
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
- Írd ki, a járatok hány százaléka indult késve (a 9.1 számából és a lista elemszámából, egy tizedesjegyre).

---

## 9.3 A nap rekordjai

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
> **Holtverseny.** Ha több elem is a legnagyobb, a `MaxBy` az **elsőt** adja vissza közülük (ugyanúgy, mint a `>` jellel írt ciklus). Hogy hány ilyen van, azt a `Count` mondja meg: `trains.Count(t => t.Delay == maxDelay)`.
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

---

## 9.4 Csak az InterCity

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
>     if (train.Type == "InterCity") icPassengers += train.Passengers;
> }
> ```
>
> A `Count` az egyetlen, amely a feltételt maga is fogadja: a `trains.Count(t => t.Delay > 5)` és a `trains.Where(t => t.Delay > 5).Count()` ugyanazt adja. A rövidebbet használd.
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
> A 10. fejezetben erre az `Any` metódust fogod használni.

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

---

## 9.5 Kihasználtság és bevétel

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
> **Egész osztás a lambdában.** Két `int` hányadosa itt is egész. A `t.Passengers / t.Cars` levágja a tört részt, még mielőtt az `Average` bármit átlagolna. Az egyik tagot alakítsd `double` típusúvá:
>
> ```csharp
> double perCar = trains.Average(t => (double)t.Passengers / t.Cars);
> ```
>
> **Nagy összegek.** Az `int` legfeljebb kb. 2,1 milliárdig tud számolni. A `Sum` nem ad csendben hibás eredményt, ha az összeg ebbe nem fér bele, hanem leáll (`OverflowException`). Ilyenkor a lambdában `long` típusra kell váltani: `t => (long)t.Passengers * t.Price`.
>
> Ha ugyanaz a képlet több helyen is kell (itt a kihasználtság), tedd az osztályba **számított tulajdonságként** (07. fejezet), és a lambdában már csak a nevét írd: `t => t.Load`.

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

## 9.6 Színházi november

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

- Melyik teremben mennyi volt az átlagos nézőszám? (Termenként egy-egy `Where`; a 12. fejezetben ezt egy lépésben oldod meg.)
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

Előbb gondold végig papíron, utána futtasd le. Egyszerű tömbökön a lambda paramétere maga az elem (egy szám vagy egy szöveg).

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

## Kapott program: a pályaudvar adatai ciklussal

A `ch09-station.cs` fájl a jegyzet `given-programs` mappájában van. Készíts új projektet a `Train` osztállyal, a program szövegét másold a `Program.cs` fájlba, és futtasd le. A program eleje a szokásos beolvasás, itt csak az utána következő részt látod.

```csharp
int longTrains = 0;
foreach (Train train in trains)
{
    if (train.Cars >= 8) longTrains++;
}
Console.WriteLine($"1. Legalább 8 kocsis szerelvények: {longTrains}");

int fastPassengers = 0;
foreach (Train train in trains)
{
    if (train.Type == "gyors") fastPassengers += train.Passengers;
}
Console.WriteLine($"2. A gyorsvonatok utasai: {fastPassengers}");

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
    if (train.Passengers > mostPassengers) mostPassengers = train.Passengers;
}
Console.WriteLine($"4. A legtöbb utas egy vonaton: {mostPassengers}");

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
        if (train.Departure.Hour < 12) lateBeforeNoon++;
        else lateAfterNoon++;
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
| A 6. rész két száma együtt | 37, ahogy a 9.1 feladatban |
| A gyorsvonatok átlagos utasszáma | 281,5 |
| A legtöbbet késő személyvonat | S913 (Cegléd), 26 perc |
| A bekért típus `gyors` | 13 járat, átlagos jegyár: 3875 Ft |
| A bekért típus `teher` | `Ilyen típusú vonat nem indult.` |

## Gyakorló feladatok

A feladatokat LINQ-val oldd meg. Az 1–5. a `trains.csv`, a többi a 08. fejezet fájljaival dolgozik (az osztályokat és a beolvasást onnan veheted át).

1. **Vágányok.** Hány járat indult páratlan számú vágányról? Hány utas indult a 10-es vagy annál nagyobb sorszámú vágányokról?
2. **Reggeli csúcs.** Hány járat indult 6:00 és 9:00 között (a határokat is beleértve), és mennyi volt ezek átlagos utasszáma?
3. **Olcsó és drága.** Mennyi a legolcsóbb és a legdrágább jegy különbsége? Melyik járatokhoz tartoznak?
4. **Nemzetközi.** A nemzetközi járatok közül melyik vitte a legkevesebb utast, és mennyi a nemzetközi járatok összes bevétele?
5. **Egy célállomás.** Kérj be egy célállomást; írd ki az oda induló járatok számát, az első és az utolsó indulás idejét és az átlagos késést. Ha oda nem indul járat, a program ezt írja ki.
6. **Társasjátékok.** A `boardgames.csv` alapján: mennyi a legalább 8,0 értékelésű játékok átlagára; melyik a legrövidebb játék; hány játék játszható egyedül.
7. **Piac.** A `market-prices.csv` alapján: mennyibe kerül a legdrágább bio termék; mennyi a darabra, csomóra vagy üvegre árult termékek száma.
8. **Kölcsönző.** A `rentals.csv` alapján: mennyi a kölcsönzések átlagos hossza napban; melyik kölcsönzés hozta a legtöbb bevételt; mennyi volt az októberi bevétel.
9. **Hívások.** A `calls.csv` alapján: mennyi a mobilhívások átlagos hossza másodpercben; melyik volt a legdrágább hívás; mennyi a csúcsidős hívások összes díja.
10. **Ellenőrzés ciklussal.** Válassz ki az előző feladatokból hármat, és írd meg ciklussal is. A két eredménynek egyeznie kell.

> **Vizsgaszemmel.** A vizsgafeladatok kérdéseinek nagy része ebbe a fejezetbe tartozik: hány, mennyi összesen, mennyi átlagosan, melyik a legnagyobb. Ha a beolvasás megvan, ezekre egy-egy LINQ-sor a válasz, de a pontok a részleteken múlnak.
>
> - **Olvasd el kétszer, mit kérdez a feladat:** darabszámot vagy összeget; értéket (`Max`) vagy a hozzá tartozó elemet (`MaxBy`); „több mint” (`>`) vagy „legalább” (`>=`).
> - **Minden elemre vonatkozik a kérdés, vagy csak egy részükre?** Az utóbbihoz `Where` kell.
> - **A kiírás formáját a minta szerint add meg:** tizedesjegyek száma, mértékegység, sorszám.
> - **A gyanús eredményt ellenőrizd,** ha marad időd: egy gyors ciklussal, vagy a fájl néhány sorát fejben átszámolva.

<!-- pdf-page-break -->

# 10 – LINQ 2.: eldöntés, kiválasztás, keresés

| | |
|---|---|
| **Témakör** | eldöntés (`Any`, `All`); kiválasztás (`First`, `Last`, `Single`); keresés (`FirstOrDefault`, `LastOrDefault`, `SingleOrDefault`); a `null` érték és vizsgálata (`is null`); az elem helye (`FindIndex`); a „nincs ilyen” ág |
| **Előfeltétel** | 09. fejezet: lambdakifejezés, `Count`, `Where`, üres sorozat; 06. fejezet: eldöntés, kiválasztás és keresés ciklussal; 03. fejezet: referenciatípus |
| **Törzsfeladatok** | 10.1, 10.2, 10.4, 10.5, 10.7 |
| **Becsült idő** | kb. 8 tanóra |

Az előző fejezet kérdéseire mindig egy szám volt a válasz. Most három újabb tétel következik, és mindhárom a „van-e ilyen elem?” kérdés körül forog:

| Tétel | A kérdés | Mit tudunk előre? |
|---|---|---|
| **eldöntés** | Van-e ilyen? Mind ilyen? | semmit; a válasz igen vagy nem |
| **kiválasztás** | Melyik az első ilyen? | **biztosan van** ilyen elem |
| **keresés** | Van-e ilyen, és ha igen, melyik? | semmit; lehet, hogy nincs |

A kiválasztás és a keresés között egyetlen különbség van, de azon múlik, hogy a program leáll-e: a keresésnél a „nincs ilyen” esetet **neked kell** lekezelned. A fejezet nagyobb része erről szól.

A fejezet a 09. fejezet `trains.csv` fájljával és `Train` osztályával dolgozik. A vonatok indulási idő szerint rendezve állnak a fájlban; ezért az „első” a listában egyben a legkorábbit is jelenti.

**Olvasnivaló a fejezethez** (csharptutorial.hu, *Helló C#! Helló Világ!*): [LINQ sorozat és elem műveletek](https://csharptutorial.hu/docs/hellovilag-hellocsharp/8-nyelvi-szolgaltatasok/linq-sorozat-es-elem-muveletek/), [Lineáris keresés](https://csharptutorial.hu/docs/hellovilag-hellocsharp/7-algoritmusok/linearis-kereses/), [Null típus](https://csharptutorial.hu/docs/hellovilag-hellocsharp/5-osztalyok-objektumok/null-tipus/), [Null ellenőrzés lehetőségei](https://csharptutorial.hu/docs/hellovilag-hellocsharp/8-nyelvi-szolgaltatasok/null-ellenorzes-lehetosegei/).

---

## 10.1 Volt-e? Mind?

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
> Az eldöntés tétele ciklussal: jelzőváltozó, és kilépés az első találatnál.
>
> ```csharp
> bool bigDelay = false;
> foreach (Train train in trains)
> {
>     if (train.Delay > 30)
>     {
>         bigDelay = true;
>         break;
>     }
> }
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
> **Üres sorozat.** Az `Any` üres sorozatra hamis (nincs benne semmi, tehát ilyen sincs). Az `All` üres sorozatra **igaz**: nincs ellenpélda. A listában nincs tehervonat, ezért a „minden tehervonat pontosan indult” állítás igaz. Ha ez nem az, amit a feladat vár, előbb az `Any` metódussal nézd meg, van-e egyáltalán ilyen elem.
>
> A feltétel nélküli `trains.Any()` azt mondja meg, van-e a sorozatban bármi. Ez a 9.4 feladat `Count(…) > 0` vizsgálatának rövidebb és gyorsabb párja.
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

- Írd meg az egyik `All` kérdést ciklussal is (ellenpélda keresése: a jelzőváltozó `true` értékről indul).
- Kérj be egy vágányszámot; indult-e onnan nemzetközi járat?
- Van-e olyan célállomás, ahová a nap első és utolsó járata is megy?

---

## 10.2 Az első és az utolsó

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
> Az „első” mindig a lista sorrendjében értendő. A `trains` lista indulási idő szerint rendezett, ezért itt az első egyben a legkorábbi. Rendezetlen listán a „legkorábbi” kérdésre a `MinBy` felel (9.3 feladat), nem a `First`.
>
> **Figyelem:** a `First` és a `Last` arra való, amikor **biztosan van** megfelelő elem. Ha nincs, a program leáll:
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

## 10.3 Pontosan egy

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
2. Válaszd ki `Single` metódussal az egri járatot, az `IC815` számú járatot és a telt házas járatot (10.1 feladat).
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
- Hány olyan célállomás van, ahová pontosan egy járat megy? (Előbb gondold végig ciklussal; a 12. fejezetben egy sorban megoldod.)

---

## 10.4 Hová utazol?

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

> **Új elem: keresés (`FirstOrDefault`) és a `null`**
>
> A célállomást a felhasználó adja meg, ezért nem tudhatod, lesz-e találat. A `First` ilyenkor veszélyes. A párja, a `FirstOrDefault` nem áll le, ha nincs megfelelő elem: ilyenkor az **alapértelmezett értéket** (default) adja vissza.
>
> ```csharp
> Train found = trains.FirstOrDefault(t => t.Destination == destination);
> ```
>
> Osztályok (referenciatípusok) esetén az alapértelmezett érték a **`null`**: azt jelenti, hogy a változó **nem mutat egyetlen objektumra sem**. A `null` nem üres vonat, hanem a vonat hiánya. Ha egy `null` értékű változó tulajdonságát kérdezed (`found.Number`), a program leáll:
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
> Az `is null` párja az `is not null`. Sok helyen `== null` alakban látod; ugyanazt teszi.
>
> Ez a keresés tétele: a ciklusos változatban az index −1-ről indult, és a ciklus után azt vizsgáltad, változott-e. Itt a `null` tölti be a −1 szerepét.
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

## 10.5 Hányadik?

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
> Ez betűre a keresés tétele, ahogy ciklussal tanultad. A `FindIndex` nem LINQ-metódus, hanem a lista sajátja; tömbnél így hívod: `Array.FindIndex(numbers, n => n > 4)`. Az utolsó megfelelő elem helyét a `FindLastIndex` adja.
>
> Az index birtokában a szomszédok: `trains[index - 1]` és `trains[index + 1]`. Mielőtt lekérdezed őket, ellenőrizd, hogy léteznek-e: az első elem előtt és az utolsó után nincs semmi (`ArgumentOutOfRangeException`).
>
> Bővebben: [List&lt;T&gt;.FindIndex](https://learn.microsoft.com/dotnet/api/system.collections.generic.list-1.findindex)

**Működés:**

1. Új projekt, a szokásos kezdéssel.
2. Kérd be a járatszámot. A szóközöket vágd le, és alakítsd nagybetűssé (`ToUpper()`), mert a fájlban minden járatszám nagybetűs.
3. Keresd meg a járat indexét. Ha nincs ilyen járat, írd ki, és a program érjen véget.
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

---

## 10.6 Információs pult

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

1. Új projekt, a szokásos kezdéssel. A párbeszéd `while (true)` ciklusban fut; üres sorra `break`.
2. Ha a megadott célállomásra egyáltalán nem megy járat (`Any`), írd ki: `Ide nem közlekedik járat.`, és kérdezz újra (`continue`).
3. Kérd be az időpontot, és ellenőrizd: `TimeOnly.TryParse(text, out TimeOnly from)`. Ha nem időpont: `Ez nem időpont.`
4. Keresd meg az első járatot, amely a megadott célállomásra megy, és a megadott időpontban **vagy később** indul (`FirstOrDefault`, a lambdában két feltétel `&&` jellel).
5. Ha nincs ilyen, írd ki, mikor ment el az utolsó oda induló járat. Itt már használhatod a `Last` metódust: a 2. lépés óta tudod, hogy van oda járat.
6. Ha van, írd ki az adatait, és azt, hogy utána még hány járat indul ugyanoda (`Count`).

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

## 10.7 Bajnokság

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
| Van-e olyan, amely…? | eldöntés: `false`, találatnál `true` és kilépés | `trains.Any(t => t.Delay > 30)` | `SELECT COUNT(*) > 0 FROM trains WHERE delay > 30` |
| Mind olyan? | eldöntés ellenpéldával: `true`, ellenpéldánál `false` és kilépés | `trains.All(t => t.Price < 15000)` | `SELECT COUNT(*) = 0 FROM trains WHERE NOT price < 15000` |
| Melyik az első? (biztosan van) | kiválasztás: ciklus az első találatig | `trains.First(t => …)` | `SELECT * FROM trains WHERE … ORDER BY departure LIMIT 1` |
| Melyik az egyetlen? | kiválasztás | `trains.Single(t => t.Number == "IC815")` | `SELECT * FROM trains WHERE number = 'IC815'` |
| Van-e, és ha igen, melyik? | keresés: az index `-1`, találatnál az index és kilépés | `trains.FirstOrDefault(t => …)` és `is null` | ugyanaz a lekérdezés; ha nincs találat, nulla sort ad |
| Hol van? Hányadik? | keresés | `trains.FindIndex(t => …)` | – (a táblának nincs sorrendje) |

## Összefoglalás

- `Any(feltétel)`: van-e legalább egy ilyen elem. `All(feltétel)`: minden elem ilyen-e. Üres sorozatra az `Any` hamis, az `All` igaz.
- `First`, `Last`: az első, az utolsó megfelelő elem. Csak akkor használd, ha biztosan van ilyen; különben a program leáll.
- `Single`: az egyetlen megfelelő elem. Nulla és több találatnál is leáll, ezért ellenőrzésnek is jó.
- `FirstOrDefault`, `LastOrDefault`, `SingleOrDefault`: ha nincs megfelelő elem, `null` az eredmény (számoknál 0). Utánuk mindig `is null` vizsgálat áll.
- A `null` azt jelenti: a változó nem mutat objektumra. A tulajdonságát lekérdezni hiba (`NullReferenceException`).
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

Előbb gondold végig papíron, utána futtasd le. Az egyik sor hibával leáll: melyik, és miért? (Azt a sort tedd megjegyzésbe, hogy a többit is lásd.)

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

## Kapott program: járatinformáció

A `ch10-train-info.cs` fájl a jegyzet `given-programs` mappájában van. Készíts új projektet a `Train` osztállyal, a program szövegét másold a `Program.cs` fájlba, és próbáld ki a `G676`, az `IC714` és az `S890` járatszámmal. A program eleje a szokásos beolvasás, itt csak az utána következő részt látod.

```csharp
Console.Write("Járatszám: ");
string number = Console.ReadLine();

Train train = trains.First(t => t.Number == number);
Console.WriteLine(train);

bool hasLater = false;
foreach (Train other in trains)
{
    if (other.Destination == train.Destination && other.Departure > train.Departure)
    {
        hasLater = true;
        break;
    }
}
Console.WriteLine(hasLater ? "Később még indul járat ugyanoda." : "Ma ez az utolsó járat oda.");

int index = -1;
for (int i = 0; i < trains.Count; i++)
{
    if (trains[i].Platform == train.Platform && trains[i].Departure > train.Departure)
    {
        index = i;
        break;
    }
}
if (index == -1)
{
    Console.WriteLine("Erről a vágányról ma már nem indul több vonat.");
}
else
{
    Console.WriteLine($"A vágányról a következő vonat: {trains[index].Number}, {trains[index].Departure:HH:mm}");
}

bool allOnTime = true;
foreach (Train other in trains)
{
    if (other.Destination == train.Destination && other.Delay > 0)
    {
        allOnTime = false;
        break;
    }
}
Console.WriteLine(allOnTime ? "Ide ma minden járat pontosan indult." : "Ide ma volt késő járat.");
```

**Előbb értsd meg:**

1. Melyik tételt valósítja meg a három ciklus? Melyik LINQ-metódus felel meg nekik?
2. Mi történik, ha olyan járatszámot írsz be, amilyen nincs (`X1`)? És ha kisbetűvel írod be (`g782`)? Melyik sorban áll le a program?
3. A harmadik ciklus feltételében `other.Delay > 0` áll, a kiírás mégis arról szól, hogy minden járat pontos volt-e. Hogyan függ össze a kettő?

**Módosítsd:**

1. A program ne álljon le ismeretlen járatszámra: írja ki, hogy `Nincs ilyen járat.`, és érjen véget (`return;`). A kis- és nagybetű ne számítson.
2. Írd át a három ciklust LINQ-ra: az első `Any`, a második `FirstOrDefault` (az index helyett maga a vonat), a harmadik `Where` és `All`.
3. Ha később még indul járat ugyanoda, írd ki, hány perc múlva indul a következő, és mi a száma. Két `TimeOnly` különbsége `TimeSpan`; a percek száma a `TotalMinutes`.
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

Az 1–6. feladat a `trains.csv`, a többi a korábbi fejezetek fájljaival dolgozik.

1. **Igaz vagy hamis.** Igaz-e, hogy minden gyorsvonat legalább 4 kocsis? Van-e személyvonat, amely 20 percnél többet késett? Van-e olyan vágány (1–12), amelyről egyetlen vonat sem indult? (Az utolsóhoz ciklus és `Any` kell.)
2. **Az első telt vonat.** Melyik az első járat, amelynek a kihasználtsága legalább 90%? És az utolsó?
3. **Vágány szerint.** Kérj be egy vágányszámot; írd ki az onnan induló első és utolsó járatot, vagy azt, hogy onnan ma nem indult vonat. Hibás (nem szám) bemenetre kérdezzen újra.
4. **Átszállás.** Az utas megad egy időpontot és két célállomást. Melyik az első járat az időpont után az egyik, illetve a másik célállomásra? Amelyikre nincs, arra a program ezt írja ki.
5. **Olcsóbb járat.** Kérj be egy járatszámot. Van-e ugyanarra a célállomásra olcsóbb járat? Ha van, melyik az első ilyen?
6. **Hosszú szünet.** Melyik két egymást követő járat indulása között telt el a legtöbb idő? (Ciklus a szomszédos elemeken; a 10.5 feladat mintájára.)
7. **Kórus.** A `choir.txt` alapján: kérj be egy nevet; a program írja ki, hányadik a névsorban, ki áll előtte és utána, vagy azt, hogy nem kórustag.
8. **Társasjáték-ajánló.** A `boardgames.csv` alapján: a felhasználó megadja a játékosok számát és a legnagyobb játékidőt. Van-e megfelelő játék? Ha van, melyik az első a fájlban?
9. **Kölcsönző.** A `rentals.csv` alapján: kérj be egy eszköznevet; írd ki az első és az utolsó kölcsönzését, vagy azt, hogy ilyet nem kölcsönöztek. Volt-e olyan kölcsönzés, amely hétvégén kezdődött és hétvégén is ért véget?
10. **Színház.** A `theatre.csv` alapján: melyik volt az első telt házas előadás; volt-e olyan nap, amikor egyetlen előadáson sem volt 50 nézőnél több; igaz-e, hogy minden musical legalább 200 nézőt vonzott?

> **Vizsgaszemmel.** A „nincs ilyen” ág a vizsgafeladatok visszatérő csapdája. A hiba itt ritkán a LINQ-n múlik, inkább azon, hogy a program az első váratlan bemenetre leáll; egy leálló programnál pedig a hiba utáni részfeladatok kiírása sem jelenik meg.
>
> - **„Ha nincs ilyen, írja ki, hogy…”**, vagy a keresett értéket a felhasználó adja meg: `FirstOrDefault` és `is null` kell.
> - **Mindkét ágat próbáld ki:** egy létező és egy nem létező értékkel is.
> - **„Feltételezheti, hogy van ilyen”:** elég a `First`.
> - **Eldöntendő kérdésnél** a kiírás szövegét a minta szerint add meg, ne `True` és `False` jelenjen meg.

<!-- pdf-page-break -->

# 11 – LINQ 3.: kiválogatás, leképezés, rendezés

| | |
|---|---|
| **Témakör** | kiválogatás (`Where`) mint eredmény; `var`, `ToList`; összetett feltétel a lambdában; leképezés (`Select`), különböző értékek (`Distinct`), `string.Join`; rendezés (`OrderBy`, `OrderByDescending`, `ThenBy`); az első n elem és a lapozás (`Take`, `Skip`); a lánc sorrendje; késleltetett végrehajtás; kitekintés: halmazműveletek |
| **Előfeltétel** | 10. fejezet: `First`, `FirstOrDefault`, `Any`; 09. fejezet: lambda, `Where` az összesítés előtt; 08. fejezet: fájlba írás; 06. fejezet: kiválogatás ciklussal |
| **Törzsfeladatok** | 11.1, 11.2, 11.3, 11.4, 11.5, 11.8 |
| **Becsült idő** | kb. 12 tanóra |
| **Forrás** | a 11.8 feladat Molnár Judit Zita feladata alapján készült |

Az eddigi két fejezetben a lekérdezés eredménye mindig **egy** érték volt: egy szám, egy igen vagy nem, egy elem. Most a kérdésekre **több elem** a válasz: „melyek azok a koncertek, amelyek…?”, „milyen műfajok vannak?”, „mi a sorrend?”. Az eredmény itt egy újabb sorozat, amelyet be lehet járni, tovább lehet szűrni, rendezni, és a végén ki lehet írni a képernyőre vagy fájlba.

Ebben a fejezetben a lekérdezések hosszabbak lesznek: több metódus követi egymást, mindegyik az előző eredményével dolgozik. A sorrendjük számít; a fejezet egyik fő célja, hogy ezt megértsd.

**Olvasnivaló a fejezethez** (csharptutorial.hu, *Helló C#! Helló Világ!*): [LINQ alap műveletek](https://csharptutorial.hu/docs/hellovilag-hellocsharp/8-nyelvi-szolgaltatasok/linq-alap-muveletek/), [LINQ halmazműveletek, összefűzés, szeletelés](https://csharptutorial.hu/docs/hellovilag-hellocsharp/8-nyelvi-szolgaltatasok/linq-halmaz-muveletek-osszefuzes-szeleteles/), [Lista](https://csharptutorial.hu/docs/hellovilag-hellocsharp/6-adatstrukturak/lista/).

**A fejezet adatfájlja.** A 11.1–11.7 feladat (és a 12. fejezet nagy része) a `concerts.csv` fájllal dolgozik: a háromnapos *Tóparti Hangok* fesztivál 45 koncertje, három színpadon. Az előadók kitaláltak.

```text
Nap,Kezdes,Szinpad,Eloado,Mufaj,Orszag,Hossz_perc,Nezok
2026-07-18,17:30,Akusztik sátor,Szélkakas,népzene,HU,90,354
2026-07-18,20:00,Akusztik sátor,Los Girasoles,pop,ES,60,708
```

A fesztivál péntektől vasárnapig tart (2026. július 17–19.). A színpadok: `Nagyszínpad`, `Tóparti színpad`, `Akusztik sátor`. Az ország kétbetűs kód (`HU`, `DE`, …), a hossz a koncert hossza percben, az utolsó mező a nézők száma. **A fájl nincs időrendben:** a sorok abban a sorrendben állnak, ahogy a szervezők felvitték őket. Egy előadó több napon is felléphet.

A `Concert` osztály tulajdonságai: `Day` (`DateTime`), `Start` (`TimeOnly`), `Stage`, `Performer`, `Genre`, `Country` (szöveg), `Minutes`, `Audience` (egész). A beolvasást a 8.3 feladat mintájára írd meg.

---

## 11.1 Jazzkoncertek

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
> A kiválogatás tétele ciklussal: üres lista, és ami megfelel a feltételnek, bekerül.
>
> ```csharp
> List<Concert> jazz = [];
> foreach (Concert concert in concerts)
> {
>     if (concert.Genre == "jazz") jazz.Add(concert);
> }
> ```
>
> A `Where` metódust a 9.4 feladatban már használtad, de ott rögtön összesítés követte. Most maga a kiválogatott sorozat az eredmény:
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

## 11.2 Összetett feltételek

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
> Három dologra figyelj:
>
> **1. Az `&&` erősebb, mint a `||`.** Ahogy a szorzás megelőzi az összeadást, az „és” megelőzi a „vagy”-ot. A „rock vagy pop, és szombaton” feltételhez zárójel kell:
>
> ```csharp
> c => (c.Genre == "rock" || c.Genre == "pop") && c.Day == saturday      // jó
> c => c.Genre == "rock" || c.Genre == "pop" && c.Day == saturday        // mást jelent!
> ```
>
> A második azt jelenti: „minden rockkoncert, továbbá a szombati popkoncertek”. Hibaüzenetet nem kapsz, csak más számot. Ha `&&` és `||` is van egy feltételben, mindig zárójelezz.
>
> **2. Intervallum: két feltétel.** A „60 és 75 között” C#-ban nem írható le egyben: `c.Minutes >= 60 && c.Minutes <= 75`. Döntsd el, hogy a határok beleszámítanak-e (`>=` vagy `>`); ha a feladat szövege nem mondja meg, a „között” többnyire a határokkal együtt értendő, de olvasd el a mintát.
>
> **3. Tagadás.** A „nem magyar és nem pop” kétféleképpen is leírható, a kettő ugyanazt jelenti:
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
| 6. kérdés így: `c.Country != "HU" \|\| c.Genre != "pop"` | 38: ez a „nem magyar **vagy** nem pop”, vagyis minden, ami nem magyar pop |

**Továbbfejlesztési lehetőségek:**

- Mely koncertek kezdődnek 16:00 előtt vagy 23:00 után?
- Mely magyar előadók léptek fel 5000-nél több néző előtt a Nagyszínpadon kívül?
- Kérj be egy legkisebb és egy legnagyobb nézőszámot, és listázd a két érték közé eső koncerteket. Ha a felhasználó fordítva adja meg a két számot, a program cserélje fel őket.

---

## 11.3 Előadók és műfajok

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
> Ez a **másolás** tétele: az eredmény annyi elemű, mint a bemenet, csak minden elem átalakítva.
>
> A `Select` után már nem koncertekkel dolgozol. A `concerts.Select(c => c.Performer)` eredménye szövegek sorozata; ezután `c.Audience` már nincs. Ezért a szűrés (`Where`) a lánc **elejére**, a leképezés a **végére** kerül.
>
> Bővebben: [Enumerable.Select](https://learn.microsoft.com/dotnet/api/system.linq.enumerable.select), [leképezés](https://learn.microsoft.com/dotnet/csharp/linq/standard-query-operators/projection-operations)

> **Új elem: különböző értékek (`Distinct`) és összefűzés (`string.Join`)**
>
> A `Distinct` minden értékből csak az első előfordulást tartja meg:
>
> ```csharp
> var genres = concerts.Select(c => c.Genre).Distinct();    // 6 szöveg a 45 helyett
> ```
>
> Előtte mindig `Select` áll. A `concerts.Distinct()` nem tenne semmit: két koncert objektum akkor sem „ugyanaz”, ha a műfajuk megegyezik.
>
> A `string.Join` egy sorozat elemeit egyetlen szöveggé fűzi, a megadott elválasztóval. Így nem kell ciklust írni, és nem marad fölösleges vessző a végén:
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

---

## 11.4 Műsorfüzet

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
> A lambda azt mondja meg, **mi szerint** rendezel:
>
> ```csharp
> var byStart = concerts.OrderBy(c => c.Start);                  // növekvő: a legkorábbi elöl
> var byAudience = concerts.OrderByDescending(c => c.Audience);  // csökkenő: a legnagyobb elöl
> ```
>
> A rendezés **új sorozatot** ad; a `concerts` lista sorrendje nem változik meg.
>
> **Több szempont.** Ha az első szempont szerint két elem egyforma (két koncert is 17:30-kor kezdődik), a második szempont dönt. Ezt a `ThenBy` (vagy `ThenByDescending`) adja meg:
>
> ```csharp
> var program = concerts
>     .OrderBy(c => c.Day)
>     .ThenBy(c => c.Start)
>     .ThenBy(c => c.Stage);
> ```
>
> **Soha ne írj két `OrderBy` hívást egymás után.** A második `OrderBy` nem „azon belül” rendez, hanem az egészet újrarendezi, és az első szempont elvész. A második szemponttól kezdve mindig `ThenBy` kell.
>
> **Mi rendezhető?** Szám, szöveg, dátum, időpont. A szövegeket a .NET a gép nyelve szerinti ábécérendbe teszi: magyar gépen az `Árnyékbokszoló` az `A` betűsök között áll, az `Öreg Híd` az `O` betűsök után, nem a lista legvégén.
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

---

## 11.5 Toplista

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
> **Holtverseny.** A `Take(3)` pontosan három elemet ad, akkor is, ha a negyedik ugyanannyi, mint a harmadik. Ha a holtversenyben állók mind kellenek: állapítsd meg a harmadik értékét, és válogasd ki mindazt, ami legalább ennyi.
>
> A csökkenő rendezés utáni `First()` ugyanazt az elemet adja, mint a `MaxBy` (9.3 feladat). Ha csak a legnagyobb kell, a `MaxBy` a rövidebb és a gyorsabb; a rendezés akkor éri meg, ha a második, harmadik helyezett is kell.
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

- Írd ki színpadonként a legnagyobb közönségű koncertet (három lekérdezés; a 12. fejezetben egy lesz).
- A felhasználó megadja, hányadik oldalt kéri; hibás oldalszámra a program szóljon.
- Írd ki a második legnagyobb közönségű koncertet a Tóparti színpadon (`Skip(1).First()`).

---

## 11.6 Napi műsor fájlba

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
> Ennek két következménye van:
>
> **1. A lekérdezés minden használatkor újra lefut.** Ha a `program` sorozatot bejárod, utána megszámolod, majd összegzed, a szűrés és a rendezés háromszor történik meg. 45 koncertnél ez nem számít; nagy adatnál vagy fájlműveletnél igen.
>
> **2. A lekérdezés a lista pillanatnyi állapotát látja**, nem azt, ami a leírásakor volt:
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

1. Új projekt, a szokásos kezdéssel. A mappa útvonala külön konstans (8.6 feladat).
2. Kérd be a nap számát. Ha nem szám, vagy nem 17, 18 vagy 19, írd ki: `Ilyen napja nincs a fesztiválnak.`, és a program érjen véget.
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

---

## 11.7 Ki lép fel többször?

**Cél:** kitekintés. A szervezők tudni szeretnék, mely előadók lépnek fel pénteken és szombaton is, kik csak pénteken, és kik mindhárom napon. Ehhez két névsort kell összehasonlítani: ezek **halmazműveletek**.

**Minta kimenet:**

```text
Pénteken és szombaton is fellép: Árnyékbokszoló, Hajnali Járat, Holdvilág Kvartett, Los Girasoles, Mákvirág, Ötödik Évszak, Szélkakas
Csak pénteken, szombaton nem: Búzavirág Banda, Cserebogár, Kék Bolygó, Kontraszt, Piccola Luna, Static Garden, Tengerszem, Villanyfény
Pénteken vagy szombaton fellépők száma: 23
Mindhárom napon fellép: Los Girasoles, Mákvirág
Csak vasárnap lép fel: Parázs, Velvet Harbour, Zápor
```

> **Új elem: halmazműveletek**
>
> Két sorozat összehasonlítására négy metódus való. Mindegyik két sorozatból készít egy harmadikat:
>
> | Metódus | Mit ad? | Halmazművelet |
> |---|---|---|
> | `a.Intersect(b)` | ami mindkettőben benne van | metszet |
> | `a.Except(b)` | ami `a`-ban benne van, de `b`-ben nincs | különbség |
> | `a.Union(b)` | ami legalább az egyikben benne van, minden érték egyszer | unió |
> | `a.Concat(b)` | a két sorozat egymás után fűzve, ismétlődésekkel | (nem halmazművelet) |
>
> ```csharp
> var friday = concerts.Where(c => c.Day == new DateTime(2026, 7, 17)).Select(c => c.Performer);
> var saturday = concerts.Where(c => c.Day == new DateTime(2026, 7, 18)).Select(c => c.Performer);
> var both = friday.Intersect(saturday);
> ```
>
> Egyszerű értékek (szövegek, számok) sorozatán működnek jól, ezért előttük `Select` áll. Ritkábban van rájuk szükség, mint a fejezet többi metódusára; elég, ha tudod, hogy léteznek, és mire valók.
>
> Bővebben: [halmazműveletek](https://learn.microsoft.com/dotnet/csharp/linq/standard-query-operators/set-operations), [LINQ halmazműveletek](https://csharptutorial.hu/docs/hellovilag-hellocsharp/8-nyelvi-szolgaltatasok/linq-halmaz-muveletek-osszefuzes-szeleteles/)

**Működés:**

1. Új projekt, a szokásos kezdéssel.
2. Készítsd el a három nap előadóinak névsorát (három lekérdezés).
3. Írd ki a minta öt sorát; a neveket ábécérendben, vesszővel elválasztva.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Pénteken és szombaton is | 7 előadó |
| Pénteken vagy szombaton (`Union`) | 23 előadó; `Concat` hívással 30 név, mert a 7 közös kétszer szerepel |
| Mindhárom napon | Los Girasoles, Mákvirág |
| Csak vasárnap | Parázs, Velvet Harbour, Zápor |

**Továbbfejlesztési lehetőségek:**

- Mely műfajok szólaltak meg a Nagyszínpadon, de az Akusztik sátorban nem?
- Van-e olyan előadó, aki mindhárom színpadon fellépett?

---

## 11.8 Használtautó-kereskedés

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
- Mely márkákból van dízel is és benzines is a készletben? (11.7 feladat)

---

## Tétel, LINQ, SQL

| A kérdés | Tétel (ciklus) | LINQ | SQL |
|---|---|---|---|
| Melyek azok, amelyek…? | kiválogatás: üres lista, feltétel esetén `Add` | `concerts.Where(c => …)` | `SELECT * FROM concerts WHERE …` |
| Minden elemnek csak egy adata | másolás | `concerts.Select(c => c.Performer)` | `SELECT performer FROM concerts` |
| Milyen különböző értékek vannak? | különböző értékek: `Add`, ha még nincs benne | `….Select(c => c.Genre).Distinct()` | `SELECT DISTINCT genre FROM concerts` |
| Milyen sorrendben? | rendezés (lásd a *Nevezetes algoritmusok* jegyzetet) | `….OrderBy(c => c.Day).ThenBy(c => c.Start)` | `… ORDER BY day, start` |
| Csökkenő sorrendben | rendezés | `….OrderByDescending(c => c.Audience)` | `… ORDER BY audience DESC` |
| Az első n | ciklus számlálóval | `….Take(3)` | `… LIMIT 3` |
| Lapozás | ciklus két határ között | `….Skip(10).Take(10)` | `… LIMIT 10 OFFSET 10` |
| Közös elemek, különbség | két egymásba ágyazott ciklus | `a.Intersect(b)`, `a.Except(b)` | `INTERSECT`, `EXCEPT` |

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

## Kapott program: a Nagyszínpad toplistája

A `ch11-top-list.cs` fájl a jegyzet `given-programs` mappájában van. Készíts új projektet a `Concert` osztállyal, a program szövegét másold a `Program.cs` fájlba, és futtasd le. A program eleje a szokásos beolvasás, itt csak az utána következő részt látod.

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

1. A színpad nevét a felhasználó adja meg. A színpad koncertjeit egyszer válogasd ki listába (`ToList`), és a többi lekérdezés ebből a listából dolgozzon. Ha ilyen színpad nincs, a program írja ki, és érjen véget.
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

Az 1–6. feladat a `concerts.csv`, a többi a korábbi fejezetek fájljaival dolgozik.

1. **Esti program.** Listázd a 21:00-kor vagy később kezdődő koncerteket nap, azon belül kezdés szerint.
2. **Legrövidebbek.** Írd ki az öt legrövidebb koncertet; azonos hossznál a kisebb közönségű álljon elöl.
3. **Ütközések.** Kérj be egy előadót; listázd azokat a koncerteket, amelyek ugyanazon a napon, ugyanabban az időpontban kezdődnek, mint az ő valamelyik koncertje, de másik színpadon.
4. **Befejezés.** Melyik három koncert ér véget a legkésőbb az első napon? (A befejezés a kezdés és a hossz összege; az éjfél utáni befejezésre figyelj.)
5. **Országok.** Írd ki országkódonként egy sorban az onnan érkezett előadók nevét (előbb a különböző országkódok, utána ciklusban egy-egy lekérdezés).
6. **Műsorfüzet-oldal.** A felhasználó megadja az oldalméretet és az oldalszámot; a program a nap és kezdés szerint rendezett teljes program megfelelő oldalát írja ki, vagy jelzi, hogy nincs ilyen oldal.
7. **Vonatok.** A `trains.csv` alapján: az öt legtöbbet késő járat; a célállomások névsora; a délutáni InterCity járatok jegyár szerint csökkenő sorrendben.
8. **Mérkőzések.** A `matches.csv` alapján: a csapatok névsora; a három legnézettebb mérkőzés; egy bekért csapat összes mérkőzése időrendben, az eredménnyel.
9. **Színház.** A `theatre.csv` alapján: a műfajok listája; a Nagyterem előadásai kihasználtság szerint csökkenő sorrendben; a telt házas előadások címe egy sorban.
10. **Kölcsönző.** A `rentals.csv` alapján: az eszközfajták névsora; a három leghosszabb kölcsönzés; a novemberi kölcsönzések mentése a `november.csv` fájlba díj szerint csökkenő sorrendben.

> **Vizsgaszemmel.** A listázós részfeladatoknál három dolog szokott elcsúszni.
>
> - **A sorrend:** ha a feladat rendezést kér, a szempontot és az irányt is add meg pontosan (növekvő vagy csökkenő; mi dönt egyezésnél). Ha nem kér, hagyd az eredeti sorrendet.
> - **A határ:** „legalább”, „legfeljebb”, „több mint”, „között”. Próbáld ki olyan adattal, amely pontosan a határra esik.
> - **A kiírás:** a sorozatot be kell járni, vagy `string.Join` hívással összefűzni. Ha a képernyőn `System.Linq.Enumerable…` jelenik meg, a lekérdezést írtad ki az elemei helyett.
>
> Hosszabb láncot tördelj több sorba, soronként egy metódussal: így a hibás lépést megjegyzésbe téve gyorsan megtalálod, hol romlik el az eredmény.

<!-- pdf-page-break -->

# 12 – LINQ 4.: csoportosítás és szótár

| | |
|---|---|
| **Témakör** | szótár (`Dictionary<TKey, TValue>`): kulcs és érték, `ContainsKey`, `TryGetValue`; csoportosítás (`GroupBy`), a csoport kulcsa (`Key`) és elemei; összesítés csoportonként; csoportok rendezése és szűrése; névtelen típus (`new { … }`); számított és összetett kulcs; két fájl összekapcsolása (`ToDictionary`) |
| **Előfeltétel** | 11. fejezet: `Where`, `Select`, `OrderBy`, `Take`, `var`, `ToList`; 09. fejezet: `Count`, `Sum`, `Average`, `MaxBy`; 08. fejezet: fájlba írás |
| **Törzsfeladatok** | 12.1, 12.2, 12.3, 12.4, 12.5, 12.8 |
| **Becsült idő** | kb. 14 tanóra |
| **Forrás** | a 12.8 feladat Molnár Judit Zita feladata alapján készült |

Eddig egy-egy kategóriára kérdeztél rá: „hány jazzkoncert volt?”. Ha mind a hat műfajra kíváncsi vagy, hat `Count` hívást írhatnál, de ehhez előre tudnod kellene, milyen műfajok vannak, és ha jövőre hetedik is lesz, a programot át kellene írni. A **csoportosítás** ezt oldja meg: a program maga deríti ki, milyen kategóriák vannak, és mindegyikre elvégzi ugyanazt a számítást.

A kérdésben erről a **-nként** végződésről ismered fel: műfaj**onként**, nap**onként**, színpad**onként**, csapat**onként**. Ha ilyet látsz, csoportosítás kell.

Ez a LINQ legnehezebb része, mert két szinten kell gondolkodnod: a csoportok sorozata a külső szint, egy-egy csoport elemei a belső. Ezért a fejezet lassan halad: előbb „kézzel”, szótárral számolsz, hogy lásd, mi történik; utána jön a `GroupBy`, amely ugyanezt egy lépésben adja.

A fejezet a 11. fejezet `concerts.csv` fájljával és `Concert` osztályával dolgozik.

**Olvasnivaló a fejezethez** (csharptutorial.hu, *Helló C#! Helló Világ!*): [Asszociatív tömb (Dictionary)](https://csharptutorial.hu/docs/hellovilag-hellocsharp/6-adatstrukturak/asszociativ-tomb-dictionary/), [LINQ join, csoportosítás](https://csharptutorial.hu/docs/hellovilag-hellocsharp/8-nyelvi-szolgaltatasok/linq-join-csoportositas/), [Elemek előfordulásainak megszámolása](https://csharptutorial.hu/docs/hellovilag-hellocsharp/7-algoritmusok/elemek-elofordulasainak-megszamolasa/).

---

## 12.1 Műfajok számlálása szótárral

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

> **Új elem: szótár (`Dictionary<TKey, TValue>`)**
>
> A listában az elemeket a **sorszámuk** (index) alapján éred el: `names[3]`. A **szótárban** (dictionary) egy tetszőleges **kulcs** (key) alapján: `counts["jazz"]`. Minden kulcshoz egy **érték** (value) tartozik, és egy kulcs csak egyszer szerepelhet.
>
> ```csharp
> Dictionary<string, int> counts = [];     // a kulcs szöveg (a műfaj), az érték egész (a darabszám)
>
> counts["jazz"] = 1;                      // új kulcs-érték pár, vagy a meglévő érték felülírása
> counts["jazz"]++;                        // a meglévő érték módosítása
> Console.WriteLine(counts["jazz"]);       // 2
> Console.WriteLine(counts.Count);         // a párok száma: 1
> ```
>
> | Mit szeretnél? | Hogyan? |
> |---|---|
> | Van-e ilyen kulcs? | `counts.ContainsKey("jazz")` |
> | Érték kiolvasása, ha biztosan van | `counts["jazz"]` |
> | Érték kiolvasása, ha lehet, hogy nincs | `counts.TryGetValue("jazz", out int value)` |
> | Bejárás | `foreach (var pair in counts)`, benne `pair.Key` és `pair.Value` |
> | Csak a kulcsok, csak az értékek | `counts.Keys`, `counts.Values` |
>
> **Nem létező kulcs olvasása hiba:** a `counts["metál"]` leállítja a programot (`KeyNotFoundException`). Ezért a megszámlálás mintája mindig kétágú: ha a kulcs már megvan, növeled; ha nincs, 1-gyel felveszed.
>
> ```csharp
> foreach (Concert concert in concerts)
> {
>     if (counts.ContainsKey(concert.Genre))
>     {
>         counts[concert.Genre]++;
>     }
>     else
>     {
>         counts[concert.Genre] = 1;
>     }
> }
> ```
>
> A `TryGetValue` a `TryParse` rokona: igazat ad, ha a kulcs megvan, és az értéket az `out` változóba teszi; így egy lépésben kérdezel és olvasol.
>
> Bővebben: [Dictionary](https://learn.microsoft.com/dotnet/api/system.collections.generic.dictionary-2), [Asszociatív tömb (Dictionary)](https://csharptutorial.hu/docs/hellovilag-hellocsharp/6-adatstrukturak/asszociativ-tomb-dictionary/)

**Működés:**

1. Új projekt a `Concert` osztállyal és a beolvasással.
2. Hozz létre egy `Dictionary<string, int>` szótárat, és a fenti mintával számold meg, melyik műfajban hány koncert volt.
3. Írd ki a műfajok számát (a szótár `Count` tulajdonsága), majd a párokat.
4. Kérj be egy műfajt. Ha van ilyen, írd ki a koncertek számát; ha nincs: `Ilyen műfaj nem volt a fesztiválon.` Használd a `TryGetValue` metódust.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A hat darabszám összege | 45, az összes koncert |
| A műfajok sorrendje | ahogy a fájlban először előfordulnak: népzene, pop, elektronikus, … |
| `jazz` | `5 jazz koncert volt.` |
| `metál` | `Ilyen műfaj nem volt a fesztiválon.` |
| `Jazz` (nagy kezdőbetűvel) | `Ilyen műfaj nem volt…`: a kulcs betűre pontos |
| A számlálásból kihagyod az `else` ágat és a `ContainsKey` vizsgálatot (csak `counts[concert.Genre]++;`) | `KeyNotFoundException` már az első koncertnél |
| `Console.WriteLine(counts["metál"]);` | `KeyNotFoundException: The given key 'metál' was not present in the dictionary.` |

**Továbbfejlesztési lehetőségek:**

- Írd ki a párokat darabszám szerint csökkenő sorrendben: `counts.OrderByDescending(pair => pair.Value)`.
- Készíts másik szótárat, amely műfajonként a nézők **összegét** tárolja.
- Számold meg szótárral, hány koncert volt az egyes színpadokon és az egyes napokon (a nap kulcsa `DateTime`).

---

## 12.2 Csoportok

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
> A lambda azt mondja meg, **mi szerint** csoportosítasz: ez a csoport **kulcsa**. A `GroupBy` végigmegy a koncerteken, és az azonos kulcsúakat egy csoportba teszi. Az eredmény **csoportok sorozata**: itt hat csoport, mert hatféle műfaj van.
>
> ```text
> concerts (45 koncert)                    byGenre (6 csoport)
> ┌──────────────────────────┐             ┌─ Key: "népzene" ── 5 koncert
> │ Szélkakas      népzene   │             ├─ Key: "pop" ────── 13 koncert
> │ Los Girasoles  pop       │  GroupBy    ├─ Key: "elektronikus" 10 koncert
> │ Kaltwasser     elektr.   │ ─────────►  ├─ Key: "rock" ───── 9 koncert
> │ Éjjeli Őrjárat rock      │             ├─ Key: "jazz" ───── 5 koncert
> │ …                        │             └─ Key: "hiphop" ─── 3 koncert
> └──────────────────────────┘
> ```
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
| Az első lista | ugyanaz a hat sor, mint a 12.1 feladatban, a szótárral |
| A színpadok | három csoport, mindegyikben 15 koncert |
| Az országok | HU 33, DE 4, ES 3, IT 3, UK 2 (összesen 45) |
| A DE csoport elemei | négy fellépés, a fájl sorrendjében |
| `Console.WriteLine(group);` a ciklusban | a típus nevét írja ki (`System.Linq.Grouping…`): a kulcsot és az elemeket külön kell kiírni |
| `concerts.GroupBy(c => c.Genre).Count()` | 6: a csoportok száma, nem a koncerteké |

**Továbbfejlesztési lehetőségek:**

- Csoportosítsd a koncerteket nap szerint, és minden nap alatt sorold fel az előadókat időrendben (`group.OrderBy(c => c.Start)`).
- Írd ki műfajonként az előadók nevét egy sorban, ismétlődés nélkül (`group.Select(…).Distinct()`, `string.Join`).
- Ha csak darabszám kell, a .NET újabb változataiban a `CountBy` is használható: `concerts.CountBy(c => c.Genre)` kulcs–darabszám párokat ad. Próbáld ki.

---

## 12.3 Összesítés csoportonként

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
> Minden, amit a 09. fejezetben a teljes listára megtanultál, egy csoportra is működik:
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
> A csoportok sorozatára pedig az működik, amit a 09–11. fejezetben a koncertek sorozatára használtál, csak a lambda paramétere csoport:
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
| A műfajok átlagainak átlaga és az összes koncert átlaga | 3 480, illetve 3 797: nem ugyanaz, mert a műfajoknak nem ugyanannyi koncertjük volt |
| A nap legnagyobb koncertje | Villanyfény, Éjjeli Őrjárat, Static Garden |
| A napok rendezés (`OrderBy(g => g.Key)`) nélkül | szombat, vasárnap, péntek: a fájl első sora szombati |
| Zenével töltött idő | 17 óra 35 perc, 16 óra 40 perc, 15 óra 55 perc |

**Továbbfejlesztési lehetőségek:**

- Írd ki országonként az előadók (nem a fellépések!) számát.
- Melyik napon volt a legnagyobb az átlagos közönség az Akusztik sátorban?
- Írd ki színpadonként a legkorábbi kezdést és a legkésőbbi befejezést.

---

## 12.4 Csoportok szűrése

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
> Aki SQL-t tanult: az első a `WHERE`, a második a `HAVING`.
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
| 4. és 5. kérdés együtt | 17 + 9 = 26, az összes előadó (11.3 feladat) |
| 6. kérdés | pop 32 821 fő (6 koncert), elektronikus 27 953 fő (4), rock 22 030 fő (4) |
| A 6. kérdésből kihagyod az első `Where` hívást | más számok: a napközbeni koncertek is beleszámítanak |
| A 2. kérdésben `Where(g => g.Count >= 6)` zárójel nélkül | fordítási hiba: a csoportnak nincs `Count` tulajdonsága, csak `Count()` metódusa |

**Továbbfejlesztési lehetőségek:**

- Mely előadók léptek fel legalább két **különböző** színpadon? (`g.Select(c => c.Stage).Distinct().Count()`)
- Mely napokon volt 55 000-nél több néző összesen?
- Mely országokból érkezett egynél több előadó?

---

## 12.5 Minden egyben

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
| `Console.WriteLine(stats.First());` | a névtelen típus kiírja magát: `{ Genre = pop, Count = 13, … }` (hibakereséshez hasznos) |
| A cikluson belül `s.Count = 0;` | fordítási hiba: a névtelen típus tulajdonságai csak olvashatók |
| A rendezésben `s.Key` | fordítási hiba: a `Select` után már nincs `Key`, csak az általad adott nevek |

**Továbbfejlesztési lehetőségek:**

- Bővítsd a kártyát: a műfaj összes műsorideje órában és percben; hány különböző színpadon szólt.
- Készítsd el ugyanezt színpadonként, és mentsd fájlba (`stage-cards.txt`).
- Írd át úgy, hogy névtelen típus helyett saját `GenreStats` osztályt használsz. Melyik változat mikor előnyösebb?

---

## 12.6 Számított kulcs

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
> **Sávok.** Ha számértékeket sávokba sorolnál, a kulcsot `switch` kifejezés adhatja:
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
> **Két szempont egyszerre.** „Naponta és színpadonként” azt jelenti: egy csoportba azok kerülnek, amelyeknek a napja **és** a színpada is egyezik. A kulcs ilyenkor névtelen típus, két tulajdonsággal:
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
4. Sorold a koncerteket három sávba a nézőszám alapján (1000 alatt; 1000–4999; legalább 5000), és írd ki sávonként a darabszámot, a kis koncertektől a nagyok felé.
5. Csoportosíts nap és színpad szerint; nap, azon belül színpad szerint rendezve írd ki az összes nézőt.
6. Az előadókat (mindegyiket egyszer!) csoportosítsd a nevük kezdőbetűje szerint, és írd ki a három leggyakoribb kezdőbetűt a hozzájuk tartozó nevekkel.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| 1. kérdés | kilenc sor 15 órától 23 óráig; a legtöbb koncert 17 és 20 órakor kezdődik (9–9) |
| 2. kérdés | hazai 33, külföldi 12; a `g.Key` itt `bool` |
| 3. kérdés | 15 + 16 + 14 = 45 |
| 4. kérdés | kilenc csoport (3 nap × 3 színpad) |
| 4. kérdés: a 07. 18-i Nagyszínpad | 43 952 néző, a legnagyobb a kilenc közül |
| 5. kérdés | K (3 előadó), H (2), M (2); a kétnevesek között az ábécérend dönt |
| Az 5. kérdésből kihagyod a `Distinct` hívást | a többször fellépő előadók többször számítanak: a sorrend H, K, M lesz, mindhárom 4 fellépéssel, és a nevek ismétlődnek |

**Továbbfejlesztési lehetőségek:**

- Csoportosíts a koncert hossza szerint (45, 50, 60, … perc), és írd ki hosszonként a darabszámot.
- Melyik nap melyik színpadán volt a legkisebb az átlagos közönség?
- Csoportosítsd az előadókat a nevük szavainak száma szerint.

---

## 12.7 Színpadok befogadóképessége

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

## 12.8 Diákönkormányzati választás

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
- Hány szavazattal kapott volna több képviselőt a Zöld Suli? Keresd meg azt a körzetet, ahol a jelöltjük a legkevesebbel maradt le az első helyről.

---

## Tétel, LINQ, SQL

| A kérdés | Tétel (ciklus) | LINQ | SQL |
|---|---|---|---|
| Kategóriánként hány? | megszámlálás szótárral (12.1) | `concerts.GroupBy(c => c.Genre)`, majd `g.Key`, `g.Count()` | `SELECT genre, COUNT(*) FROM concerts GROUP BY genre` |
| Kategóriánként mennyi összesen, átlagosan? | összegzés szótárral | `g.Sum(c => c.Audience)`, `g.Average(…)` | `SELECT stage, SUM(audience), AVG(audience) … GROUP BY stage` |
| Hány kategória van? | különböző értékek | `….GroupBy(…).Count()` | `SELECT COUNT(DISTINCT genre) FROM concerts` |
| Csak bizonyos elemekből | `if` a számlálás előtt | `Where(c => …)` a `GroupBy` **előtt** | `WHERE … GROUP BY …` |
| Csak bizonyos csoportok | `if` a kiírásnál | `Where(g => g.Count() >= 6)` a `GroupBy` **után** | `GROUP BY … HAVING COUNT(*) >= 6` |
| Melyik kategória a legnagyobb? | maximumkiválasztás a szótáron | `….GroupBy(…).MaxBy(g => g.Count())` | `… GROUP BY … ORDER BY COUNT(*) DESC LIMIT 1` |
| Két szempont szerint | szótár összetett kulccsal | `GroupBy(c => new { c.Day, c.Stage })` | `GROUP BY day, stage` |
| Két tábla összekapcsolása | keresés a másik listában | `ToDictionary`, majd `stageByName[c.Stage]` | `JOIN stages ON …` |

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
    if (headcount.ContainsKey(student.Group)) headcount[student.Group]++;
    else headcount[student.Group] = 1;
}
Console.WriteLine($"A B csoport létszáma: {headcount["B"]}");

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

```csharp
string[] words = ["alma", "szilva", "dió", "barack", "meggy", "áfonya", "eper", "som"];
int[] numbers = [4, 9, 2, 9, 5, 4, 9];

Dictionary<int, int> counts = [];
foreach (int n in numbers)
{
    if (counts.ContainsKey(n)) counts[n]++;
    else counts[n] = 1;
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
Console.WriteLine($"I: {string.Join(" ", numbers.GroupBy(n => n).OrderByDescending(g => g.Count()).ThenBy(g => g.Key).Select(g => $"{g.Key}x{g.Count()}"))}");
```

## Kapott program: nézőszámok színpadonként

A `ch12-stage-audience.cs` fájl a jegyzet `given-programs` mappájában van. Készíts új projektet a `Concert` osztállyal, a program szövegét másold a `Program.cs` fájlba, és futtasd le. A program eleje a szokásos beolvasás, itt csak az utána következő részt látod.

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

foreach (var pair in audienceByStage)
{
    double average = (double)pair.Value / concertsByStage[pair.Key];
    Console.WriteLine($"{pair.Key}: {concertsByStage[pair.Key]} koncert, {pair.Value} néző, átlag: {average:F0}");
}

string busiest = "";
int most = -1;
foreach (var pair in audienceByStage)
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
2. Az első ciklusban az `if` ág mindkét szótárba 0-t tesz, és csak utána jön a növelés. Miben más ez, mint a 12.1 feladat kétágú mintája? Ugyanazt az eredményt adja?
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
2. **Célállomások.** Melyik célállomásra indult a legtöbb járat? Hány célállomásra megy pontosan egy járat (10.3 feladat)? Sorold fel a legalább négy járatos célállomásokat az első és az utolsó indulás idejével.
3. **Vágányok.** Írd ki vágányonként, növekvő sorrendben az onnan induló járatok számát. Melyik vágány volt a legforgalmasabb az utasok száma szerint?
4. **Óránkénti forgalom.** Hány vonat indult az egyes órákban? Melyik órában volt a legtöbb késő járat?
5. **Tabella.** A `matches.csv` alapján készítsd el a bajnokság tabelláját: csapatonként a lejátszott mérkőzések, a győzelmek, a döntetlenek, a vereségek, a lőtt és kapott gólok száma és a pontszám (győzelem 3, döntetlen 1 pont), pontszám szerint csökkenő sorrendben. (Egy csapat hazaiként és vendégként is szerepel: szótárral, két ágon gyűjtve a legegyszerűbb.)
6. **Fordulók.** Írd ki fordulónként a gólok és a nézők számát. Melyik forduló volt a leggólgazdagabb?
7. **Színház.** A `theatre.csv` alapján: műfajonként az előadások száma, az összes néző és a bevétel; termenként az átlagos kihasználtság; a hét napjai szerint az átlagos nézőszám.
8. **Autók.** A `used-cars.csv` alapján: márkánként a darabszám és az átlagár; telephelyenként a legdrágább autó; üzemanyag és telephely szerint a darabszám (összetett kulcs).
9. **Kölcsönző.** A `rentals.csv` alapján: eszközfajtánként a kölcsönzések száma, az összes nap és a bevétel, bevétel szerint csökkenő sorrendben; havonta a bevétel.
10. **Hívások.** A `calls.csv` alapján: a három legtöbbször hívott szám; naponként a hívások száma és díja; a hívás típusa (mobil, budapesti, vidéki) és a napszak (csúcsidő vagy nem) szerint a hívások száma.

> **Vizsgaszemmel.** A csoportosítás a vizsgafeladatok legnehezebb része, és többnyire a feladatsor végén áll.
>
> - **Miről ismered fel?** A kérdésben „-nként” szerepel, vagy azt kérdezi, „melyikből van a legtöbb”.
> - **Haladj lépésenként,** és minden lépés után írasd ki, amid van: előbb csak a `GroupBy` és a kulcsok; utána a darabszám vagy az összeg; a végén a rendezés és a levágás.
> - **Ha elakadsz a láncolt lekérdezéssel,** írd meg `foreach` ciklussal a csoportokon, a cikluson belül külön sorokban számolva: az is teljes megoldás.
> - **Ha a `GroupBy` sem megy,** a 12.1 feladat szótáras megszámlálása ugyanazt az eredményt adja, csak hosszabban.
> - **Kiírás előtt nézd meg a mintát:** kell-e rendezés, és mi szerint. Ha a feladat nem kér sorrendet, az első előfordulás sorrendje megfelel.

<!-- pdf-page-break -->

# 13 – LINQ 5.: vizsgaszintű feladatsorok

> **Ez a fejezet még nem készült el.** Új elemet nem hoz: a 09–12. fejezet eszközeit hosszabb, vizsga jellegű feladatsorokban kell majd együtt használnod, a beolvasástól a fájlba írásig.

<!-- pdf-page-break -->

# 14 – Osztályok mélyebben: egységbe zárás, statikus tagok

| | |
|---|---|
| **Témakör** | egységbe zárás (encapsulation): az objektum maga vigyáz az adataira; konstruktor-túlterhelés; statikus mező és statikus osztály; számított tulajdonság; osztálylista fájlból |
| **Előfeltétel** | 07. fejezet: [osztály](https://learn.microsoft.com/dotnet/csharp/fundamentals/types/classes) (`class`, `new`), [tulajdonság](https://learn.microsoft.com/dotnet/csharp/programming-guide/classes-and-structs/properties) (`{ get; }`), [konstruktor](https://learn.microsoft.com/dotnet/csharp/programming-guide/classes-and-structs/constructors); 02. fejezet: [switch kifejezés](https://learn.microsoft.com/dotnet/csharp/language-reference/operators/switch-expression) (`switch`, `<=` minta); 08. fejezet: szövegfájl beolvasása (`File.ReadAllLines`, `Split`); a 14.5 és a 14.6 feladathoz 09–12. fejezet: [LINQ](https://learn.microsoft.com/dotnet/csharp/linq/) (`Where`, `Sum`, `MaxBy`, `GroupBy`) |
| **Törzsfeladatok** | 14.1, 14.2, 14.3, 14.4, 14.6 |
| **Becsült idő** | kb. 10 tanóra |
| **Forrás** | a fejezet Molnár Judit Zita feladatai és gyűjtései alapján készült |

A 07. fejezetben az osztály még csak „adattartó doboz” volt: mezők és tulajdonságok, amiket bárki átírhatott. Most az objektum **felelősséget** kap: ő dönti el, mit lehet vele csinálni, és nem enged rossz állapotba kerülni. A fejezet második felében olyan tagokat is látsz, amelyek nem egy-egy objektumhoz, hanem **az egész osztályhoz** tartoznak (`static`).

**Olvasnivaló a fejezethez** (csharptutorial.hu, *Helló C#! Helló Világ!*): [Osztály létrehozása](https://csharptutorial.hu/docs/hellovilag-hellocsharp/5-osztalyok-objektumok/osztaly-letrehozasa/), [Tulajdonságok](https://csharptutorial.hu/docs/hellovilag-hellocsharp/5-osztalyok-objektumok/tulajdonsagok/), [Konstruktor, példányosítás](https://csharptutorial.hu/docs/hellovilag-hellocsharp/5-osztalyok-objektumok/metodusok-konstruktor-peldanyositas/), [Elérés és jelentés módosítók](https://csharptutorial.hu/docs/hellovilag-hellocsharp/5-osztalyok-objektumok/eleres-es-jelentes-modositok/).

**Egy osztály, egy fájl.** A feladatokban a fő program a `Program.cs` fájlban van, minden osztály a saját fájljában. A fájlok első sora továbbra is `#nullable disable` (8.1 feladat).

**Adatfájlok.** Ahol a feladat fájlt olvas, a fájl a projekt `data` mappájába kerül, az útvonal pedig egyetlen helyen, a `Program.cs` elején, konstansban szerepel (8.1 feladat): `const string FilePath = "..\\..\\..\\data\\cars.csv";`.

---

## 14.1 Edzőpárok

**Cél:** a kosárlabdaedzésen párokban gyakorolnak. Egy párba két olyan sportoló kerülhet, akiknek a kora legfeljebb 2 évvel tér el, és azonos a termetük. A program két sportoló adatait kéri be, és eldönti, egy párba kerülhetnek-e.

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

> **Új elem: metódus, amely egy másik példányt kap paraméterként**
>
> Egy objektum metódusa megkaphat egy **másik, ugyanolyan típusú** objektumot is. A metóduson belül a saját adataidat simán a nevükkel éred el, a másikét a paraméteren keresztül:
>
> ```csharp
> public bool CanPairWith(Person other, int year) =>
>     Math.Abs(AgeIn(year) - other.AgeIn(year)) <= 2
>     && HeightCategory() == other.HeightCategory();
> ```
>
> A hívás: `first.CanPairWith(second, 2026)`. Itt `first` a „saját”, `second` a „másik”.
>
> Az `=>` utáni rövid alak (expression-bodied member) egysoros metódusokra való: ugyanaz, mint egy `{ return …; }` törzs.
>
> Bővebben: [kifejezéstörzsű tagok](https://learn.microsoft.com/dotnet/csharp/programming-guide/statements-expressions-operators/expression-bodied-members)

**Működés:**

1. Készíts `Person` osztályt: `Name`, `BirthYear`, `HeightCm` tulajdonság (csak olvasható, a konstruktor állítja be).
2. `AgeIn(int year)`: a sportoló kora az adott évben; ha akkor még nem született meg, `-1`.
3. `HeightCategory()`: `alacsony` (legfeljebb 160 cm), `átlagos` (161–179 cm), `magas` (legalább 180 cm). Használj `switch` kifejezést.
4. `CanPairWith(Person other, int year)`: a fenti szabály.
5. A fő programban egy **saját metódus** kérje be egy sportoló adatait, és adjon vissza egy `Person` objektumot. Kétszer hívd meg.
6. Írd ki mindkét sportoló korát és termetét, majd a döntést. Az aktuális év legyen konstans (`const int CurrentYear = 2026;`).

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A minta adatai | `Egy párba kerülhetnek.` |
| 2009, 172 cm és 2012, 175 cm | `Nem kerülhetnek egy párba.` (3 év a különbség) |
| 2009, 180 cm és 2011, 179 cm | `Nem…` (`magas` és `átlagos`) |
| 2009, 160 cm és 2011, 161 cm | `alacsony` és `átlagos`, `Nem…` |
| `AgeIn(2000)` egy 2009-es sportolóra | `-1` |

**Továbbfejlesztési lehetőségek:**

- Hibás bemenetre (nem szám, 100 cm alatti magasság, jövőbeli év) kérje be újra az adatot (`int.TryParse`, `do`–`while`).
- Kérj be öt sportolót egy listába, és írd ki az összes lehetséges párt.

---

## 14.2 SIM-kártya

**Cél:** a SIM-kártya PIN-kódját és egyenlegét csak a kártya „tudja” módosítani, és csak szabályosan. Háromszor elrontott PIN után a kártya letilt.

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

> **Új elem: egységbe zárás (`private` mező, `private set`)**
>
> Az **egységbe zárás** (encapsulation) azt jelenti, hogy az objektum belső adatait kívülről nem lehet közvetlenül átírni, csak az objektum metódusain keresztül, amelyek ellenőriznek.
>
> - **`private` mező:** csak az osztályon belül látszik. A PIN-kódot kívülről se olvasni, se írni nem lehet: `private string pin = "0000";`
> - **`{ get; private set; }`:** kívülről olvasható, de csak az osztályon belül írható. Az egyenleget bárki lekérdezheti, de csak a `TopUp` növelheti.
> - **Csak olvasható, számított tulajdonság:** `public bool IsLocked => failedAttempts >= MaxAttempts;` Nincs külön tárolva, mindig a mezőkből számolódik.
> - **`const`:** fordításkor rögzített érték, nem változhat: `private const int MaxAttempts = 3;`
>
> ```csharp
> public bool TopUp(int amount)
> {
>     if (amount <= 0) return false;   // rossz kérés: az objektum nem változik
>     Balance += amount;
>     return true;
> }
> ```
>
> Próbáld ki: a `Program.cs`-ben írd le, hogy `sim.Balance = 1000000;`. A fordító nem engedi, és ez így jó.
>
> Bővebben: [hozzáférés-módosítók](https://learn.microsoft.com/dotnet/csharp/programming-guide/classes-and-structs/access-modifiers), [Elérés és jelentés módosítók](https://csharptutorial.hu/docs/hellovilag-hellocsharp/5-osztalyok-objektumok/eleres-es-jelentes-modositok/)

**Működés:**

1. `SimCard` osztály: a PIN kezdetben `0000`; számolja a sikertelen PIN-megadásokat.
2. `CheckPin(string pinCode)`: igaz, ha jó a PIN. Jó PIN-nél a hibaszámláló nullázódik, rossznál nő. Letiltott kártyán mindig hamis.
3. `ChangePin(string currentPin, string newPin)`: csak akkor cserél, ha a jelenlegi PIN jó, és az új pontosan 4 számjegy.
4. `TopUp(int amount)`: csak pozitív összeget fogad el.
5. A főprogram menüt ad (`P`, `F`, `E`, `K`), kis- és nagybetűt is elfogad, és addig fut, amíg `K`-t nem választanak.
6. Ha a kártya letilt, írja ki: `Háromszor hibás PIN. A kártya letiltva, csak a 112 hívható!`, és lépjen ki.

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

---

## 14.3 Termékkészlet

*(Nagy Attila, Óbudai Egyetem NIK, 2010 feladata alapján)*

**Cél:** egy kis bolt nyilvántartja a termékek készletét és az eladásokból befolyt **összes** bevételt. Az összes bevétel nem egy termékhez tartozik, hanem az egész bolthoz.

**Minta kimenet:**

```text
A termékek listája:
alma         420 Ft  (raktáron: 700 db)
körte        560 Ft  (raktáron: 400 db)
kenyér       890 Ft  (raktáron: 30 db)
tej          399 Ft  (raktáron: 1 db)

Tranzakciók:
221 db alma eladva. Raktáron: 479 db
46 db körte eladva. Raktáron: 354 db
22 db kenyér eladva. Raktáron: 8 db
0 db tej: érvénytelen mennyiség.
…
15 db kenyér: sikertelen, csak 8 db van raktáron.
…

A termékek listája az eladások után:
alma         420 Ft  (raktáron: 28 db)
körte        560 Ft  (raktáron: 331 db)
kenyér       890 Ft  (raktáron: 8 db)
tej          399 Ft  (raktáron: 5 db)
Összes bevétel: 340 859 Ft
```

> **Új elem: konstruktor-túlterhelés és statikus tag**
>
> - **Túlterhelés** (overloading): ugyanannak a metódusnak vagy konstruktornak több változata, eltérő paraméterlistával. A `this(…)` az egyik konstruktorból a másikat hívja, így a beállító kód egy helyen marad:
>
> ```csharp
> public Product(string name, decimal unitPrice, int stock)
> {
>     Name = name; UnitPrice = unitPrice; Stock = stock;
> }
> public Product(string name, decimal unitPrice) : this(name, unitPrice, 1) { }
> ```
>
> - **Statikus tag** (`static`): az osztályhoz tartozik, nem egy objektumhoz. Egyetlen példány van belőle, akárhány terméket hozol létre. Az osztály nevén keresztül éred el: `Product.TotalRevenue`. Csínján bánj vele: a statikus, változó adat az egész programban közös, ezért nehéz követni, ki és mikor írta át, és az automatikus tesztek is zavarják egymást rajta (16. fejezet).
>
> ```csharp
> public static decimal TotalRevenue { get; private set; }
> ```
>
> - **`ToString` felülírása:** ha az objektumot kiírod (`Console.WriteLine(p)`), a `ToString()` eredménye jelenik meg. Alapból ez csak az osztály neve; az `override` kulcsszóval sajátot adhatsz: `public override string ToString() => $"{Name,-8}{UnitPrice,8:N0} Ft  (raktáron: {Stock} db)";` (Hogy ez miért `override`, a 15. fejezetből derül ki.)
>
> Bővebben: [konstruktorok](https://learn.microsoft.com/dotnet/csharp/programming-guide/classes-and-structs/constructors), [statikus tagok](https://learn.microsoft.com/dotnet/csharp/programming-guide/classes-and-structs/static-classes-and-static-class-members), [Konstruktor, példányosítás](https://csharptutorial.hu/docs/hellovilag-hellocsharp/5-osztalyok-objektumok/metodusok-konstruktor-peldanyositas/)

**Működés:**

1. `Product` osztály: `Name`, `UnitPrice` (`decimal`), `Stock` (kívülről csak olvasható), statikus `TotalRevenue`.
2. Két konstruktor: névvel, árral és készlettel; illetve csak névvel és árral (ekkor 1 db van raktáron).
3. `Sell(int quantity)`: ha a mennyiség nem pozitív, vagy több, mint a készlet, nem ad el semmit. Sikeres eladásnál csökken a készlet, és nő az összes bevétel. A metódus egy üzenetet ad vissza (lásd a minta kimenetet), a kiírás a főprogram dolga.
4. `Restock(int quantity)`: pozitív mennyiséggel növeli a készletet.
5. A főprogram egy listában hozza létre a négy terméket (a tejet a rövidebb konstruktorral), és kiírja őket.
6. Az igények sorban: `221, 46, 22, 0, 123, 1, 15, 2, 185, 4, 24, -3, 143, 18, 31, 1`. Ezek négy körben jönnek, minden körben alma, körte, kenyér, tej sorrendben.
7. A végén a tejből 5 db érkezik (`Restock`). Írd ki újra a listát és az összes bevételt.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A fenti igénysor | összes bevétel `340 859 Ft` |
| A `0` és a `-3` igény | `érvénytelen mennyiség`, a készlet nem változik |
| A kenyérre `15` igény, ha 8 db van | `sikertelen, csak 8 db van raktáron.` |
| A tej utolsó, `1` db-os igénye | eladva, `Raktáron: 0 db`; a `Restock(5)` után `5 db` |
| `Product.TotalRevenue = 0;` a főprogramban | fordítási hiba (`private set`) |

**Továbbfejlesztési lehetőségek:**

- Statikus `ProductCount`: hány terméket hoztak létre eddig (a konstruktor növelje).
- A bolt minden 10 000 Ft feletti eladásnál 5% kedvezményt ad. Hol a helye ennek a szabálynak: a `Sell`-ben vagy a főprogramban? Miért?

---

## 14.4 Átváltó segédosztály

**Cél:** egy segédosztály, amely mértékegységeket vált át. Nincs „saját adata”, ezért nem kell belőle objektumot létrehozni, mint ahogy a `Math`-ból vagy a `Console`-ból sem.

**Minta kimenet:**

```text
Hőmérséklet (°C): «36,6»
36,6 °C = 97,9 °F
Távolság (km): «100»
100 km = 62,14 mérföld
Idő (perc): «135»
135 perc = 2 óra 15 perc
Eddig 3 átváltás történt.
```

> **Új elem: statikus osztály (`static class`)**
>
> Ha egy osztálynak csak statikus tagjai vannak (nincs mit példányonként tárolni), legyen maga az osztály is `static`. Ekkor `new`-val nem is lehet példányt létrehozni belőle; a tagjait az osztály nevén át hívod: `UnitConverter.KmToMiles(100)`.
>
> ```csharp
> static class UnitConverter
> {
>     private const double KmPerMile = 1.609344;
>     public static int ConversionCount { get; private set; }
>
>     public static double KmToMiles(double km)
>     {
>         ConversionCount++;
>         return km / KmPerMile;
>     }
> }
> ```
>
> **Mikor legyen statikus?** Ha a művelet eredménye csak a paraméterektől függ (`Math.Sqrt(2)`), vagy ha az adat az egész programra közös. Ha minden objektumnak saját adata van (két SIM-kártya, két termék), akkor példány kell.
>
> A beolvasott szám **magyar beállítású gépen tizedesvesszővel** íródik be (`36,6`): a `double.Parse` a gép területi beállítását használja.
>
> Bővebben: [statikus osztályok](https://learn.microsoft.com/dotnet/csharp/programming-guide/classes-and-structs/static-classes-and-static-class-members)

**Működés:**

1. `UnitConverter` statikus osztály, benne a `KmPerMile` konstans (1 mérföld = 1,609344 km) és egy statikus `ConversionCount` számláló.
2. `CelsiusToFahrenheit(double celsius)`: F = C · 1,8 + 32.
3. `KmToMiles(double km)`.
4. `FormatMinutes(int minutes)`: például `135` → `2 óra 15 perc`.
5. Minden átváltó metódus növeli a számlálót.
6. A főprogram bekér egy-egy értéket, kiírja az átváltást (Fahrenheit 1, mérföld 2 tizedesjeggyel), a végén a számlálót.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| `36,6` °C | `97,9 °F` |
| `-40` °C | `-40,0 °F` |
| `100` km | `62,14 mérföld` |
| `135` perc, majd `59` perc | `2 óra 15 perc`, illetve `0 óra 59 perc` |
| Három átváltás után | `Eddig 3 átváltás történt.` |
| `new UnitConverter()` a főprogramban | fordítási hiba |

**Továbbfejlesztési lehetőségek:**

- `FahrenheitToCelsius` és `MilesToKm`; ellenőrizd, hogy oda-vissza váltva az eredeti számot kapod (kerekítve).
- A `FormatMinutes` a kerek értékeket írja ki szebben: `120` → `2 óra`, `45` → `45 perc`.

---

## 14.5 Gépjárműadó

**Cél:** egy flotta autóinak éves adóját számolja ki a program. Az adó a teljesítménytől és a kortól függ, ezért az autó maga tudja kiszámolni, mennyi adót kell fizetni utána egy adott évben.

**Adatfájl:** `cars.csv` (UTF-8, fejléccel, `,` elválasztóval). Oszlopok: `plate` (rendszám), `year` (gyártási év), `powerKw` (teljesítmény, kW).

```text
plate,year,powerKw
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

> **Új elem: paraméteres számított érték**
>
> Ami a többi adatból kiszámolható, azt nem tároljuk, hanem számoljuk. Ha a számoláshoz kell egy külső adat is (itt: melyik évre számolunk), akkor metódus lesz belőle:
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
> A metódusok egymásra épülnek: ha a sávok változnak, csak a `RatePerKw`-t kell átírni.

**Működés:**

1. `Car` osztály: `Plate`, `Year`, `PowerKw`; `AgeIn(int year)`, `RatePerKw(int year)`, `AnnualTax(int year)`.
2. A díjsávok (Ft/kW) a gyártási évtől eltelt évek szerint: 0–3 év: 345; 4–7 év: 300; 8–11 év: 230; 12–15 év: 185; 16 évtől: 140.
3. Olvasd be a fájlt egy `List<Car>`-ba. Az adóév konstans: 2026.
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
| Az adóévet 2027-re állítod | a 2023-as autó már 300 Ft/kW-os sávba esik |

**Továbbfejlesztési lehetőségek:**

- Sávonként írd ki, hány autó tartozik oda, és mennyi adót fizetnek összesen (`GroupBy`).
- Kérj be egy évet, és írd ki, abban az évben mennyi lenne az összes adó.

---

## 14.6 Konferencia

**Cél:** záró feladat. Egy háromnapos konferencia előadásainak adatai összekeveredve érkeztek. A program összeállítja és fájlba írja a napi időrendet, és válaszol a szervezők kérdéseire.

**A szabályok:** minden nap 8:00-kor kezdődnek az előadások, egymás után. Minden előadást 20 perces vita követ. A 12:00-kor vagy utána véget érő vitát egyórás ebédszünet követi (naponta egyszer).

**Adatfájl:** `talks.csv` (UTF-8, fejléccel, `,` elválasztóval). Oszlopok: `day` (nap), `order` (sorszám a napon belül), `minutes` (az előadás hossza percben), `speaker` (előadó). A sorok nincsenek időrendben.

```text
day,order,minutes,speaker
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
8. feladat: Nap (1-3): «1»  Időpont (óra perc): «9 0»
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

> **Új elem: statikus osztály a szabályoknak; percek hozzáadása (`AddMinutes`)**
>
> - A konferencia szabályai (kezdés, vita hossza, ebéd) mindenkire közösek: egy statikus `Schedule` osztályba kerülnek konstansként, és ide kerül az időrendet kiszámoló metódus is. Így a szabály egy helyen van, és a `Talk` osztály is eléri: `Schedule.DiscussionMinutes`.
> - A `TimeOnly` típust a 9.1 feladatból ismered: egy napon belüli időpont, dátum nélkül. Itt perceket is adsz hozzá (`AddMinutes`):
>
> ```csharp
> TimeOnly start = new(8, 0);
> TimeOnly end = start.AddMinutes(33);      // 08:33
> bool afterNoon = end >= new TimeOnly(12, 0);
> Console.WriteLine($"{end:HH:mm}");        // 08:33
> ```
>
> - Az előadás kezdete nincs a fájlban, a program számolja ki. Ezért a `Start` tulajdonság írható (`{ get; set; }`), a vége viszont számított: `public TimeOnly End => Start.AddMinutes(Minutes);`
>
> Bővebben: [`TimeOnly`](https://learn.microsoft.com/dotnet/api/system.timeonly), [Dátumok kezelése, formázása](https://csharptutorial.hu/docs/hellovilag-hellocsharp/3-alkalmazaskeszites-alapjai/datumok-kezelese-formazasa/)

**Működés:**

1. Olvasd be az adatokat egy `List<Talk>`-ba. Írd ki, hány előadás van.
2. Írd ki az előadók nevét naponként, az előadások sorrendjében.
3. Naponként mennyi volt az előadások (vita nélküli) összes ideje? `óra:perc` alakban írd ki.
4. Mennyi ideig tartott a leghosszabb előadás, és ki tartotta? Holtverseny esetén mindenkit írj ki.
5. Naponként mikor ért véget az utolsó vita?
6. Mikor kezdődött az ebédszünet az első napon? Egész mondatban válaszolj.
7. Volt-e olyan előadó, aki többször is előadott? Írd ki a nevét és az előadásai számát; ha nincs ilyen, `Nem találtam`.
8. Kérj be egy napot (1–3) és egy időpontot (óra, perc). Írd ki, mi történt akkor: `Előadás`, `Vita`, `Ebédszünet`, `Véget ért már` vagy `Még nem kezdődött el`.
9. Írd ki a `schedule.txt` fájlba a teljes időrendet a fenti formában.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| 1–7. feladat | a minta kimenet értékei |
| 1. nap 8:00 | `Előadás` |
| 1. nap 7:59 | `Még nem kezdődött el` |
| 1. nap 8:33 | `Vita` (az első előadás pont véget ért) |
| 1. nap 12:11, illetve 13:10 | `Ebédszünet` |
| 1. nap 13:11 | `Előadás` |
| 1. nap 16:31, illetve 16:32 | `Vita`, illetve `Véget ért már` |
| 3. nap 12:00 | `Előadás` (a 3. napon 12:22-kor kezdődik az ebéd) |
| A `schedule.txt` | 44 sor, napfejlécekkel; minden nap pontosan egy `Ebéd` sor |

**Továbbfejlesztési lehetőségek:**

- A 8. feladatnál írja ki az előadó nevét is, ha éppen előadás vagy vita van.
- A szervezők szerint egy nap legfeljebb 16:00-ig tarthat. Melyik nap lépi túl, és mennyivel?

---

## Mit ír ki?

Először gondold végig, csak utána futtasd!

**1.**

```csharp
Counter a = new();
Counter b = new();
a.Add(); a.Add(); b.Add();
Console.WriteLine($"{a.Mine} {b.Mine} {Counter.All}");

class Counter
{
    public static int All { get; private set; }
    public int Mine { get; private set; }
    public void Add() { Mine++; All++; }
}
```

**2.**

```csharp
Product p = new("tej", 399);
Product q = p;
q.Restock(4);
Console.WriteLine($"{p.Stock} {q.Stock}");
```

(A `Product` a 14.3-ból; a rövidebb konstruktor 1 db készlettel indul.)

**3.** Melyik sor nem fordul le, és miért?

```csharp
SimCard sim = new();
Console.WriteLine(sim.Balance);   // A
sim.TopUp(500);                   // B
sim.Balance = 500;                // C
Console.WriteLine(sim.IsLocked);  // D
```

<!-- pdf-page-break -->

# 15 – Öröklődés, polimorfizmus, interfész

| | |
|---|---|
| **Témakör** | ősosztály és leszármazott; `virtual` / `override`; absztrakt osztály; beépített és saját interfész; több osztály közös kezelése (polimorfizmus) |
| **Előfeltétel** | 14. fejezet: [osztály](https://learn.microsoft.com/dotnet/csharp/fundamentals/types/classes), [konstruktor](https://learn.microsoft.com/dotnet/csharp/programming-guide/classes-and-structs/constructors) (`this(…)` láncolás), [`ToString` felülírása](https://learn.microsoft.com/dotnet/api/system.object.tostring) (`override`); 02. fejezet: [switch kifejezés](https://learn.microsoft.com/dotnet/csharp/language-reference/operators/switch-expression); 09–12. fejezet: [LINQ](https://learn.microsoft.com/dotnet/csharp/linq/) (`Count`, `Sum`, `MinBy`, `MaxBy`, `GroupBy`) |
| **Törzsfeladatok** | 15.1, 15.2, 15.3, 15.5, 15.6 |
| **Becsült idő** | kb. 12 tanóra |

Egy flottában személyautók, teherautók és motorok vannak. Mindegyiknek van rendszáma, márkája és gyártási éve, de mindegyiknek van saját adata is. Ha mindhármat külön, egymástól függetlenül írnád meg, a közös részt háromszor kellene leírnod, és nem tudnád őket egy listában kezelni. Ebben a fejezetben a közös rész egy **ősosztályba** kerül, a különbség a **leszármazottakba**, és a program úgy kezeli őket együtt, hogy mégis mindegyik a maga módján viselkedik.

**Olvasnivaló a fejezethez** (csharptutorial.hu): [Öröklődés és polimorfizmus](https://csharptutorial.hu/docs/hellovilag-hellocsharp/5-osztalyok-objektumok/oroklodes-es-polimorfizmus/), [Metódusok és a polimorfizmus](https://csharptutorial.hu/docs/hellovilag-hellocsharp/5-osztalyok-objektumok/metodusok-es-a-polimorfizmus/), [Interfészek](https://csharptutorial.hu/docs/hellovilag-hellocsharp/5-osztalyok-objektumok/interfeszek/), [Az object osztály három felüldefiniálható metódusa](https://csharptutorial.hu/docs/hellovilag-hellocsharp/5-osztalyok-objektumok/az-object-osztaly-harom-feluldefinialhato-metodusa/), [Futás idejű típus ellenőrzés](https://csharptutorial.hu/docs/hellovilag-hellocsharp/5-osztalyok-objektumok/futas-ideju-tipus-ellenorzes/).

---

## 15.1 Járműpark

**Cél:** egy cég járműveit tartja nyilván a program. A közös adatok (rendszám, márka, év) az ősosztályban vannak, a típusonként eltérő adat (ülések száma, teherbírás, hengerűrtartalom) a leszármazottakban.

**Adatfájl:** `vehicles.csv` (UTF-8, fejléccel, `,` elválasztóval). Oszlopok: `type` (`car`, `truck` vagy `motorcycle`), `plate`, `brand`, `year`, `extra`. Az `extra` jelentése típusonként más: személyautónál az ülések száma, teherautónál a teherbírás kg-ban, motornál a hengerűrtartalom cm³-ben.

```text
type,plate,brand,year,extra
motorcycle,AC BB-928,Honda,2022,125
car,AV VF-556,Kia,2016,9
truck,AI WD-154,Iveco,2018,1500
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
>     public Vehicle(string plate, string brand, int year) { Plate = plate; Brand = brand; Year = year; }
>     public override string ToString() => $"{Plate,-10} {Brand,-14} {Year}";
> }
>
> class Car : Vehicle
> {
>     public int Seats { get; }
>     public Car(string plate, string brand, int year, int seats) : base(plate, brand, year) { Seats = seats; }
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
| A fájlba beírsz egy `bicycle,…` sort | a program `Ismeretlen járműtípus: bicycle` üzenettel áll le (ez a 16. fejezetben szebb lesz) |
| A `Vehicle` `ToString`-jében a márka oszlopát szélesebbre állítod | mindhárom típus kiírása változik, a leszármazottakhoz nem nyúltál |

**Továbbfejlesztési lehetőségek:**

- A `Truck` osztályba: `bool CanCarry(int kg)`. Kérj be egy tömeget, és írd ki, melyik teherautók bírják el.
- Írd ki márkánként a járművek számát, csökkenő sorrendben.

---

## 15.2 Flottadíj

**Cél:** a cég minden járműre éves flottadíjat fizet (a díjszabás a feladat kedvéért kitalált). A díjat minden járműtípus másképp számolja, a program mégis egyetlen ciklussal, típustól függetlenül írja ki.

**A díjszabás:**

- Alapdíj: 60 000 Ft.
- Személyautó: az alapdíj, plusz az 5 fölötti ülésenként 5 000 Ft.
- Teherautó: legfeljebb 3500 kg teherbírásig 120 000 Ft, fölötte 250 000 Ft.
- Motor: legfeljebb 125 cm³-ig 25 000 Ft, fölötte 45 000 Ft.
- A **8 évnél idősebb** járműveknél a díj 10%-kal kevesebb (bármelyik típus).

**Adatfájl:** ugyanaz a `vehicles.csv`, mint a 15.1-ben.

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
> - A 14.3 `ToString`-je azért volt `override`, mert minden osztály ősosztálya az `object`, és abban a `ToString` `virtual`.
>
> Bővebben: [polimorfizmus](https://learn.microsoft.com/dotnet/csharp/fundamentals/object-oriented/polymorphism), [`virtual`](https://learn.microsoft.com/dotnet/csharp/language-reference/keywords/virtual), [típusminták (`is`)](https://learn.microsoft.com/dotnet/csharp/language-reference/operators/patterns), [Metódusok és a polimorfizmus](https://csharptutorial.hu/docs/hellovilag-hellocsharp/5-osztalyok-objektumok/metodusok-es-a-polimorfizmus/)

**Működés:**

1. Folytasd a 15.1 osztályait. A `Vehicle` kapjon `virtual` `TypeName` tulajdonságot és `virtual` `BaseFee()` metódust; a leszármazottak írják felül őket.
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

- Új típus: `Bus` (`busz`, az `extra` a férőhelyek száma; díj: 150 000 Ft + férőhelyenként 1 000 Ft). Mit kellett ehhez a főprogramban átírni? (Jó esetben csak a beolvasást.)
- Vedd ki a `virtual` szót a `BaseFee` elől, és az `override`-okat cseréld `new`-ra. Mi változik a díjakban, és miért?

---

## 15.3 Alakzatok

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
> - **Tizedespont a fájlban (ismétlés, 8.2 feladat):** magyar gépen a `double.Parse("2.5")` hibát dob. A fájlok tizedespontját a `double.Parse(s, CultureInfo.InvariantCulture)` olvassa be helyesen (`using System.Globalization;`).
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

## 15.4 Rendezhető termékek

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
>         if (other is null) return 1;
>         int byPrice = UnitPrice.CompareTo(other.UnitPrice);
>         return byPrice != 0 ? byPrice : string.Compare(Name, other.Name, StringComparison.CurrentCulture);
>     }
> }
> ```
>
> A `string.Compare` a magyar ábécé szerint hasonlít (a `kenyér` a `sajt` előtt van).
>
> A fájl elején itt is `#nullable disable` áll (8.1 feladat). Nélküle a fordító figyelmeztet, és `Product? other` alakot vár: a kérdőjel azt jelzi, hogy a paraméter `null` is lehet.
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

- A 15.3 alakzatai is legyenek rendezhetők terület szerint (`IComparable<Shape>` az absztrakt ősben).
- Mi a különbség a `products.Sort()` és a `products.OrderBy(p => p.UnitPrice)` között? (Melyik módosítja a listát?)

---

## 15.5 Szállítási módok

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

## 15.6 Állatmenhely

**Cél:** záró feladat. Egy állatmenhely kutyákat, macskákat és nyulakat gondoz. A program beolvassa az állatok adatait, kiszámolja a napi tápigényt, és válaszol a gondozók kérdéseire. **Az osztályokat te tervezed meg** a leírás alapján: mi kerül az ősbe, mi a leszármazottakba, mi legyen absztrakt.

**Adatfájl:** `animals.csv` (UTF-8, fejléccel, `,` elválasztóval, a tizedesjel pont). Oszlopok: `species` (`kutya`, `macska`, `nyúl`), `name`, `birthYear` (születési év), `weightKg` (tömeg, kg), `arrived` (a menhelyre érkezés napja, `éééé-hh-nn`), `extra`. Az `extra` kutyánál a mozgásigény (`kicsi`, `közepes`, `nagy`), macskánál az, hogy lakásban tartható-e (`igen`/`nem`), nyúlnál `-`.

```text
species,name,birthYear,weightKg,arrived,extra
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
> - Új: az érkezés napja `DateOnly` (a `TimeOnly` párja: csak dátum, időpont nélkül). Két nap között eltelt napok: `today.DayNumber - Arrived.DayNumber`. A fájlbeli dátumot és tömeget az `InvariantCulture` olvassa be helyesen (8.2 feladat).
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

(A 15.2 osztályaival.)

**2.**

```csharp
List<Shape> shapes = [new Square(2), new Rectangle(2, 3), new Circle(1)];
Console.WriteLine(shapes.Count(s => s is Rectangle));
Console.WriteLine(shapes.OfType<Square>().Count());
Console.WriteLine(shapes[0].Name);
```

(A 15.3 osztályaival.)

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
