# Változásnapló

A formátum a [Keep a Changelog](https://keepachangelog.com/) ajánlását követi, a verziószámok a [Semantic Versioning](https://semver.org/lang/hu/) szerint változnak.

## [1.0.3] – 2026-12-29

A hosszú, teljes programok a jegyzetből a repó mappáiba kerültek, a fájlnevek hivatkozások lettek. A feladatok szövege, száma és sorrendje nem változott.

### Új

- `samples` mappa: az 5–28. fejezet összefoglaló programjai (24 fájl), megjegyzésekkel, a fájl végén a program kimenetével. A kiadás zip fájljában is benne van.
- Hivatkozások: az adatfájlok, a kapott programok és a mintaprogramok neve feladatonként az első említésnél a fájlra mutat. A PDF-ben a kiadás címkéjéhez tartozó GitHub-oldal nyílik meg.

### Módosítva

- 5–28. fejezet, „Összefoglalás”: a mintaprogram és a kimenete helyett hivatkozás áll a `samples` megfelelő fájljára. A 8. fejezetben a `Pet` osztály a jegyzetben is maradt, mert a „Mit ír ki?” 2. kérdése erre épül.
- 5–29. fejezet, „Kapott program”, és a kiegészítő füzet kapott programja: a program szövege csak a `given-programs` fájljában van. A 12–14. és a 16–17. fejezetben egy-egy mondat ehhez igazodott.
- Az 1–4. fejezetben az összefoglaló és a kapott program továbbra is a jegyzetben olvasható.
- A jegyzet elején a letölthető fájlokról szóló rész: mi melyik mappában van.
- 27. fejezet: az összefoglaló program három algoritmusa több magyarázó megjegyzést kapott.

### Javítva

- PDF: a 29. fejezet ellenőrző listájának négyzetei nem lógnak ki a szedéstükörből.

## [1.0.2] – 2026-12-25

### Új

- 3.9 feladat (haladóknak): Neumann-gép. Egy kis számítógép, amelynek a memóriája egyetlen tömb, benne a program és az adat egymás mellett; a feladat végén Háttér doboz Neumann Jánosról és a tárolt programról. Három új fogalom a fogalomtárban.
- 2.7 feladat: mottó Salvador Dalí naplójából.

### Javítva

- 1.5 feladat, ellenőrző táblázat: a `(double)` elhagyása a `Math.Ceiling` zárójelében fordítási hiba (`CS0121`), nem rossz eredmény. Külön sorban szerepel a rossz helyre tett átalakítás: az fordul le, és ad hibaüzenet nélkül 2 buszt.
- 1.3 feladat, ellenőrző táblázat: a `double` típusú árfolyamnál a beolvasás is `double.Parse`, így a leírt egyetlen hiba jelenik meg.

### Módosítva

- A fejezetek táblázatából kikerült az állapotoszlop: mind a 29 fejezet átnézve, a jegyzet kész.

## [1.0.1] – 2026-12-25

Javítások a gyakorló feladatokban, miután mindet végigoldottuk a jegyzet eszközeivel. A feladatok száma és sorrendje nem változott.

### Javítva

- 13. fejezet, 4. („Olcsóbb járat”, új neve „Pontosabb járat”): egy célállomásra minden járat ugyanannyiba kerül, ezért olcsóbb sosem volt; a kérdés most a késésre vonatkozik.
- 9. fejezet, 8.: október a vizsgált hónap (szeptemberben egyszerre legfeljebb egy eszköz volt kint).
- 8. fejezet, 3. és a 8.2 továbbfejlesztése: olyan rendezési szempont, amelynél a hibás rendezés is látszik.
- 19. fejezet, 7.: a feladat megnevezi a díjszabást, és ellenőrző összeget ad.
- 15. fejezet, 8. és 20. fejezet, 7.: egyértelműbb kérdés.

### Módosítva

- A hiányzó eszközt a feladat szövege adja meg: kétdimenziós tömb kezdőértékekkel (3. fejezet, 10.), számból szöveg (4. fejezet, 10.), tíz alatti másodperc (5. fejezet, 10.), `IReadOnlyList<T>` (24. fejezet, 6.).
- 8. fejezet, 2. és 3.: jelzi, hogy a 7.4 feladat kell hozzájuk, ezért a rövid úton kihagyhatók.
- Pontosabb szöveg vagy ellenőrző érték: 1. fejezet, 3.; 9. fejezet, 5.; 12. fejezet, 3.; 22. fejezet, 3.
- 17.2 és 17.3 feladat: rövidebb forrásmegjelölés.

## [1.0.0] – 2026-12-24

A jegyzet teljes átdolgozása: 29 fejezet nyolc részben, az első programtól a szakmai vizsga konzolos feladatáig.

### Módosítva

- Új fejezetrend, 29 fejezet nyolc részben. A 0.17 fejezetei az új rendben: a régi 07–08. a 08–09. fejezet; a kivételkezelés (régi 16.1–16.3) a 10.; a LINQ (régi 09–13.) a 12–14. és a 16–17. (a halmazműveletek feladata, a régi 11.7, az új 15. fejezet első feladata); az osztályok mélyebben (régi 14.) a LINQ mögé került, a 18–20. fejezetbe (egységbe zárás két fejezetben, statikus tagok; a régi 14.6 „Konferencia” a 20. fejezet záró feladata); az öröklődés és a polimorfizmus (régi 15.1–15.3, 15.6) a 21–23., az interfész (régi 15.4–15.5) a 24., a tesztelhető kód (régi 16.4–16.7) a 25., a vizsgafelkészítés (régi 17.) a 29. fejezet. Új fejezetek helye: 07 (programozási tételek 2.), 11 (érték- és referenciatípus, egyenlőség, rekord, felsorolás), 15 (LINQ: halmazműveletek), 26 (adatbázis-kezelés), 27 (futásidő, keresés, rendezés, rekurzió), 28 (adatszerkezetek).
- A LINQ-fejezetek címe sorszám helyett azt mondja meg, mi lesz a sorozatból: érték, egy elem, sorozat, több sorozatból egy, csoportok.
- Az előlapon „Rövid út a vizsgáig”: mely fejezetekre építenek a vizsgaszintű feladatsorok.
- A hivatkozások, a kapott programok fájlneve (`given-programs/chNN-…`), az adatfájlok leírása (`data/README.md`) és az adatgenerátorok megjegyzései az új számokat követik. A generátorok új neve: `tools/gen_data_1.py`, `tools/gen_data_2.py`.
- Az Extra A fejezet külön füzet lett: `csharp-console-extras.md`; a `tools/build.sh` mindkét PDF-et elkészíti.
- 01. fejezet: színes kiírás már az 1.2 feladattól (a minták és a megoldások színt kaptak: keret, fejléc, kiemelt eredmény, hibaüzenet); a számtípusok teljes táblázata és a bővítő átalakítás (1.3); mi van a projekt mappájában (1.1); a szerkesztő négy eszköze (1.2); negyedik „Mit ír ki?” kérdés.
- 02. fejezet: a hatókör néven nevezve (2.3, 2.4); a hiba három fajtája (2.7); a `switch` utasítás `break`-jének magyarázata (2.8); színek a hibaüzenetekben és a 2.5, 2.6, 2.8 feladatban (a 2.6 szorzótáblája kiemeli a négyzetszámokat); a 2.8 színdoboza kikerült (a színt az 1.2 tanítja); negyedik „Mit ír ki?” kérdés a hatókörről.
- 03. fejezet: a `List<T>` típusparaméterének jelentése (3.2); ábra a 3.5 feladathoz (érték és hivatkozás a memóriában), mellette a verem, a halom és a szemétgyűjtés; színek a mintákban és a megoldásokban; a 6. gyakorló feladat `char[,]` helyett `bool[,]` táblát használ (a `char` a 4. fejezet anyaga); a cím kiegészült a szótárral.
- 04. fejezet: új 4.8 feladat haladóknak (reguláris kifejezés: rendszámok és időpontok kigyűjtése, bemenet ellenőrzése mintával); a 4.6 helyben megtanítja a legnagyobb megjegyzését (nem utal előre a 6. fejezetre); az 1. és a 2. gyakorló feladat összevonva, a 10. az első „Keresd meg!” feladat (dokumentációból kikeresendő metódus); színek a mintákban.
- 05. fejezet: a keresés és a prímvizsgálat zárt formában (ciklus, amely megáll a találatnál; egy `return` a metódus végén); saját `WriteLineColored` metódus váltja a kézzel állított színeket; a metódus hatóköre néven nevezve; „Mikor írj megjegyzést?” doboz; a „Mit ír ki?” negyedik blokkja; a 2. és a 3. gyakorló feladat összevonva, a 10. „Keresd meg!” feladat (`Math` osztály).
- 06. fejezet: új cím (Programozási tételek 1.: egy sorozat); a keresés, az eldöntés és a „mind” megálló ciklussal (6.3, 6.9, tételtábla, mintaprogram, „Mit ír ki?”, kapott program megoldása); a 6.8 a beépített rendezésé (két tömb együtt, medián), a buborékrendezés a 7.4-be kerül; a 2., a 9. és a 10. gyakorló feladat új (a régiek a 07. fejezetbe mennek), a 10. „Keresd meg!” feladat (`Array` osztály); színek.
- 6.8: a feladat adatai (a futók neve és ideje) kódblokkban is szerepelnek.
- 08. fejezet (a régi 07.): a `Program.cs` és az osztályfájlok viszonya, a `Main` metódus (8.1); alapértelmezett konstruktor és csak olvasható tulajdonság (8.2); `this` és dokumentációs megjegyzés (8.3); a 8.4 új 5. kérdése (a metódus a hivatkozás másolatát kapja), ábra a változókról és az objektumokról; színek a 8.1, 8.2, 8.3, 8.5 és 8.6 mintájában és megoldásában; két „Háttér” doboz (PascalCase és camelCase; a `null` története); a „Mit ír ki?” új 3. és 4. blokkja; két új gyakorló feladat (Hőmérők, „Keresd meg!”). A struktúra (`struct`) és a `record` a 11. fejezetbe került.
- 09. fejezet (a régi 08.): a 9.3 fájlrészlete a tényleges adatfájlt mutatja; a 9.4 terméke csak olvasható tulajdonságokkal készül; a 9.8 megmutatja a több utasításból álló számított tulajdonságot (`get { … }`); a szótárat ismerő továbbfejlesztések a 6.7-re hivatkoznak; színek a 9.1, 9.2, 9.6 mintájában és megoldásában; öt „Háttér” doboz (a fordított perjel, a pontosvesszős CSV, a kétjegyű évszám, a sorvégjelek, a JSON eredete); a „Mit ír ki?” új 4. blokkja (az időtartam részei és egésze). A 9.5 doboza a számokból megadott dátumot is mutatja (`new(2026, 10, 19)`).
- 10. fejezet (a régi 16.1–16.3): a 10.3 a korábbi fejezetek példáira hivatkozik (`Borrow`, `IndexOf`); a kapott program módosítása ciklussal és a `Program.cs` végére írt metódusokkal készül (LINQ és statikus osztály nélkül); saját fejezetzárás: mintaprogram, három „Mit ír ki?” blokk, tíz gyakorló feladat; a hibaüzenetek pirosak a mintákban és a megoldásokban; két „Háttér” doboz (az Ariane 5 kezeletlen kivétele, a verem és a Stack Overflow). A `donations.csv` egyik neve megváltozott.
- 12. fejezet (a régi 09.): a bevezető a hat LINQ-fejezet térképével; a dobozok a PDF-ben egyben maradnak; három „Háttér” doboz (a lambda szó eredete, a `MaxBy` kora, lekérdezés a nyelvben); a „Mit ír ki?” új 2. blokkja (objektumlista, üres sorozat, egész osztás a lambdában); a 10. gyakorló feladat „Keresd meg!”; a kapott program listája három részben.
- 13. fejezet (a régi 10.): a ciklusos minták a 6.3 megálló ciklusát követik, ugróutasítás nélkül (a 13.1 doboza, a 13.6 párbeszéde `do`–`while` ciklussal és külön metódussal, a kapott program három ciklusa); a `null` a 8.4 feladatra hivatkozik, az `is null` az új elem; két „Háttér” doboz (a „minden” és a „van olyan” jele, az üres igazság; miért éppen −1); a „Mit ír ki?” új 2. blokkja objektumlistán; a 10. gyakorló feladat „Keresd meg!”; a kapott program listája két részben.
- 14. fejezet (a régi 11.): a halmazműveletek a 15. fejezetbe kerültek (a „Tétel, LINQ, SQL” táblázat sora és a 14.7 egyik ötlete is); a dobozok a PDF-ben egyben maradnak; a `string.Join` és a másolás tétele ismétlésként szerepel; a 14.6 és a kapott program módosítása ugróutasítás nélkül; három „Háttér” doboz (az SQL szavai, kinek az ábécéje, a lusta kiértékelés); a „Mit ír ki?” új 2. blokkja objektumlistán, késleltetett végrehajtással; a 10. gyakorló feladat „Keresd meg!”.
- Pontosítások átnézés után: a 7.7 fogalmai (három építőelem, egy bejárat és egy kijárat, zárt forma) „Jó tudni” dobozba kerültek, a „Háttér” dobozban a történet maradt; 11.1: a Java értéktípusai; 11.3: a rekord egyenlősége és módosíthatatlansága egy szint mélyre ér (lista a rekordban); 11.4: a `CS8509` és a `CS8524` figyelmeztetés különbsége; 12.1: a lambda szó eredete Python-minta nélkül; 12.4: a `Count` az eddig tanult metódusok közül az egyetlen, amely feltételt fogad; 12.5: a lambdán belüli szorzás csendben túlcsordul, az első tényezőt kell `long` típusra váltani; 14.3: utalás a 11.2 és a 15.3 feladatra.
- „Más nyelvben” megjegyzések (rövid összevetés a Pythonnal és a JavaScripttel, főleg ott, ahol a nyelvek eltérnek): 11.2 (két külön lista egyenlősége), 12.1 (a JavaScript nyílfüggvénye), a 13. és a 14. fejezet táblázata után (`some`, `every`, `find`; `filter`, `map`, `sort`, és miben más a `Where` meg az `OrderBy`). A 11.2 doboza törhető lett.
- 16. fejezet (a régi 12.): a 16.1 a szótárat és a megszámlálást ismétlésként hozza (3.7, 6.7), új elemként a `TryGetValue` marad; a 16.2 dobozában ábra mutatja a `GroupBy` két szintjét; két új „Háttér” doboz (a népszámlálás számlálógépe, a táblázatkezelők kimutatása); a 16.6 doboza egyben marad; a „Mit ír ki?” második blokkot kapott (összesítés csoportonként, névtelen típus, `ToDictionary`, `TryGetValue`); az összefoglaló programban `TryGetValue` is szerepel; a kapott programban a pár típusa ki van írva; a gyakorló feladatok közül a 3. és a 4. egy feladat lett, a 10. „Keresd meg!” (`GroupBy` két lambdával, `ToLookup`).
- 16. fejezet, pontosítások: a műfajok átlagainak átlaga 3 479 (16.3); a sávok rendezése a tartalmuk szerint (16.6); a névtelen típus kiírása (16.5); „Más nyelvben” megjegyzés a hiányzó kulcsról (16.1) és az `Object.groupBy` függvényről (a fejezet végén).
- 17. fejezet (a régi 13.): a fejrész kimondja, hogy a feladatokhoz nem kell ugróutasítás, kivételkezelés, rekord és halmazművelet; a 17.1 adatleírása szól a kétféle rendszámról; a dobozok egyben maradnak a PDF-ben; két új „Háttér” doboz (Nemes Tihamér, a Perseidák); „Más nyelvben” megjegyzés az időtartam típusáról (17.4); a kérdés–eszköz tábla hivatkozásai pontosabbak, és új sora van a halmazműveletekről; a „Mit ír ki?” második blokkot kapott (hiányzó adat, futó összeg, szomszédok, `TimeSpan`); a túl hosszú kódsorok kettébontva; a gyakorló feladatok közül az 1. és a 2. egy feladat lett, a 10. „Keresd meg!” (dátum- és időformátumok); a 17.1 és a 17.2 lépései kimondják a kiírás sorrendjét, ahol a minta rendezett.
- 18. fejezet (a régi 14. első fele): új bevezető az objektumorientált programozás eredetéről (szoftverválság, Simula, Alan Kay, Smalltalk) és három alapelvéről; két „Háttér” doboz (sejtek és üzenetek; információelrejtés); a 18.1 és a 18.2 átdolgozva (a mező fogalma itt jelenik meg; a metódusok egy kijáratúak); három új feladat: 18.3 Termosztát (tulajdonság ellenőrzéssel, `get`, `set`, `value`; mezőből tulajdonság a Visual Studióval), 18.4 Számlák (csak olvasható adatok, változtathatatlan objektum; „Ki adhat neki értéket?” táblázat), 18.5 Esővízgyűjtő hordók (záró feladat a `barrel-events.txt` fájllal; privát segédmetódus); saját összefoglalás, mintaprogram, két „Mit ír ki?” blokk, tíz gyakorló feladat. A parkolóház kapott programja ide került (`given-programs/ch18-parking-garage.cs`). „Más nyelvben” megjegyzés a privát tagokról (18.2) és a `const` szóról (18.4). A 18.4 továbbfejlesztése rákérdez a nagy összegű számla áfájára (az `int` határa).
- 19. fejezet (a régi 14. közepe): három új és két átdolgozott feladat: 19.1 Időpontfoglalás (több konstruktor, `this(…)`; alapértelmezett paraméterérték), 19.2 Iskolarádió (az objektum saját listája: `readonly` mező, másolat kifelé), 19.3 Gépjárműadó (új kapaszkodó: tárolt adat, számított tulajdonság vagy metódus), 19.4 Termékkészlet (a régi 20.1 átírva együttműködő objektumokra: a bevételt a `Shop` objektum őrzi, nem statikus tag; felsorolás mint eredmény, metódus-túlterhelés), 19.5 Szakkörök (záró feladat a `clubs.csv` és a `club-signups.csv` fájllal); egy „Háttér” doboz (Demeter törvénye); saját összefoglalás, mintaprogram, két „Mit ír ki?” blokk, új kapott program (`given-programs/ch19-buffet-order.cs`), tíz gyakorló feladat. „Más nyelvben” megjegyzés a konstruktorokról (19.1) és a `readonly` mezőről (19.2). A 19.1 ellenőrző táblája szól az éjfélen átnyúló foglalásról; a 19.4 „Háttér” doboza az objektum saját részeit is felsorolja.
- 20. fejezet (a régi 14. vége): új bevezető (a példánytag és a statikus tag összevetése); három új feladat: 20.1 Rajtszámok (privát statikus számláló, statikus tulajdonság, gyártó metódus: `Parse`), 20.3 Uszodabelépő (`const` és `static readonly`; a közös, írható adat veszélye), 20.4 Eredménylista (bővítő metódus; így készült a LINQ); a 20.2 Átváltó segédosztályból kikerült a számláló (a statikus osztály eredménye csak a paraméterektől függ); a 20.5 Konferencia doboza kapaszkodó lett; egy „Háttér” doboz (a `static` szó eredete); saját összefoglalás, mintaprogram, három „Mit ír ki?” blokk, új kapott program (`given-programs/ch20-quiz-game.cs`), tíz gyakorló feladat. „Más nyelvben” megjegyzés a statikus tagokról (20.1) és a típusok utólagos bővítéséről (20.4). A 18–20. fejezet régi közös zárása megszűnt.
- 21. fejezet (a régi 15. eleje): új bevezető (az „egyfajta” kapcsolat, osztálydiagram); a 21.1 Járműpark átdolgozva (az örökölt `AgeIn` metódus; a típus szerinti kérdések a 21.4-be kerültek); négy új feladat: 21.2 Hős és varázsló (mit lát a leszármazott: `private`, `protected`), 21.3 Leltár (több szint, a konstruktorok sorrendje, az `object` mint közös ős, `GetType`), 21.4 Milyen típusú valójában? (a változó és az objektum típusa, `is`, `OfType`, átalakítás zárójellel; a `devices.csv` fájllal), 21.5 Ingatlanhirdetések (záró feladat a `real-estate.csv` fájllal); két ábra (osztálydiagramok); egy „Háttér” doboz (a `base` és a `super` szó eredete); saját összefoglalás, mintaprogram, három „Mit ír ki?” blokk, új kapott program (`given-programs/ch21-school-library.cs`), tíz gyakorló feladat. „Más nyelvben” megjegyzés az ős konstruktorának hívásáról (21.1) és a láthatóságról (21.2).
- 22. fejezet (a régi 15. közepe): új bevezető (a 21.4 típusvizsgálatai helyett felülírás); a 22.1 Flottadíj átdolgozva (a 21.1 osztályait folytatja; a lemaradt `override` és `virtual` hibái az ellenőrző táblában; az `is` és a `new` kikerült belőle); négy új feladat: 22.2 Lovag és troll (az ős metódusának kiegészítése: `base.Metódus()`), 22.3 Két leltár (egyenlőség saját szabály szerint: `Equals` és `GetHashCode`; a `devices-recount.csv` fájllal), 22.4 Kártyapakli (öröklés vagy tartalmazás; lezárt osztály), 22.5 Bérlista (záró feladat a `staff.csv` fájllal); egy ábra (öröklés és tartalmazás); két „Háttér” doboz (miért kell kiírni a `virtual` szót; a *Design Patterns* tanácsa); saját összefoglalás, mintaprogram, három „Mit ír ki?” blokk, új kapott program (`given-programs/ch22-room-rates.cs`), tíz gyakorló feladat. „Más nyelvben” megjegyzés a felülírásról (22.1) és az egyenlőségről (22.3).
- 23. fejezet (a régi 15. vége): új bevezető és ábra (ős típusú lista, többféle objektum); három új feladat: 23.1 A teknős és a nyúl (polimorfizmus: új osztály a főprogram ciklusának átírása nélkül), 23.3 Melyik fut le? (jósolós feladat: felülírás, elfedés a `new` szóval, túlterhelés), 23.4 Díjcsomagok (típuskód vagy felülírás: ugyanaz a program kétféleképpen, összehasonlító táblázattal; típusminta a `switch` kifejezésben); a 23.2 Alakzatok és a 23.5 Állatmenhely átdolgozva (absztrakt osztály és metódus, `protected` konstruktor, `DateOnly`); egy „Háttér” doboz (honnan jön a polimorfizmus szó); saját összefoglalás, mintaprogram, három „Mit ír ki?” blokk; a kapott program (`given-programs/ch23-ticket-office.cs`) rövidebb lett, a fajtát két `switch` kifejezés kezeli benne; tíz gyakorló feladat. „Más nyelvben” megjegyzés a közös ős nélküli listáról (23.1) és az absztrakt osztályról (23.2).
- 24. fejezet (a régi 15.4–15.5): új bevezető (szerződés megvalósítás nélkül); a 24.1 Rendezhető termékek és a 24.2 Szállítási módok átdolgozva (egyszerűbb `CompareTo`, `Min` és `Max` saját típuson; a hibakódok az ellenőrző táblában; „Jó tudni” doboz a már használt beépített interfészekről); három új feladat: 24.3 Úszik, repül, vagy mindkettő? (egy ős, több interfész; összehasonlító táblázat: ősosztály vagy interfész), 24.4 Cserélhető kocka (interfész típusú mező, a megvalósítást a konstruktor kapja; próbakocka megadott dobásokkal), 24.5 Kosár és szállítás (záró feladat a `cart.csv` fájllal, a 24.2 osztályainak újrahasznosításával); két „Háttér” doboz (miért csak egy ős; a *Design Patterns* másik tanácsa); saját összefoglalás, mintaprogram, három „Mit ír ki?” blokk, új kapott program (`given-programs/ch24-smart-home.cs`), tíz gyakorló feladat. „Más nyelvben” megjegyzés a szerződés nélküli metódushívásról (24.2, 24.4).
- 25. fejezet (a régi 16. második fele): új bevezető (a 24.4 cserélhető kockájára épít); a 25.1 doboza táblázatban veti össze, ki darabolhatja a sort (konstruktor, gyártó metódus, külön értelmező osztály); a 25.2 a közös, írható statikus adatnál a 20.3-ra hivatkozik, a táblázata negyedik sort kapott (idő és véletlen a metódusban); a 25.3 Első egységtesztek részletesebb (attribútum, a teszt neve, minden teszt önálló; „Jó tudni” doboz a Visual Studio lépéseiről; az ellenőrző tábla hibái lefuttatva: `CS0122`, `xUnit1000`); új feladat: 25.4 Közös osztálykönyvtár (osztálykönyvtár, projekthivatkozás, névtér, `public` és `internal`; ábra a négy projektről; a tesztek az átrendezés védőhálója); a 25.5 Kvízmester három projektben készül (program, könyvtár, tesztek), a keverés `ToArray` hívással másol; egy „Háttér” doboz (az xUnit család eredete); „Más nyelvben” megjegyzés a 25.3-ban (teszt a Node.js-ben és a Pythonban) és a 25.4-ben (modulok, `export` és `import`); saját összefoglalás, mintaprogram, három „Mit ír ki?” blokk; új kapott program (`given-programs/ch25-taxi-meter.cs`); tíz gyakorló feladat.
- PDF: a táblázatok kódrészleteiben a függőleges vonal előtt nem jelenik meg többé visszaperjel (`tools/pdf/collection_preprocess.py`; a 2. fejezet két helyét is érintette).
- Mintaadat: a `coding-contest.csv` és a `run-results.csv` fájlban öt versenyző keresztneve megváltozott (a `tools/gen_data_2.py` névlistájával együtt); a 17.5 mintája követi.
- A Visual Studio lépései a 2026. decemberi változaton végigpróbálva és pontosítva: a projektnév megadása és a Framework mező (1.1); a sablon egy- vagy kétsoros változata (1.1); a konzolablak záró sorai (1.1); menüútvonal a billentyűparancsok mellett, mert azok a beállítástól függnek (1.2); a Locals és a Watch ablak helye (2.7); legfelső szintű utasításoknál a kiemelés neve *Extract local function* (5.1).
- A forrásmegjelölés a fejezetek fejtáblájában áll, a borítóról lekerült.
- 01–03. fejezet: „Más nyelvben” megjegyzések az egész osztásnál (1.5), az összetett feltételnél (2.2), a hátultesztelő ciklusnál (2.4) és a listánál (3.2); az 1.3 számtípus-doboza a PDF-ben két oldalra törhet (az előző oldal fele így nem marad üresen); az 1.2, az 1.4 és az 1.7 „Háttér” doboza rövidebb. Az előlap „Hogyan használd?” része szól a „Más nyelvben” megjegyzésekről és a fogalomtárról.
- PDF, táblázatok: nyolc összehasonlító táblázat fejsora megjelenik (1.1, 11.1, a 20. fejezet bevezetője, 20.3, 22.4, 23.4, 24.3, 26.5): az üres első fejléccella miatt a teljes fejsor kimaradt. A fejsorba írt kód megtartja a kis- és nagybetűit (`const`, `First`, `a == b`).
- PDF, tördelés: a 11.3 egyik túl széles kódrészlete miatt a böngésző az egész dokumentumot lekicsinyítette; a sor átfogalmazva, a tördelés a tényleges méretben készült újra. Kilenc „Új elem” doboz két oldalra törhet (5.4, 5.5, 5.6, 6.5, 10.1, 10.3, 12.4, 14.2, 14.6); az összefoglaló, a „Mit ír ki?” és a kapott program kódja a rész teljes hosszában törhet; hosszú fájllistához új jelző: `<!-- pdf-code-breakable -->` (22.4); a fejezetzáró dobozzal a gyakorló feladatok utolsó eleme marad egy oldalon. Emiatt néhány felsorolás egy sorral rövidebb (6.6, 19.1, 28.4), a 17.2 adatrészlete és mintája is egy-egy sorral.
- 19–20. fejezet: „Olvasnivaló a fejezethez” sor (konstruktor, alapértelmezett és nevesített paraméter, tulajdonság; módosítók, bővítő metódus).

### Hozzáadva

- 3.7 (új): Szótárfüzet: a szótár (`Dictionary<TKey, TValue>`) bevezetése: kulcs és érték, felvétel, olvasás, `ContainsKey`, bejárás (`KeyValuePair`), „Lista vagy szótár?” doboz. A Szekrénysor száma 3.8 lett. A fejezet összefoglalása, mintaprogramja és a „Mit ír ki?” egy-egy szótáras résszel bővült; a 8. gyakorló feladat új (Fővárosok), a fordított sorrendű kiírás a 7. feladat része lett.
- 6.7 (új): Szavazás: megszámlálás szótárral (kétágú minta), szélsőérték a szótár párjain. A Sorba rakva száma 6.8, a Kockadobás-statisztikáé 6.9 lett. A tételtábla, a mintaprogram és a „Mit ír ki?” kiegészült; a 7. gyakorló feladat szótáras résszel bővült.
- 07. fejezet (új): Programozási tételek 2. Szétválogatás (7.1); metszet, unió és különbség ciklussal (7.2); összefuttatás (7.3); buborékrendezés korai megállással (7.4); minimumkiválasztásos rendezés, az összehasonlítások és a cserék száma (7.5); záró feladat (7.6); a strukturált programozás tétele és az ugróutasítások, a zárt és az ugróutasításos forma egymás mellett (7.7). Öt ábra, összefoglalás mintaprogrammal, „Mit ír ki?”, kapott program (`ch07-team-points.cs`), tíz gyakorló feladat.
- 9.7 (új, kitekintő): Mentés JSON-ba: a JSON formátum, sorosítás és visszaalakítás (`JsonSerializer`), `File.WriteAllText` és `File.ReadAllText`, a két olvashatósági beállítás; a Hívásnapló száma 9.8 lett.
- 10.4 (új): A kivétel útja: a kivétel terjedése a hívások között, a veremnyom olvasása, a `finally` áthaladó kivételnél, és hogy hol érdemes a kivételt elkapni.
- 10.5 (új, záró): Tábori jelentkezések: hibás sorokat tartalmazó fájl feldolgozása (`camp-registrations.csv`), szabályok a konstruktorban, a hibás sorok listája fájlba.
- 11. fejezet (új): Érték- és referenciatípus. Osztály vagy struktúra? (11.1); egyenlőség: `==` és `Equals` osztályon, struktúrán, szövegen (11.2); rekord, adat szerinti egyenlőség, `with` (11.3); felsorolás, `Enum.TryParse`, `switch` kifejezés, állapotdiagram (11.4); záró feladat: Parkolóház (11.5); összefoglalás mintaprogrammal, négy „Mit ír ki?” blokk, kapott program (`ch11-tickets.cs`), tíz gyakorló feladat; négy „Háttér” doboz; két ábra (`fig-11-class-struct.svg`, `fig-11-order-states.svg`); új adatfájlok: `pizza-orders.csv`, `parking.csv`.
- 15. fejezet (új): Több sorozatból egy. Metszet, különbség, unió (`Intersect`, `Except`, `Union`) a 7.2 feladat ciklusai helyett (15.1); szimmetrikus különbség két képlettel, a halmaz mint típus: `HashSet<T>` (15.2); halmazműveletek objektumokon kulcs szerint (`DistinctBy`, `ExceptBy`, `IntersectBy`, `UnionBy`) és rekorddal (15.3); összefűzés és párosítás: `Concat`, `Zip`, szomszédos elemek párjai (15.4); záró feladat: Tavaszi és őszi leltár, két állapot összehasonlítása (15.5); „Tétel, LINQ, SQL” táblázat, összefoglalás mintaprogrammal, két „Mit ír ki?” blokk, kapott program (`ch15-attendance.cs`), tíz gyakorló feladat; három „Háttér” doboz (a Venn-diagram, a cipzár, a `diff`); két ábra (`fig-15-set-operations.svg`, `fig-15-symmetric-difference.svg`); új adatfájlok: `inventory-spring.csv`, `inventory-autumn.csv`.
- 26. fejezet (új): Adatbázis-kezelés (SQLite). Az első adatbázis: a `Microsoft.Data.Sqlite` NuGet-csomag, kapcsolat, parancs, paraméter, `CREATE TABLE` és `INSERT`, az SQL külön osztályban, osztálykönyvtárban (26.1); lekérdezés listába: olvasó, a sorból rekord, `ExecuteScalar` (26.2); SQL injection kipróbálva és kijavítva paraméteres lekérdezéssel (26.3); második tábla idegen kulccsal, `UPDATE`, `DELETE`, tranzakció; ábra a két tábláról (26.4); ugyanaz a három kérdés LINQ-val és SQL-ben (`JOIN`, `GROUP BY`), „mikor melyik?” táblázat (26.5); záró feladat: Kölcsönzőpult, négy projektben, hiányzó értékkel (`NULL`) és tesztekkel (26.6); két „Háttér” doboz (az SQLite története, Bobby Tables); „Más nyelvben” megjegyzés a 26.2-ben (a Python `sqlite3` és a Node.js `node:sqlite` modulja ugyanazt a fájlt nyitja meg); összefoglalás, mintaprogram, három „Mit ír ki?” blokk, kapott program (`given-programs/ch26-high-scores.cs`), tíz gyakorló feladat. Új adatfájlok: `pizza-menu.csv`, `pizza-order-log.csv`, `rental-items.csv`, `rental-log.csv`. A csomagból a projekt .NET-változatához tartozó (10.0.x számú) legfrissebb változat kell: „Jó tudni” doboz a 26.1 feladatban.
- 27. fejezet (új): Futásidő, keresés, rendezés, rekurzió. Lépésszám és mért idő (`Stopwatch`), a nagy O jelölés, memóriaigény (27.1); bináris keresés lépésenként (27.2); keresések versenye egymillió elemen: lineáris keresés, bináris keresés, halmaz (27.3); az első megfelelő elem bináris kereséssel, `Array.BinarySearch` és a negatív eredmény (27.4); beszúrásos rendezés, összevetés a 7. fejezet két rendezésével (27.5); rekurzió: megállási feltétel, hívási verem, faktoriális (27.6); Fibonacci rekurzívan, ciklussal és emlékező rekurzióval (27.7); gyorsrendezés: felosztás, támpont, a beépített rendezés (27.8); záró feladat: négy rendezés versenye közös absztrakt őssel, három kiinduló sorrenden (27.9). Hat ábra (`fig-27-….svg`), két „Háttér” doboz (a bináris keresés hibái, a gyorsrendezés születése), két „Más nyelvben” megjegyzés (27.4, 27.6); összefoglalás bonyolultsági táblázattal és mintaprogrammal, négy „Mit ír ki?” blokk, kapott program (`given-programs/ch27-common-customers.cs`), tíz gyakorló feladat. Új adatfájl nincs; a 27.4 a `trains.csv` fájlt használja.
- 28. fejezet (új): Adatszerkezetek. Verem: zárójelek ellenőrzése, a `Stack<T>` műveletei (28.1); sor: ügyfélhívó, a `Queue<T>` műveletei (28.2); saját láncolt lista csomópontokból: beszúrás, törlés, bejárás, a beépített `LinkedList<T>`, mért különbség a lista elejére szúrásnál (28.3); szótár és halmaz belülről: hasítófüggvény, vödrök, saját névhalmaz, és hogy miért jár együtt az `Equals` és a `GetHashCode` (28.4); bináris keresőfa: beszúrás, keresés, rendezett bejárás, magasság, az elfajult fa és a `SortedSet<T>` (28.5); mappa mérete rekurzívan: `Directory`, `Path`, `FileInfo` (28.6); záró mérés: melyik gyűjtemény mire való, öt művelet négy gyűjteményen (28.7). Négy új ábra, két Háttér doboz (a verem története, a hasítás története), összefoglaló táblázat a műveletek idejéről, négy „Mit ír ki?” blokk, kapott program (képernyők előzményei), tíz gyakorló feladat.
- 29. fejezet (a régi 17.): a bevezetőben új táblázat mutatja, a konzolos feladat melyik lépése hol van a jegyzetben; a 29.2 hibaüzenet-táblázata három sorral bővült (`CS0266`, `Sequence contains no elements`, `NullReferenceException`); a beadás előtti ellenőrzőlista a 29.2 végére, a feladatsorok elé került; a hivatkozások az új számozást követik. A három feladatsor, a kapott program és a villámkérdések eredményei változatlanok.
- 1.3: „Típusok három nyelvben” doboz: ugyanaz a négy sor Pythonban, JavaScriptben és C#-ban (a fő példa a `"5" * 3`); statikusan és dinamikusan típusos nyelv, szigorú és engedékeny típuskezelés, kacsatípusosság.
- Fogalomtár a jegyzet végén: mintegy 180 fogalom betűrendben, magyar és angol névvel, egymondatos magyarázattal és azzal a feladattal, ahol először előkerül.
- PDF: a minta kimenetek színesek lehetnek. A színeket a blokk előtti `<!-- színek: … -->` megjegyzés adja meg, amelyet a `tools/conshot.py` a program tényleges futásából rögzít.
- Ábrák: SVG-fájlok az `img` mappában (`fig-NN-….svg`), a jegyzetben képként hivatkozva; a PDF-ben a kép alatt megjelenik a leírása.
- PDF: a hosszú, ábrás doboz oldalak között törhet (`<!-- pdf-breakable -->` a doboz címe után); két kódváltozat egymás mellett táblázatban (`class="compare"`).
- Képernyőképek (`img/shot-NN-….jpg`): a Visual Studio indítóablaka, a sablonválasztás, az *Additional information* lap, a fő nézet számozott részekkel, fordítási hibák az Error Listben, a konzolablak és a *Create a Git repository* ablak (1.1); kódkiegészítés (1.2); megállás töréspontnál a Locals ablakkal és a hibakereső gombjai (2.7); az *Add New Item* ablak (8.1); az xUnit-sablon kiválasztása és a *Test Explorer* (25.3); a *Solution Explorer* négy projekttel (25.4); a NuGet-csomagkezelő (26.1).
- „Jó tudni” doboz a 2.1 feladatban arról, miért lát a diák a konzolablakban kötőjelet a minta gondolatjele helyett (a Windows konzolablakának alap jelkészlete), és hogyan állítható át a kiírás UTF-8-ra (`Console.OutputEncoding`). Ahol a jel el is tűnne (15.2, 20.4, Kiegészítő A.4), a feladat a program elejére kéri ezt a sort.
- 4.9 (új): Titkosírás: Caesar-kód a magyar szövegek betűivel (az ábécé konstansban, körbejárás a `%` művelettel, `char.ToLower` és `char.ToUpper`, visszafejtés a kiegészítő kulccsal); „Háttér” doboz Alan Turingról: az Enigma megfejtése, a Turing-gép és a Turing-teszt, az 1952-es elítélése és a brit állam későbbi bocsánatkérése. A 4. fejezet 8. gyakorló feladata a Caesar-kód helyett a Kódfejtő (ismeretlen kulcs keresése próbálgatással).
- „Jó tudni” doboz a 4.1 feladatban a magyar kettős betűkről a keresésben: magyar beállítású gépen a `StartsWith`, az `EndsWith`, az `IndexOf` és a `LastIndexOf` szöveges paraméterrel az sz-t egy betűnek veszi (`"Szabó".StartsWith("S")` hamis), karakterrel nem; utalás a 4. fejezet összefoglalásában, a 13.4 és a 14.4 feladatnál.
- 1.1: „A Visual Studio fő nézete” és „A projekt feltöltése GitHubra” doboz.
- PDF: háttérdoboz. Az a doboz, amelynek a címe „Háttér:” kezdetű, eltérő háttérszínt kap: ezek leíró, történeti részek, a feladatok megoldásához nem kellenek.
- „Háttér” dobozok a 01–07. fejezetben (húsz darab), a feladatok végén: a „Hello, World!” eredete, a C# családfája, a bitek és az `int` felső határa, a .NET működése, a szoftverfejlesztés modelljei (01.); George Boole és a logikai típus, a szökőév szabálya, az `i` ciklusváltozó, az első „bug” (02.); a nulláról induló index, a szemétgyűjtés (03.); az ASCII-tól a Unicode-ig, a reguláris kifejezés eredete (04.); az első alprogramok, a DRY elv (05.); a „programozási tétel” szó, Gauss összege (06.); összefuttatás lyukkártyákkal és Neumann János rendezőprogramja, a buborékrendezés neve, a strukturált programozás tétele (07.).
- Ellenőrzők: `tools/check_refs.py` (a fejezet- és feladathivatkozások létezőre mutatnak-e, melyik mutat előre) és `tools/check_order.py` (egy nyelvi eszköz csak a tanítása után szerepel-e a kódokban).
- PDF, oldaltörések: a táblázat törésének mindkét oldalán legalább három sor marad (a hat sornál rövidebb táblázat nem törik); a hosszú kódblokk csak logikai határon törhet (egy bekezdés, ciklus, elágazás vagy metódus egy oldalon marad, a típus a tagjai között törhet); a hosszú minta kimenet a csoportjai között törhet; a csak címkéből álló sor nem marad egyedül az oldal alján; a kód vagy az ábra előtti bekezdés nem törik ketté, a táblázatot bevezető lista utolsó eleme a táblázatával marad (`tools/pdf/page_breaks.js`, `notes.css`).
- Kiadás: a letölthető fájlok neve `CSharpConsoleNotes2026ByJZv<verzió>.pdf` és `CSharpConsoleExtras2026ByJZv<verzió>.pdf`; a feladatok fájljai (a `data` és a `given-programs` mappa) külön zipben is letölthetők (`CSharpConsoleFiles2026ByJZv<verzió>.zip`). A három fájlt a `tools/release.sh` állítja elő. A jegyzet eleje megmondja, honnan tölthető le a zip.
- `.gitattributes`: a kiadások automatikus forráskód-csomagjaiba csak a README, a licenc, a változásnapló, a `data` és a `given-programs` mappa kerül.

### Eltávolítva

- Az előlapról a 0.17-es kiadáshoz viszonyító számozási táblázat, a README-ből a „Régi és új számozás” szakasz.

## [0.17] – 2026-12-23

Elkészült a hiányzó három fejezet és a szorgalmi Extra A, így mind a 17 fejezet kész; a lektorálás hátravan.

### Hozzáadva

- 13. fejezet: LINQ 5.: vizsgaszintű feladatsorok: négy vegyes feladat (tankolás, programozási verseny, névnapok, meteorok), két teljes, 30 pontos feladatsor (futóverseny, csomagautomata), „Milyen kérdésre mi a válasz?” táblázat, összefoglalás, „Mit ír ki?”, kapott program (`given-programs/ch13-contest-report.cs`), tíz gyakorló feladat.
- 16. fejezet: Kivételkezelés és tesztelhető kód: hét feladat (hiányzó fájl, hibás sorok, saját szabály `throw`-val, a sor értelmezésének helye: konstruktor, `Parse` és külön osztály, a bekérés, a számolás és a kiírás szétválasztása, első xUnit-tesztek, kvízjáték), összefoglalás, „Mit ír ki?”, kapott program (`given-programs/ch16-donations.cs`), tíz gyakorló feladat.
- 17. fejezet: Vizsgafelkészítés: az első tíz perc, részpontok mentése, három teljes, 15 pontos, 55 perces feladatsor (naperőmű, rádió, madárgyűrűzés) pontozással és időtervvel, ellenőrzőlista, nem forduló kapott program (`given-programs/ch17-unfinished.cs`), tíz villámkérdés.
- Extra A: Konzolgrafika és játékok: hat szorgalmi feladat (csillagos ég, mozgó név, keretek, futam, lombhullás, csillaggyűjtő játék), összefoglalás, „Mit ír ki?”, kapott program (`given-programs/chA-bouncing-ball.cs`), tíz gyakorló feladat.
- 14–15. fejezet végén összefoglalás mintaprogrammal, egy-egy új „Mit ír ki?” kérdés, kapott program (`given-programs/ch14-parking-garage.cs`, `ch15-ticket-office.cs`), tíz-tíz gyakorló feladat és „Vizsgaszemmel”.
- Tizenhárom új adatfájl és a generátoruk (`tools/gen_data_13_17.py`).

### Módosítva

- 14–15. fejezet: az adatfájlok (`cars.csv`, `talks.csv`, `vehicles.csv`, `animals.csv`) oszlopnevei magyarok, ékezet nélkül, mint a többi fájlban; a `vehicles.csv` járműtípusai is magyarok (`személyautó`, `teherautó`, `motor`). Az adatok és a feladatok eredményei nem változtak.
- Kódminták: az elágazások és ciklusok törzse mindenhol kapcsos zárójelben.
- PDF: nincs többé üres oldal a fejezetek előtt.
- Borító: a két iskola címere, a centrumok és az iskolák neve a saját címerük alatt.

## [0.14] – 2026-12-09

Elkészült az alapozó rész (01–07. fejezet), így 14 fejezet kész; a verziószám ettől kezdve az elkészült fejezetek számát mutatja. Bekerültek a v0.3 független átnézésének javításai is.

### Hozzáadva

- 01. fejezet: Első programok C#-ban (projekt, kiírás, bekérés, típusok, számolás): hét feladat, összefoglalás, „Mit ír ki?”, kapott program (`given-programs/ch01-pizza.cs`), tíz gyakorló feladat.
- 02. fejezet: Elágazások és ciklusok; hibakeresés lépésenként: nyolc feladat (köztük töréspontos hibakeresés), összefoglalás, „Mit ír ki?”, kapott program (`given-programs/ch02-pin.cs`), tíz gyakorló feladat.
- 03. fejezet: Tömb, lista, érték- és referenciatípus: hét feladat (köztük kétdimenziós tömb és az érték- és referenciatípus összevetése), összefoglalás, „Mit ír ki?”, kapott program (`given-programs/ch03-shopping-list.cs`), tíz gyakorló feladat.
- 04. fejezet: Szövegek: hét feladat (köztük tartomány, darabolás több elválasztóval és `StringBuilder`), összefoglalás, „Mit ír ki?”, kapott program (`given-programs/ch04-monogram.cs`), tíz gyakorló feladat.
- 05. fejezet: Metódusok: nyolc feladat (köztük tuple visszatérési érték, tömb paraméter és metódus kiemelése refaktorálással), összefoglalás, „Mit ír ki?”, kapott program (`given-programs/ch05-test-scores.cs`), tíz gyakorló feladat.
- 06. fejezet: Programozási tételek ciklussal: nyolc feladat (összegzés, megszámlálás, szélsőérték, eldöntés, keresés, kiválasztás, kiválogatás, gyakoriság, rendezés; ismételhető véletlen 2026-os maggal), tételtáblázat, összefoglalás, „Mit ír ki?”, kapott program (`given-programs/ch06-winter-temperatures.cs`), tíz gyakorló feladat.
- 07. fejezet: Saját típus: osztály és objektum: hat feladat (osztály és tulajdonság külön fájlban, objektuminicializáló, konstruktor, `ToString`, metódus és számított tulajdonság az osztályban, a változó hivatkozást tárol, `struct` és `null`, a tételek objektumlistán, menüs program), összefoglalás, „Mit ír ki?”, kapott program (`given-programs/ch07-shopping-cart.cs`), tíz gyakorló feladat.
- A fejezetek fejtáblájában **Forrás** sor jelzi, mely feladatok készültek Molnár Judit Zita feladatai alapján; a borító és a README közreműködői sora erre utal.

### Módosítva

- A „Vizsgaszemmel” dobozok (08–12. fejezet) felsorolásként, csapdánként egy ponttal.
- Időpont formázása egyszerűbben: `{t:HH:mm}` a `{t:HH\\:mm}` helyett (9.1, 14.6, a 10. fejezet kapott programja, `Train.cs`, `Concert.cs`); a 8.7 feladatnál megjegyzés arról, hogy időtartamnál (`TimeSpan`) kell a `\\`.
- 8.1: „Jó tudni” a `dotnet run` paranccsal indított program útvonaláról.
- 09. fejezet, „Tétel, LINQ, SQL”: megjegyzés a `LIMIT` és a `TOP` eltéréséről.
- 14–15. fejezet: az „Új elem” jelölések rendbetétele (a `TimeOnly` a 14.6 feladatban és az `InvariantCulture` a 15.3 feladatban ismétlés; a 15.6 feladatban a `protected` és a `DateOnly` új elemként szerepel); megjegyzés a statikus, változó adat hátrányáról (14.3); a kimeneti fájlok neve kötőjeles (`sorted-shapes.txt`, `shelter-2026-12-01.csv`); a 14.4 feladat ismétlődő példája törölve.
- 15.4: `CompareTo(Product other)` a `#nullable disable` beállításhoz igazítva, magyarázattal.
- Fejezetlista: a 02. fejezet címében megjelenik a hibakeresés.
- `using` deklaráció (`using StreamWriter writer = new(…);`) a `using` blokk helyett a 08. fejezet mintáiban és a 09–12. fejezet kapott programjaiban; a blokkos forma csak ott marad, ahol ugyanazt a fájlt a program újra megnyitja (8.6 „Új elem”, 8. fejezet „Mit ír ki?” 3.). 12.7: a két olvasó külön nevet kap.

## [0.3] – 2026-12-09

Az első kiadott változat: a fájlkezelés, a LINQ négy fejezete és a két objektumorientált fejezet. A többi fejezet tervezett.

### Hozzáadva

- A jegyzet eleje: célok és elvek, fejezetlista, „Hogyan használd?”.
- 08 – Fájlkezelés: adatok beolvasása és mentése (7 feladat).
- 09 – LINQ 1.: lambda, megszámlálás, összegzés, szélsőérték (6 feladat).
- 10 – LINQ 2.: eldöntés, kiválasztás, keresés (7 feladat).
- 11 – LINQ 3.: kiválogatás, leképezés, rendezés (8 feladat).
- 12 – LINQ 4.: csoportosítás és szótár (8 feladat).
- 14 – Osztályok mélyebben: egységbe zárás, statikus tagok (6 feladat).
- 15 – Öröklődés, polimorfizmus, interfész (6 feladat).
- A 08–12. fejezet végén összefoglalás mintaprogrammal, „Mit ír ki?” kérdések, módosítandó kapott program és tíz gyakorló feladat; a LINQ-fejezetekben „Tétel, LINQ, SQL” táblázat.
- Adatfájlok a `data` mappában (leírás: `data/README.md`), kapott programok a `given-programs` mappában.

[1.0.3]: https://github.com/JuhaszZoltan/CSharpConsole2026/releases/tag/v1.0.3
[1.0.2]: https://github.com/JuhaszZoltan/CSharpConsole2026/releases/tag/v1.0.2
[1.0.1]: https://github.com/JuhaszZoltan/CSharpConsole2026/releases/tag/v1.0.1
[1.0.0]: https://github.com/JuhaszZoltan/CSharpConsole2026/releases/tag/v1.0.0
[0.17]: https://github.com/JuhaszZoltan/CSharpConsole2026/releases/tag/v0.17
[0.14]: https://github.com/JuhaszZoltan/CSharpConsole2026/releases/tag/v0.14
[0.3]: https://github.com/JuhaszZoltan/CSharpConsole2026/releases/tag/v0.3
