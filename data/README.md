# Adatfájlok

Mind kitalált adat, rögzített seeddel előállítva. UTF-8 kódolás (BOM nélkül), a tizedesjel pont, az elválasztó `,` (kivétel, szándékosan: a `market-prices.csv`, a `coding-contest.csv`, a `parcels.csv`, a `donations.csv` és az `albums.csv` pontosvesszős). Az oszlopnevek magyarok, ékezet nélkül. A személynevek, telefonszámok és rendszámok nem valódiak.

- 09., 12–14. és 16. fejezet: `tools/gen_data_1.py` (seed: 20261210).
- 10., 11., 15., 17., 25., 26. és 29. fejezet: `tools/gen_data_2.py` (seed: 20261223).
- 18–19. fejezet (`barrel-events.txt`, `clubs.csv`, `club-signups.csv`): kézzel írt fájlok, generátor nélkül.
- 21. fejezet (`devices.csv`, `real-estate.csv`): kézzel írt fájlok, generátor nélkül.
- 22. fejezet (`devices-recount.csv`, `staff.csv`): kézzel írt fájlok, generátor nélkül.
- 24. fejezet (`cart.csv`): kézzel írt fájl, generátor nélkül.
- 19–23. fejezet (`cars.csv`, `talks.csv`, `vehicles.csv`, `shapes.txt`, `animals.csv`): korábbi generátorral készült (seed: 20261204; a szkript nincs a mappában).

## 09. fejezet: fájlkezelés

| Fájl | Feladat | Mit tesztelnek a sorok |
|---|---|---|
| `choir.txt` | 9.1 Kórustagok | 12 név, soronként egy; fejléc nincs |
| `pool-temperatures.txt` | 9.2 Vízhőmérséklet | az első sor cím, utána 21 nap tizedespontos értéke; holtverseny a legmelegebb napnál (26.3 kétszer, egymás után) |
| `boardgames.csv` | 9.3 Társasjátékok, 9.6 Mentés fájlba, 9.7 Mentés JSON-ba | 16 játék; ár a határ két oldalán (8000 és 8001 Ft), játékidő a határon (60 és 61 perc); holtverseny a legdrágábbnál (21 990 Ft kétszer); kétszemélyes játékok (`MinFo` = `MaxFo` = 2) |
| `market-prices.csv` | 9.4 Piaci árak | szándékosan „piszkos”: nincs fejléc, `;` az elválasztó, tizedesvessző, két sorban szóközök az elválasztó körül (újhagyma, méz), egy üres sor a fájl közepén |
| `rentals.csv` | 9.5 Szerszámkölcsönző | 20 kölcsönzés; aznapi visszahozás (1 nap); hónaphatáron átnyúló kölcsönzés; október első és utolsó napja, november első napja; holtverseny a leghosszabbnál (8 nap kétszer); szombati és vasárnapi visszahozás |
| `calls.csv` | 9.8 Hívásnapló | 40 hívás időrendben; a csúcsidő (7:00–18:00) mindkét határa másodpercre (6:59:59, 7:00:00, 17:59:59, 18:00:00); 59, 60 és 61 másodperces hívás a megkezdett percekhez; 1 másodperces hívás; pontosan 1 órás hívás (a leghosszabb); éjfélen átnyúló hívás; mobil-, budapesti és vidéki számok |
| `quiz-scores.csv` | 09. fejezet összefoglaló programja (`samples/ch09-summary.cs`) | 8 sor; két azonos pontszám (25) |
| `hikes.txt` | 09. fejezet kapott programja | 6 túra, mindegyik három sorban (név, dátum, táv); holtverseny a leghosszabbnál (21.3 km kétszer) |

## 10. fejezet: kivételkezelés

