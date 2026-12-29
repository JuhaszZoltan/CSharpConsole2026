# C# konzolos programozás – Kiegészítő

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
<p class="cover-title">C# konzolos programozás<br>Kiegészítő</p>
<p class="cover-sub">Konzolgrafika és játékok · szorgalmi feladatok · .NET 10</p>
-->

<div class="credits">

Összeállította: [Juhász Zoltán](https://www.linkedin.com/in/juhaszzoltan/)

Licenc: [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.hu)

</div>

<!-- pdf-only
<p class="cover-year">2026</p>
-->
<!-- pdf-cover-end -->

## A füzetről

Ez a füzet a *C# konzolos programozás* jegyzet kiegészítője. Szorgalmi: a vizsgához nem kell, játékot írni viszont jó dolog, és közben sokat gyakorlod a ciklusokat és a metódusokat. A fejezetszámok (például „05. fejezet”) a jegyzet fejezeteire utalnak; a feladatok felépítése és a jelölések ugyanazok, mint ott.

| Jelölés | Jelentés |
|---|---|
| `«valami»` a minta kimenetben | ezt **te** gépeled be a program futása közben; a `«` és a `»` jelet nem kell beírni |
| `...` a minta kimenetben | itt több sor is megjelenik, csak a füzet nem közli mindet |
| `…` a kódban | ide a saját kódod kerül |

A kapott program a jegyzet `given-programs` mappájában van ([`chA-bouncing-ball.cs`](given-programs/chA-bouncing-ball.cs)).

<!-- pdf-page-break -->

# A – Konzolgrafika és játékok

| | |
|---|---|
| **Témakör** | írás a konzolablak tetszőleges helyére (`SetCursorPosition`), színek, várakozás (`Thread.Sleep`), mozgatás törléssel és újrarajzolással, billentyűk figyelése (`KeyAvailable`, `ReadKey`), egyszerű játékciklus |
| **Előfeltétel** | 02. fejezet: ciklusok, `Random`; 05. fejezet: metódusok; az A.3 feladathoz 08. fejezet: osztály |
| **Törzsfeladatok** | nincs: szorgalmi fejezet, bármelyik feladattal kezdheted |
| **Becsült idő** | kb. 6 tanóra |
| **Forrás** | az A.1–A.5 feladat Molnár Judit Zita feladatai alapján készült |

Eddig a konzol papírszalag volt: a szöveg sorban, egymás alá került, és ami egyszer kikerült, ott maradt. Ebben a fejezetben **rajztábla** lesz belőle: bárhová írhatsz, letörölhetsz, színezhetsz, és mozgathatsz. Vizsgán ilyet nem kérnek, játékot írni viszont jó dolog, és közben sokat gyakorlod a ciklusokat és a metódusokat.

**A koordináták.** A bal felső sarok a (0, 0). Az első szám az **oszlop** (jobbra nő), a második a **sor**, és az **lefelé** nő:

```text
        oszlop →
        0 1 2 3 4 5 …
sor  0  ┌───────────
↓    1  │
     2  │     ×           ×: SetCursorPosition(3, 2)
     3  │
```

**Mielőtt elkezded:** a programjaid az ablak méretéhez igazodnak, de egy túl kicsi ablakba nem lehet rajzolni. Ha a megadott hely az ablakon kívül esik, a program leáll (`ArgumentOutOfRangeException`). Nagyítsd fel az ablakot, mielőtt futtatod.

**Olvasnivaló a fejezethez:** [Console osztály](https://learn.microsoft.com/dotnet/api/system.console), [Console.SetCursorPosition](https://learn.microsoft.com/dotnet/api/system.console.setcursorposition) (Microsoft Learn).

---

## A.1 Csillagos ég

**Cél:** kétszáz csillag jelenik meg egymás után véletlen helyen, véletlen színben.

**Minta kimenet (részlet):**

```text
              *        *  *     *                *            *        *
 *          *                 *          **  *                          **
            *                        *    *     * *  **          *
        **  *        *                  *   *     *                       *
```

> **Új elem: írás a képernyő bármely pontjára**
>
> ```csharp
> Console.CursorVisible = false;                     // ne villogjon a kurzor rajzolás közben
> Console.Clear();                                   // üres képernyő
> Console.SetCursorPosition(10, 5);                  // 10. oszlop, 5. sor
> Console.ForegroundColor = ConsoleColor.Yellow;     // innentől sárgával ír
> Console.Write('*');
> Console.ResetColor();                              // vissza az eredeti színekhez
> ```
>
> - Az ablak mérete: `Console.WindowWidth` (oszlopok) és `Console.WindowHeight` (sorok). A legnagyobb használható oszlop és sor ennél eggyel kisebb, mert a számozás 0-tól indul.
> - `Write`, és nem `WriteLine`: a sortörés arrébb vinné a képet, ha az utolsó sorban jársz.
> - `Thread.Sleep(10);`: a program 10 ezredmásodpercet vár.
> - A tizenhat szín sorszámmal is elérhető: `(ConsoleColor)Random.Shared.Next(1, 16)`. A 0 a fekete, azt hagyd ki.
>
> Bővebben: [ConsoleColor](https://learn.microsoft.com/dotnet/api/system.consolecolor), [Thread.Sleep](https://learn.microsoft.com/dotnet/api/system.threading.thread.sleep)

**Működés:**

1. Tüntesd el a kurzort, és töröld a képernyőt.
2. Kétszázszor: válassz véletlen színt és helyet, írj oda egy `*` jelet, és várj 10 ezredmásodpercet. Az utolsó oszlopot és sort hagyd üresen.
3. A végén állítsd vissza a színeket, vidd a kurzort az utolsó sorba, és tedd újra láthatóvá.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Futtatod kis, majd nagy ablakban | a csillagok mindig az egész ablakot kitöltik |
| Megszámolod a csillagokat | kétszáznál kevesebb is lehet: véletlenül ugyanarra a helyre kettő is kerülhet |
| Kihagyod a végéről a `ResetColor` hívást | a program utáni szöveg is az utolsó csillag színét kapja |
| A 3. lépésből kihagyod a kurzor áthelyezését | a program végén a Visual Studio üzenete a csillagok közé íródik |

**Továbbfejlesztési lehetőségek:**

- Hullócsillag: egy csillag átlósan végigfut az égen.
- A csillagok egy része `.` vagy `+` legyen, és némelyik időnként tűnjön el.
- Pontosan kétszáz különböző helyre kerüljön csillag.

---

## A.2 Mozgó név

**Cél:** egy szöveg végigúszik a képernyő közepén, balról jobbra.

> **Új elem: mozgás = törlés + újrarajzolás**
>
> A konzolon semmi nem mozog magától. A mozgás illúzió: kirajzolod a képet, vársz egy kicsit, **letörlöd** (szóközökkel felülírod), és eggyel arrébb újra kirajzolod.
>
> ```csharp
> for (int column = 0; column <= lastColumn; column++)
> {
>     Console.SetCursorPosition(column, row);
>     Console.Write(text);
>     Thread.Sleep(40);
>     Console.SetCursorPosition(column, row);
>     Console.Write(' ');                       // elég az első betűt törölni: a többit felülírja a következő kép
> }
> ```
>
> Ne a `Console.Clear()` töröljön minden lépésben: az egész képernyőt újrarajzolja, és villog.

**Működés:**

1. Kérj be egy szöveget. Üres bemenetre a `C#` szöveg mozogjon.
2. Számold ki a középső sort, és azt az utolsó oszlopot, ahonnan a szöveg még kifér.
3. Mozgasd végig a szöveget. A végén álljon meg a jobb szélen, és maradjon látható.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| `Kinga` | végigúszik, és a jobb szélen megáll, nem marad utána csík |
| Kihagyod a törlést | a szöveg első betűje csíkot húz maga után: `KKKKKKinga` |
| A 40 ezredmásodpercet 5-re, majd 200-ra állítod | gyorsabb, illetve szaggatottabb mozgás |

**Továbbfejlesztési lehetőségek:**

- A szöveg a szélen forduljon vissza, és addig járkáljon, amíg le nem ütnek egy billentyűt (`Console.KeyAvailable`, A.6 feladat).
- Fusson körbe az ablak szélén.

---

## A.3 Keretek

**Cél:** egy `Box` osztály téglalap alakú keretet rajzol a megadott helyre. A program négy színes keretet helyez egymásba, és a legbelső közepére szöveget ír.

**Minta kimenet:**

```text
┌──────────────────────────────────────────────────────────┐
│                                                          │
│   ┌──────────────────────────────────────────────────┐   │
│   │                                                  │   │
│   │   ┌──────────────────────────────────────────┐   │   │
│   │   │                                          │   │   │
│   │   │   ┌──────────────────────────────────┐   │   │   │
│   │   │   │                                  │   │   │   │
│   │   │   │       Üdvözlet a győzőnek!       │   │   │   │
│   │   │   │                                  │   │   │   │
│   │   │   └──────────────────────────────────┘   │   │   │
│   │   │                                          │   │   │
│   │   └──────────────────────────────────────────┘   │   │
│   │                                                  │   │
│   └──────────────────────────────────────────────────┘   │
│                                                          │
└──────────────────────────────────────────────────────────┘
```

> **Új elem: rajzoló osztály; keretkarakterek**
>
> A keret karaktereit (`┌ ─ ┐ │ └ ┘`) másold be a kódba a jegyzetből. Hogy a konzol is jól írja ki őket, a program elejére ez kerül:
>
> ```csharp
> Console.OutputEncoding = System.Text.Encoding.UTF8;
> ```
>
> A téglalapot a bal felső sarka és a mérete határozza meg; a jobb és az alsó széle ebből számolható:
>
> ```csharp
> public int Right => Left + Width - 1;
> public int Bottom => Top + Height - 1;
> ```
>
> A `- 1` nem elírás: a 0. oszlopban kezdődő, 5 széles téglalap a 4. oszlopban ér véget.

**Működés:**

1. Készíts `Box` osztályt: `Left`, `Top`, `Width`, `Height` (a konstruktor állítja be), `Right`, `Bottom` (számított).
2. `Draw(ConsoleColor color)`: kirajzolja a keretet, a végén visszaállítja a színt. A vízszintes vonal egyetlen szöveg: `new string('─', Width - 2)`.
3. `WriteCentered(string text)`: a szöveget a keret közepére írja.
4. A főprogram ciklussal rajzoljon négy keretet: az első a (0, 0) pontban kezdődik, 60 széles és 17 magas; mindegyik 4 oszloppal és 2 sorral beljebb van, mint az előző.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Futtatás | a minta képe, négy színnel |
| `new Box(0, 0, 2, 2).Draw(ConsoleColor.White)` | négy sarok egymás mellett, hiba nélkül |
| Hosszabb szöveg, mint a keret | kilóg a keretből: a hosszt a metódusnak kellene vizsgálnia |

**Továbbfejlesztési lehetőségek:**

- `bool Overlaps(Box other)`: igaz, ha a két téglalapnak van közös pontja. Rajzolj ezzel öt véletlen, egymást **nem** érintő keretet.
- Dupla vonalas keret: `╔ ═ ╗ ║ ╚ ╝`.

---

## A.4 Futam

**Cél:** a `*` és a `@` versenyt fut: mindkettő véletlenül 1, 2 vagy 3 lépést halad, amíg valamelyik eléri az 50. oszlopot. Tíz futam a játszma; a felhasználó az elején fogadhat.

**Minta kimenet (egy futam vége):**

```text
1. futam

·  · ·  ····· ··· ··  ··  ··· ·· · ····  ·  *

··  ·  ···· ·  ···  ·  ·  · · ··  · · ·  ··· · ··  @

A(z) 1. futam győztese: @   Állás: * 0 – 1 @   (Enter: tovább)
```

> **Kapaszkodó: egy lépés, egy metódus**
>
> A két versenyző ugyanúgy lép, csak a jelük és a soruk más. Ezért a lépés egyetlen metódus, amely az új oszlopot adja vissza:
>
> ```csharp
> static int Step(char symbol, int row, int column)
> {
>     Console.SetCursorPosition(column, row);
>     Console.Write('·');                             // a régi helyén nyom marad
>     column += Random.Shared.Next(1, 4);
>     Console.SetCursorPosition(column, row);
>     Console.Write(symbol);
>     return column;
> }
> ```
>
> A hívása: `star = Step('*', 2, star);`
>
> A nyom jele (`·`) nincs rajta a billentyűzeten: másold ki innen. A program elejére itt is kell az A.3 feladatban látott `Console.OutputEncoding` sor, különben a nyom a képernyőn nem látszik.

**Működés:**

1. Kérdezd meg, melyikre fogad a felhasználó.
2. Írj `RunRound` metódust, amely lejátszik egy futamot, és a győztes jelét adja vissza. Ha mindketten ugyanabban a körben érnek célba, sorsolj.
3. Játssz le tíz futamot; mindegyik után írd ki az állást, és várd meg az Entert.
4. A végén írd ki, ki nyerte a játszmát (döntetlen is lehet), és hogy bejött-e a fogadás.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| A tíz futam után | a két győzelemszám összege 10 |
| 5–5 esetén | `A játszma: döntetlen` |
| A döntetlen futamnál sorsolás helyett mindig a `*` nyer | hosszú távon a `*` láthatóan többször győz: próbáld ki 1000 futammal, rajzolás nélkül |

**Továbbfejlesztési lehetőségek:**

- Négy versenyző, listában vagy tömbben tárolt oszlopokkal.
- A felhasználó 1000 forinttal indul, és minden futam előtt ő dönti el, mennyit tesz fel.

---

## A.5 Lombhullás

**Cél:** a megadott szöveg betűi a képernyő tetejéről véletlen sorrendben, egyenként lehullanak az ablak aljára.

**Minta kimenet (menet közben):**

```text
                                   LO    LLÁ



                                     M



                                      BHU   S
```

> **Kapaszkodó: véletlen sorrend ismétlés nélkül**
>
> Minden betűnek pontosan egyszer kell lehullania. Ne húzz véletlen indexet addig, amíg újat nem találsz; keverd meg az indexeket, és menj végig rajtuk:
>
> ```csharp
> int[] order = [.. Enumerable.Range(0, text.Length)];     // 0, 1, 2, …, az utolsó index
> Random.Shared.Shuffle(order);
> foreach (int index in order)
> {
>     …                                                    // az index. betű lehull
> }
> ```

**Működés:**

1. Kérj be egy szöveget, és írd ki a képernyő tetejére, középre.
2. Keverd meg az indexeket.
3. Mindegyik betűt soronként vidd lejjebb: töröld a régi helyéről, írd ki eggyel lejjebb, várj. Az utolsó előtti sorban álljon meg.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| `LOMBHULLÁS` | a végén a szöveg változatlanul, az ablak alján olvasható |
| Szóköz a szövegben | a helye üres marad, a program ettől nem áll meg |
| Üres bemenet | nem történik semmi, hiba sincs |

**Továbbfejlesztési lehetőségek:**

- Egyszerre több betű essen, különböző sebességgel.
- A betűk ne vissza a helyükre, hanem véletlen oszlopba essenek, és halmozódjanak fel.

---

## A.6 Csillaggyűjtő

**Cél:** az első valódi játék. A `@` jelet a nyilakkal irányítod egy bekerített pályán, és harminc másodperc alatt össze kell gyűjtened tíz csillagot. Az `Esc` kilép.

**Minta kimenet:**

```text
########################################
#                                      #
#                   *                  #
#                   @                  #
#         *            *        *      #
#         *                   *     *  #
#                                   *  #
########################################
Pont: 0/10   Idő: 29 mp
```

> **Új elem: billentyűk várakozás nélkül**
>
> A `ReadLine` megállítja a programot, amíg Entert nem ütnek. Egy játék nem várhat: közben telik az idő. Ezért előbb megkérdezed, **van-e** leütött billentyű, és csak akkor olvasod ki.
>
> ```csharp
> if (Console.KeyAvailable)                              // van leütött, még ki nem olvasott billentyű?
> {
>     ConsoleKey key = Console.ReadKey(true).Key;        // true: a karakter ne jelenjen meg
>     …
> }
> ```
>
> Az új helyet egy `switch` kifejezés adja, egyszerre két értékkel (5.4 feladat):
>
> ```csharp
> (int column, int row) = key switch
> {
>     ConsoleKey.LeftArrow => (playerColumn - 1, playerRow),
>     ConsoleKey.RightArrow => (playerColumn + 1, playerRow),
>     ConsoleKey.UpArrow => (playerColumn, playerRow - 1),
>     ConsoleKey.DownArrow => (playerColumn, playerRow + 1),
>     _ => (playerColumn, playerRow),
> };
> ```
>
> **A játékciklus** minden körben ugyanazt a három dolgot teszi: bemenetet olvas, kiszámolja az új állapotot, és kirajzolja. Így működik a legtöbb játék, a nagyok is.
>
> **A csillagok helye** halmazban van: `HashSet<(int Column, int Row)>`. A halmaz (set) minden elemet csak egyszer tárol, és a `Remove` megmondja, benne volt-e: `if (stars.Remove((playerColumn, playerRow))) { score++; }`
>
> Bővebben: [Console.ReadKey](https://learn.microsoft.com/dotnet/api/system.console.readkey), [HashSet](https://learn.microsoft.com/dotnet/api/system.collections.generic.hashset-1)

**Működés:**

1. Sorsolj tíz különböző helyet a pályán belül (40 oszlop, 15 sor), és rajzold ki a keretet és a csillagokat.
2. A játékos a pálya közepéről indul. A befejezés időpontja: `DateTime.Now.AddSeconds(30)`.
3. A játékciklus addig tart, amíg van csillag, van idő, és nem nyomtak `Esc` billentyűt. Írd ki a pontot és a hátralévő időt; ha nincs leütött billentyű, várj 20 ezredmásodpercet.
4. Lépés előtt vizsgáld meg, hogy az új hely a kereten **belül** van-e. Ha igen: töröld a régi helyet, rajzolj az újra, és nézd meg, volt-e ott csillag.
5. A végén: `Mind megvan, gratulálok!`, vagy a megszerzett pontok száma.

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Falnak mész | a `@` megáll a keret mellett, a keret nem sérül |
| Más billentyűt ütsz le (például `A`) | nem történik semmi, és a betű nem jelenik meg |
| Nem nyúlsz a billentyűzethez | az idő magától telik, 30 másodperc után vége |
| `Esc` | azonnal kilép, kiírja az addigi pontot |
| A `Thread.Sleep(20)` sort kitörlöd | a játék ugyanúgy megy, de a program végig teljes erővel dolgoztatja a processzort |

**Továbbfejlesztési lehetőségek:**

- Tíz akna (`x`) is legyen a pályán, amelyek nem látszanak; aki rálép, veszített.
- Üldöző: egy `&` jel fél másodpercenként egyet lép a játékos felé.
- Kígyó: a játékos magától halad, a nyíl csak irányt vált, és minden csillagtól hosszabb lesz.
- Mentsd fájlba a legjobb időt és a játékos nevét.

---

## Összefoglalás

- `Console.SetCursorPosition(oszlop, sor)`: előbb az oszlop, utána a sor; mindkettő 0-tól.
- Mozgás: rajzolás, várakozás, törlés szóközzel, rajzolás eggyel arrébb. Csak azt töröld, ami változott.
- `CursorVisible = false` az elején, `true` a végén; `ResetColor` a színezés után; a végén a kurzor a kép alá.
- `KeyAvailable` + `ReadKey(true)`: billentyű figyelése megállás nélkül.
- Játékciklus: bemenet → számolás → rajzolás, amíg vége nincs.
- Ismétlés nélküli véletlen: keverés (`Shuffle`), vagy halmaz (`HashSet`).

## Mit ír ki?

Rajzolj négyzetrácsot (10 oszlop, 5 sor), és írd bele, mi látszik a program végén. Vigyázz: ami később íródik ki, felülírja a korábbit.

```csharp
Console.Clear();
Console.SetCursorPosition(2, 1);
Console.Write("AB");
Console.Write('C');
Console.SetCursorPosition(3, 1);
Console.Write('*');
for (int i = 0; i < 4; i++)
{
    Console.SetCursorPosition(6 + i, i);
    Console.Write(i);
}
for (int i = 3; i >= 0; i--)
{
    Console.SetCursorPosition(i, 3);
    Console.Write("xy");
}
Console.SetCursorPosition(0, 5);
```

## Kapott program: pattogó labda

A [`chA-bouncing-ball.cs`](given-programs/chA-bouncing-ball.cs) fájl a jegyzet `given-programs` mappájában van. Bármelyik billentyűre leáll.

```csharp
#nullable disable
const int Width = 40;
const int Height = 12;
const int DelayMs = 50;

int column = 5;
int row = 3;
int columnStep = 1;
int rowStep = 1;

Console.CursorVisible = false;
Console.Clear();
while (!Console.KeyAvailable)
{
    Console.SetCursorPosition(column, row);
    Console.Write('O');
    Thread.Sleep(DelayMs);
    Console.SetCursorPosition(column, row);
    Console.Write(' ');

    if (column + columnStep < 0 || column + columnStep >= Width)
    {
        columnStep = -columnStep;
    }
    if (row + rowStep < 0 || row + rowStep >= Height)
    {
        rowStep = -rowStep;
    }
    column += columnStep;
    row += rowStep;
}
Console.ReadKey(true);
Console.SetCursorPosition(0, Height);
Console.CursorVisible = true;
```

**Előbb értsd meg:**

1. Mit jelent a `columnStep` és a `rowStep`? Merre megy a labda, ha az egyik 1, a másik −1?
2. Miért a **következő** helyet vizsgálja az `if`, és nem a mostanit?
3. Miért kell a végén a `Console.ReadKey(true)`, ha a billentyű értéke nem is érdekel? Mi történne nélküle?

**Módosítsd:**

1. Rajzolj keretet a pálya köré `#` jelekből, és a labda azon **belül** pattogjon.
2. Számold a pattanásokat; a labda minden pattanásnál váltson színt.
3. A program 20 pattanás után álljon le, és írja ki a pattanások számát.
4. Legyen két labda, külön helyzettel és iránnyal. Mikor érdemes a labdából osztályt csinálni?

**Ellenőrizd:**

| Mit csinálsz? | Mi az elvárt eredmény? |
|---|---|
| Az eredeti program | a labda a 40 × 12-es területen pattog, nem hagy nyomot |
| A kerettel | a keret sértetlen marad; ha a labda „megeszi”, a feltételek határai maradtak a régiek |
| 20 pattanás után | leáll, és kiírja: `20 pattanás` |

## Gyakorló feladatok

1. **Átlós név.** Írd ki a nevedet átlósan: minden betű egy oszloppal jobbra és egy sorral lejjebb.
2. **Visszaszámlálás.** Nagy, középre írt számok 10-től 0-ig, másodpercenként, a végén `RAJT!` pirossal.
3. **Töltésjelző.** `[#####.....] 50%`, amely 5 másodperc alatt, ugyanabban a sorban telik meg.
4. **Sakktábla.** 8 × 8 mező, mindegyik két karakter széles, a háttérszín váltakozik (`Console.BackgroundColor`).
5. **Óra.** A képernyő közepén másodpercenként frissülő pontos idő, amíg le nem ütnek egy billentyűt.
6. **Írógép.** Egy szöveg betűnként jelenik meg, mintha gépelnék; az írásjelek után hosszabb szünettel.
7. **Hóesés.** Húsz hópehely (`*`) esik egyszerre, különböző sebességgel; aki leér, felül újra elindul.
8. **Reflexjáték.** Véletlen idő után megjelenik egy `X`; a program megméri, hány ezredmásodperc alatt ütnek le egy billentyűt. (`Stopwatch`)
9. **Oszlopdiagram.** Az `hourly-arrivals.txt` (16.7 feladat) adataiból rajzolj álló oszlopdiagramot, színes `█` karakterekkel.
10. **Saját játék.** Tervezz papíron, írd le három mondatban a szabályokat, és csak utána kódolj. Mutasd meg valakinek, aki nem tudja, hogyan kell játszani.
