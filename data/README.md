# Adatfájlok

Mind kitalált adat, rögzített seeddel előállítva. UTF-8 kódolás (BOM nélkül), a tizedesjel pont, az elválasztó `,` (kivétel, szándékosan: a `market-prices.csv`, a `coding-contest.csv`, a `parcels.csv`, a `donations.csv` és az `albums.csv` pontosvesszős). Az oszlopnevek magyarok, ékezet nélkül. A személynevek, telefonszámok és rendszámok nem valódiak.

- 09. és 12–15. fejezet: `tools/gen_data_1.py` (seed: 20261210).
- 10., 16. (a `talks.csv` kivételével), 19. és 23. fejezet: `tools/gen_data_2.py` (seed: 20261223).
- 11. és 17. fejezet, valamint a `talks.csv`: korábbi generátorral készült (seed: 20261204; a szkript nincs a mappában).

## 09. fejezet: fájlkezelés

| Fájl | Feladat | Mit tesztelnek a sorok |
|---|---|---|
| `choir.txt` | 9.1 Kórustagok | 12 név, soronként egy; fejléc nincs |
| `pool-temperatures.txt` | 9.2 Vízhőmérséklet | az első sor cím, utána 21 nap tizedespontos értéke; holtverseny a legmelegebb napnál (26.3 kétszer, egymás után) |
| `boardgames.csv` | 9.3 Társasjátékok, 9.6 Mentés fájlba | 16 játék; ár a határ két oldalán (8000 és 8001 Ft), játékidő a határon (60 és 61 perc); holtverseny a legdrágábbnál (21 990 Ft kétszer); kétszemélyes játékok (`MinFo` = `MaxFo` = 2) |
| `market-prices.csv` | 9.4 Piaci árak | szándékosan „piszkos”: nincs fejléc, `;` az elválasztó, tizedesvessző, két sorban szóközök az elválasztó körül (újhagyma, méz), egy üres sor a fájl közepén |
| `rentals.csv` | 9.5 Szerszámkölcsönző | 20 kölcsönzés; aznapi visszahozás (1 nap); hónaphatáron átnyúló kölcsönzés; október első és utolsó napja, november első napja; holtverseny a leghosszabbnál (8 nap kétszer); szombati és vasárnapi visszahozás |
| `calls.csv` | 9.8 Hívásnapló | 40 hívás időrendben; a csúcsidő (7:00–18:00) mindkét határa másodpercre (6:59:59, 7:00:00, 17:59:59, 18:00:00); 59, 60 és 61 másodperces hívás a megkezdett percekhez; 1 másodperces hívás; pontosan 1 órás hívás (a leghosszabb); éjfélen átnyúló hívás; mobil-, budapesti és vidéki számok |
| `quiz-scores.csv` | 09. fejezet összefoglalása | 8 sor; két azonos pontszám (25) |
| `hikes.txt` | 09. fejezet kapott programja | 6 túra, mindegyik három sorban (név, dátum, táv); holtverseny a leghosszabbnál (21.3 km kétszer) |

## 10. fejezet: kivételkezelés

| Fájl | Feladat | Mit tesztelnek a sorok |
|---|---|---|
| `donations.csv` | 10.1–10.3, a 10. fejezet kapott programja | 15 adomány, `;` az elválasztó, **szándékosan hibás sorokkal**: szöveg az összeg helyén (6. sor), hiányzó mező (9.), nem létező dátum, november 31. (12.), negatív összeg (14.) |

## 11. fejezet: osztályok mélyebben

| Fájl | Feladat | Mit tesztelnek a sorok |
|---|---|---|
| `cars.csv` | 11.6 Gépjárműadó | 18 autó 2006–2026 között; minden sávhatár mindkét oldala (0, 3, 4, 7, 8, 11, 12, 15, 16 éves); két 147 kW-os autó eltérő sávban |

## 12–13. fejezet: LINQ 1–2.

| Fájl | Feladat | Mit tesztelnek a sorok |
|---|---|---|
| `trains.csv` | 12.1–12.5, 13.1–13.6 és a két kapott program | egy pályaudvar 51 induló vonata, időrendben; négy típus (16 InterCity, 16 személy, 13 gyors, 6 nemzetközi); holtverseny a legnagyobb késésnél (47 perc kétszer); egy telt vonat (IC972: 6 kocsi, kocsinként 80 hely, 480 utas); késés nélküli és késő vonatok vegyesen |
| `theatre.csv` | 12.6 Színházi november | 30 előadás; telt ház (eladott jegy = férőhely) három előadáson, köztük a legkisebb teremben; holtverseny a legkevesebb nézőnél |
| `matches.csv` | 13.7 Bajnokság | 6 csapat, oda-visszavágós körmérkőzés: 10 forduló, 30 mérkőzés; három gól nélküli mérkőzés (az első a 2. fordulóban); egy csapat (Vadvirág TE) otthon egyszer sem nyer („mind” kérdéshez); pontosan 1000 néző a 8. fordulóban (nem „több mint 1000”) és egyetlen 1000 fő feletti nézőszám (1240) |

## 14–15. fejezet: LINQ 3–4.