| Fájl | Feladat | Mit tesztelnek a sorok |
|---|---|---|
| `donations.csv` | 10.1–10.3, a 10. fejezet kapott programja | 15 adomány, `;` az elválasztó, **szándékosan hibás sorokkal**: szöveg az összeg helyén (6. sor), hiányzó mező (9.), nem létező dátum, november 31. (12.), negatív összeg (14.) |
| `camp-registrations.csv` | 10.5 Tábori jelentkezések | 20 jelentkezés három turnusra, **szándékosan hibás sorokkal**: szöveg az összeg helyén (6. sor), hiányzó mező (9.), nem létező dátum, február 30. (11.), nem létező turnus (13.), üres név (16.), a díjnál nagyobb befizetés (17.); befizetés a határokon (0 és 48 000 Ft) |
| `pizza-orders.csv` | 11.4 Rendelés állapota | 10 rendelés; az állapot a felsorolás angol neve; **két hibás állapottal**: elgépelt név (`Redy`, 8. sor) és kisbetűs név (`ready`, 11. sor); mind az öt állapot előfordul |
| `parking.csv` | 11.5 Parkolóház | 30 parkolás egy napról, három járműtípus; **két hibás sorral**: ismeretlen típus (13. sor), nem létező szint (16. sor); időtartam a határon (pontosan 1, 2 és 3 óra; 1 óra 1 perc); többször használt helyek (az 1. szint 5. helyén három jármű); ugyanazon a helyen nincs két jármű egyszerre |

## 18–20. fejezet: egységbe zárás, statikus tagok

| Fájl | Feladat | Mit tesztelnek a sorok |
|---|---|---|
| `barrel-events.txt` | 18.5 Esővízgyűjtő hordók | 18 esemény, kézzel írva, fejléc nélkül, szóközzel tagolva; **szándékosan hibás sorokkal**: locsolás üres hordóból (3. sor) és a készletnél többet kérve (15.), negatív mennyiség (8.), ismeretlen hordó (9.), ismeretlen esemény (11.), szöveg a mennyiség helyén (16.); túlcsordulás (6. és 7. sor); áttöltés üres hordóból (14.) és önmagába (17.) |
| `cars.csv` | 19.3 Gépjárműadó | 18 autó 2006–2026 között; minden sávhatár mindkét oldala (0, 3, 4, 7, 8, 11, 12, 15, 16 éves); két 147 kW-os autó eltérő sávban |
| `clubs.csv` | 19.5 Szakkörök | 4 szakkör, kézzel írva; három sorban csak két adat van (a legkisebb évfolyam hiányzik: 9.), a Programozás a 10. évfolyamtól látogatható |
| `club-signups.csv` | 19.5 Szakkörök | 34 jelentkezés időrendben, kézzel írva: 24 felvétel, 5 várólista (a Robotikán 4, a Programozáson 1), 2 ismételt jelentkezés (az egyik várólistáról), 2 túl fiatal jelentkező, 1 ismeretlen szakkör (Kerámia); egy tanuló három szakkörre jár |
| `talks.csv` | 20.5 Konferencia | 19 előadás 3 napra (7/6/6), keverve; holtverseny a leghosszabb előadásnál (58 perc, 2 fő); Erdős Kristóf 3×, Rácz Zsolt és Nyári Dániel 2× ad elő |

## 12–13. fejezet: LINQ, sorozatból érték és egy elem

| Fájl | Feladat | Mit tesztelnek a sorok |
|---|---|---|
| `trains.csv` | 12.1–12.5, 13.1–13.6, 27.4 és a két kapott program | egy pályaudvar 51 induló vonata, időrendben; négy típus (16 InterCity, 16 személy, 13 gyors, 6 nemzetközi); holtverseny a legnagyobb késésnél (47 perc kétszer); egy telt vonat (IC972: 6 kocsi, kocsinként 80 hely, 480 utas); késés nélküli és késő vonatok vegyesen |
| `theatre.csv` | 12.6 Színházi november | 30 előadás; telt ház (eladott jegy = férőhely) három előadáson, köztük a legkisebb teremben; holtverseny a legkevesebb nézőnél |
| `matches.csv` | 13.7 Bajnokság | 6 csapat, oda-visszavágós körmérkőzés: 10 forduló, 30 mérkőzés; három gól nélküli mérkőzés (az első a 2. fordulóban); egy csapat (Vadvirág TE) otthon egyszer sem nyer („mind” kérdéshez); pontosan 1000 néző a 8. fordulóban (nem „több mint 1000”) és egyetlen 1000 fő feletti nézőszám (1240) |

## 14–16. fejezet: LINQ, sorozatból sorozat, halmazműveletek, csoportok

| Fájl | Feladat | Mit tesztelnek a sorok |
|---|---|---|
| `concerts.csv` | 14.1–14.6, 15.1–15.4, 16.1–16.7 és a két kapott program | egy fesztivál 45 koncertje három színpadon (15–15–15), **nem időrendben**; hat műfaj; öt ország; három nap; előadók, akik többször lépnek fel; holtverseny a nézőszám szerinti 3–4. helyen; egy koncert a színpad befogadóképessége felett (4150 a 4000-ből), egy pontosan annyi (800) |
| `inventory-spring.csv`, `inventory-autumn.csv` | 15.5 Tavaszi és őszi leltár | egy iskola eszközleltára két időpontban (24 és 25 tétel), **eltérő sorrendben**; 3 tétel eltűnt, 4 új; 7 megváltozott: 3 másik terembe került, 3-nak az állapota változott, 1-nek mindkettő; egy terem kiürült (Raktár), egy új (Stúdió); azonos megnevezés több tételnél (a leltári szám a kulcs) |
| `stages.csv` | 16.7 Színpadok befogadóképessége | 4 színpad; a Gyerekszínpadon nincs koncert (kulcs, amelyhez nem tartozik csoport) |
| `used-cars.csv` | 14.7 Használtautó-kereskedés | 34 autó; ár pontosan a határon (3 000 000 Ft), futás pontosan a határon (100 000 km), 2020-as évjárat a „2020 utáni” kérdéshez; holtverseny a legolcsóbbnál (890 000 Ft kétszer) |
| `election.csv` | 16.8 Diákönkormányzati választás | 40 jelölt 8 körzetben; négy csoport és 10 független jelölt (`-`); holtverseny a legtöbb szavazatnál, két külön körzetben; körzeten belül nincs holtverseny; a nevek egyediek |

## 17. fejezet: LINQ, vizsgaszintű feladatsorok

| Fájl | Feladat | Mit tesztelnek a sorok |
|---|---|---|
| `fuel-log.csv` | 17.1 Tankolás | egy benzinkút 90 tankolása két hónapban, időrendben; három autó ugyanazon a napon kétszer tankol; egy autó éjfél előtt és után is (két külön nap) |
| `coding-contest.csv` | 17.2 Programozási verseny, a 17. fejezet kapott programja | 39 versenyző, `;` az elválasztó; holtverseny a legjobb C#-os eredménynél; két nyelv egyetlen versenyzővel (Go, Rust); egy versenyző pontosan 80 pontos (határérték) |
| `name-days.txt` | 17.3 Névnapok | a három téli hónap 90 napja a hétköznapi naptár szerint (`hh.nn nevek`); egy vagy két név naponként; van név, amely két napon is szerepel |
| `meteors.txt` | 17.4 Meteorok | egy óra 62 észlelése `perc:másodperc` alakban, **nem időrendben**; három olyan hármas, amely 3 másodpercen belül van (kettő átfedi egymást), és egy, amely 4 másodperces; holtverseny a legsűrűbb percnél |
| `run-results.csv` | 17.5 Városi futóverseny | 64 induló három távon, a célba érkezéstől független sorrendben; van, aki feladta (`feladta` az idő helyén); klub nélküli indulók (`-`); két legfiatalabb (2012) és egy legidősebb (1951) |
| `parcels.csv` | 17.6 Csomagautomata | 80 csomag, `;` az elválasztó; pontosan 72 óra (határidőn belül) és 72 óra 1 perc; pontosan 24 óra késés; át nem vett csomagok (üres mező); utánvét nélküli csomagok (0) |

## 21–24. fejezet: öröklődés, polimorfizmus, interfész