| Fájl | Feladat | Mit tesztelnek a sorok |
|---|---|---|
| `concerts.csv` | 14.1–14.7, 15.1–15.7 és a két kapott program | egy fesztivál 45 koncertje három színpadon (15–15–15), **nem időrendben**; hat műfaj; öt ország; három nap; előadók, akik többször lépnek fel; holtverseny a nézőszám szerinti 3–4. helyen; egy koncert a színpad befogadóképessége felett (4150 a 4000-ből), egy pontosan annyi (800) |
| `stages.csv` | 15.7 Színpadok befogadóképessége | 4 színpad; a Gyerekszínpadon nincs koncert (kulcs, amelyhez nem tartozik csoport) |
| `used-cars.csv` | 14.8 Használtautó-kereskedés | 34 autó; ár pontosan a határon (3 000 000 Ft), futás pontosan a határon (100 000 km), 2020-as évjárat a „2020 utáni” kérdéshez; holtverseny a legolcsóbbnál (890 000 Ft kétszer) |
| `election.csv` | 15.8 Diákönkormányzati választás | 40 jelölt 8 körzetben; négy csoport és 10 független jelölt (`-`); holtverseny a legtöbb szavazatnál, két külön körzetben; körzeten belül nincs holtverseny; a nevek egyediek |

## 16. fejezet: LINQ 5., feladatsorok

| Fájl | Feladat | Mit tesztelnek a sorok |
|---|---|---|
| `fuel-log.csv` | 16.1 Tankolás | egy benzinkút 90 tankolása két hónapban, időrendben; három autó ugyanazon a napon kétszer tankol; egy autó éjfél előtt és után is (két külön nap) |
| `coding-contest.csv` | 16.2 Programozási verseny, a 16. fejezet kapott programja | 39 versenyző, `;` az elválasztó; holtverseny a legjobb C#-os eredménynél; két nyelv egyetlen versenyzővel (Go, Rust); egy versenyző pontosan 80 pontos (határérték) |
| `name-days.txt` | 16.3 Névnapok | a három téli hónap 90 napja a hétköznapi naptár szerint (`hh.nn nevek`); egy vagy két név naponként; van név, amely két napon is szerepel |
| `meteors.txt` | 16.4 Meteorok | egy óra 62 észlelése `perc:másodperc` alakban, **nem időrendben**; három olyan hármas, amely 3 másodpercen belül van (kettő átfedi egymást), és egy, amely 4 másodperces; holtverseny a legsűrűbb percnél |
| `talks.csv` | 16.5 Konferencia | 19 előadás 3 napra (7/6/6), keverve; holtverseny a leghosszabb előadásnál (58 perc, 2 fő); Erdős Kristóf 3×, Rácz Zsolt és Nyári Dániel 2× ad elő |
| `run-results.csv` | 16.6 Városi futóverseny | 64 induló három távon, a célba érkezéstől független sorrendben; van, aki feladta (`feladta` az idő helyén); klub nélküli indulók (`-`); két legfiatalabb (2012) és egy legidősebb (1951) |
| `parcels.csv` | 16.7 Csomagautomata | 80 csomag, `;` az elválasztó; pontosan 72 óra (határidőn belül) és 72 óra 1 perc; pontosan 24 óra késés; át nem vett csomagok (üres mező); utánvét nélküli csomagok (0) |

## 17. fejezet: öröklődés

| Fájl | Feladat | Mit tesztelnek a sorok |
|---|---|---|
| `vehicles.csv` | 17.1–17.2 Járműpark, Flottadíj | 7 személyautó (5 és 9 ülés), 4 teherautó (3500 és 3501 kg a határ két oldalán), 3 motor (125 cm³ a határon); pontosan 8 éves (2018) és 8 évnél idősebb járművek |
| `shapes.txt` | 17.3 Alakzatok | 3 kör, 3 téglalap, 3 négyzet; tizedespontos méretek (`2.5`, `0.5`, `3.5`) |
| `animals.csv` | 17.5 Állatmenhely | 8 kutya, 6 macska, 3 nyúl; holtverseny a legidősebbnél (Bodri, Mirr: 2012); Csoki pontosan 365 napja, Répa 366, Bodri 363 napja érkezett; Pamacs ma (2026-12-01) |

## 19. fejezet: tesztelhető kód

| Fájl | Feladat | Mit tesztelnek a sorok |
|---|---|---|
| `albums.csv` | 19.1 Ki értelmezze a sort? | 5 album fejléccel, `;` az elválasztó |
| `albums-old.txt` | 19.1 Ki értelmezze a sort? | ugyanaz az adat egy régi program szöveges alakjában; a 3. sorból hiányzik az évszám |
| `quiz-questions.txt` | 19.5 Kvízmester | 24 kérdés, mindegyik két sorban (a kérdés; alatta a válasz, a pont és a témakör); minden válasz egész szám |

## 23. fejezet: vizsgafelkészítés

| Fájl | Feladat | Mit tesztelnek a sorok |
|---|---|---|
| `solar.csv` | 23.3 Naperőmű a tetőn | egy nyár 92 napja; egy nap, amikor a termelés és a fogyasztás egyenlő (nem hiány); egyértelmű legjobb nap |
| `playlist.csv` | 23.4 Délelőtt a rádióban | egy rádió 76 száma 6 és 12 óra között, időrendben; két hely, ahol ugyanaz az előadó követi önmagát; van szünet nélküli és szünetes átmenet |
| `ringing.csv` | 23.5 Madárgyűrűzés | 78 befogás, **nem időrendben**; több madarat többször is megfogtak (legfeljebb négyszer), időnként másik helyszínen; egyértelmű legnehezebb madár |

A 23. fejezet kapott programja és villámkérdései a korábbi fejezetek fájljait használják.