| Fájl | Feladat | Mit tesztelnek a sorok |
|---|---|---|
| `vehicles.csv` | 21.1 Járműpark, 22.1 Flottadíj | 7 személyautó (5 és 9 ülés), 4 teherautó (3500 és 3501 kg a határ két oldalán), 3 motor (125 cm³ a határon); pontosan 8 éves (2018) és 8 évnél idősebb járművek |
| `devices.csv` | 21.4 Milyen típusú valójában?, 22.3 Két leltár | 9 asztali gép, 6 laptop, 3 projektor négy teremben; üres mező a típusnál nem értelmezhető oszlopokban; négy 4 GB-os gép (köztük egy laptop) és egy 2200 lumenes projektor a csere határa alatt |
| `real-estate.csv` | 21.5 Ingatlanhirdetések | 8 lakás, 7 ház, 5 telek három kitalált településen; két földszinti lakás (az emelet 0); két közműves telek; 25 millió Ft-ból nyolc ingatlan vehető meg, 5 millióból egy sem |
| `devices-recount.csv` | 22.3 Két leltár | a `devices.csv` újraszámolt változata, 19 sor: egy eszköz kétszer szerepel (`INF-0101`), kettő hiányzik, kettő új, egy laptop másik terembe került, egy gép memóriája 4 GB-ról 8 GB-ra nőtt |
| `staff.csv` | 22.5 Bérlista | 15 sor, 14 dolgozó (a `D-103` kétszer szerepel): 5 alkalmazott, 4 értékesítő, 2 műszakvezető, 3 gyakornok; az utolsó oszlop értékesítőnél a havi forgalom, műszakvezetőnél a beosztottak száma, a többieknél üres; egy gyakornok 2025-ben lépett be |
| `shapes.txt` | 23.2 Alakzatok | 3 kör, 3 téglalap, 3 négyzet; tizedespontos méretek (`2.5`, `0.5`, `3.5`) |
| `animals.csv` | 23.5 Állatmenhely | 8 kutya, 6 macska, 3 nyúl; holtverseny a legidősebbnél (Bodri, Mirr: 2012); Csoki pontosan 365 napja, Répa 366, Bodri 363 napja érkezett; Pamacs ma (2026-12-01) |
| `cart.csv` | 24.5 Kosár és szállítás | 11 tétel: 6 termék (darabonkénti tömeggel), 3 e-könyv (mérettel), 2 szolgáltatás (`-`); két azonos összegű tétel (2 990 Ft); a termékek össztömege 9,90 kg, a 0,4 kg-os dobozzal 10,30 kg: éppen túl a csomagautomata 10 kg-os határán |

## 25. fejezet: tesztelhető kód

| Fájl | Feladat | Mit tesztelnek a sorok |
|---|---|---|
| `albums.csv` | 25.1 Ki értelmezze a sort? | 5 album fejléccel, `;` az elválasztó |
| `albums-old.txt` | 25.1 Ki értelmezze a sort? | ugyanaz az adat egy régi program szöveges alakjában; a 3. sorból hiányzik az évszám |
| `quiz-questions.txt` | 25.5 Kvízmester | 24 kérdés, mindegyik két sorban (a kérdés; alatta a válasz, a pont és a témakör); minden válasz egész szám |

## 26. fejezet: adatbázis-kezelés

A fejezet programjai ezekből a fájlokból töltik fel az adatbázist; az adatbázisfájl (`pizzeria.db`, `rental.db`) a betöltő program futásakor jön létre, a mappában nincs benne.

| Fájl | Feladat | Mit tesztelnek a sorok |
|---|---|---|
| `pizza-menu.csv` | 26.1–26.5 | 12 pizza: név, ár, vegetáriánus-e (`igen` vagy `nem`); két pizza ára azonos (a rendezés másodlagos szempontja); az egyik névben aposztróf van (`Dell'Orto`) |
| `pizza-order-log.csv` | 26.4–26.5 | 36 rendelés (201–236): azonosító, a pizza neve, darabszám, állapot (az `OrderStatus` felsorolás neveivel); mind az öt állapot előfordul; két pizzát senki sem rendelt, egy harmadikat csak törölt rendelésben |
| `rental-items.csv` | 26.6 Kölcsönzőpult | 9 eszköz négy típusban: kód, típus, óradíj |
| `rental-log.csv` | 26.6 Kölcsönzőpult | 25 kölcsönzés időrendben: eszköz, kezdés, vég; három sorban a vég üres (az eszköz még kint van) |

## 29. fejezet: vizsgafelkészítés

| Fájl | Feladat | Mit tesztelnek a sorok |
|---|---|---|
| `solar.csv` | 29.3 Naperőmű a tetőn | egy nyár 92 napja; egy nap, amikor a termelés és a fogyasztás egyenlő (nem hiány); egyértelmű legjobb nap |
| `playlist.csv` | 29.4 Délelőtt a rádióban | egy rádió 76 száma 6 és 12 óra között, időrendben; két hely, ahol ugyanaz az előadó követi önmagát; van szünet nélküli és szünetes átmenet |
| `ringing.csv` | 29.5 Madárgyűrűzés | 78 befogás, **nem időrendben**; több madarat többször is megfogtak (legfeljebb négyszer), időnként másik helyszínen; egyértelmű legnehezebb madár |

A 29. fejezet kapott programja és villámkérdései a korábbi fejezetek fájljait használják.
