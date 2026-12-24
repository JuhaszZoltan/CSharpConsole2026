# Adatgenerátor a jegyzet 10., 11., 15., 17., 25., 26. és 29. fejezetéhez. Rögzített seed, kitalált adatok.
# Futtatás a jegyzet gyökeréből: python tools/gen_data_2.py
import random, datetime
SEED = 20261223
OUT = 'data/'
DT, TD = datetime.datetime, datetime.timedelta

def write(name, lines):
    with open(OUT + name, 'w', encoding='utf-8', newline='') as f:
        f.write('\n'.join(lines) + '\n')

FAM = ['Bárdos', 'Csorba', 'Derzsi', 'Fazekas', 'Galambos', 'Hajnal', 'Jánosik', 'Kelemen', 'Lengyel', 'Major',
       'Nyerges', 'Ormos', 'Pálfi', 'Regős', 'Somlai', 'Temesi', 'Ungvári', 'Vajda', 'Zádor', 'Zentai']
WOMEN = ['Alíz', 'Csilla', 'Dalma', 'Enikő', 'Flóra', 'Hajna', 'Ilka', 'Janka', 'Kinga', 'Liza', 'Nóra', 'Orsolya', 'Rita', 'Tünde', 'Zsófia']
MEN = ['Ákos', 'Botond', 'Csaba', 'Dénes', 'Endre', 'Farkas', 'Gellért', 'Huba', 'Iván', 'Keve', 'Lóránt', 'Márk', 'Nándor', 'Simon', 'Vilmos']

def people(n):
    pool = [(f'{a} {b}', 'nő') for a in FAM for b in WOMEN] + [(f'{a} {b}', 'férfi') for a in FAM for b in MEN]
    return random.sample(pool, n)

# ---------- 17.1 fuel-log.csv ----------
random.seed(SEED + 1)
plates = ['AA KR-104', 'AB LE-218', 'AC PO-377', 'AD ZS-052', 'AE MN-640', 'AF TT-815', 'AG VI-903', 'AH BO-431', 'AI CS-566', 'AK HA-729',
          'JTR-184', 'KLM-902', 'LVA-317', 'MRB-455', 'NCE-871', 'PDG-206', 'RSK-693', 'SHO-538']
fuel_of = {p: f for p, f in zip(plates, ['95-ös benzin'] * 7 + ['gázolaj'] * 7 + ['100-as benzin'] * 2 + ['LPG'] * 2)}
stops, t = [], DT(2026, 10, 1, 6, 12)
while t < DT(2026, 11, 30, 22, 0):
    p = random.choice(plates)
    stops.append([t, p, fuel_of[p], round(random.uniform(18, 58), 1)])
    t += TD(minutes=random.randint(500, 1500))
    if t.hour < 5: t = t.replace(hour=5 + random.randint(0, 5))
# egy autó egy napon kétszer (három ilyen eset), és egy éjfélen átnyúló pár (nem ugyanaz a nap)
def again(i, minutes, liters):
    b = stops[i]; stops.append([b[0] + TD(minutes=minutes), b[1], b[2], liters])
again(9, 214, 12.5); again(30, 97, 8.0); again(52, 341, 20.4)
stops.append([DT(2026, 11, 14, 23, 41), 'AD ZS-052', fuel_of['AD ZS-052'], 31.0])
stops.append([DT(2026, 11, 15, 0, 6), 'AD ZS-052', fuel_of['AD ZS-052'], 9.5])
stops.sort(key=lambda s: s[0])
assert len({s[0] for s in stops}) == len(stops)
write('fuel-log.csv', ['Idopont,Rendszam,Uzemanyag,Liter'] + [f'{a:%Y-%m-%d %H:%M},{b},{c},{d:.1f}' for a, b, c, d in stops])

# ---------- 17.2 coding-contest.csv (pontosvessző) ----------
random.seed(SEED + 2)
langs = ['Python'] * 13 + ['C#'] * 11 + ['Java'] * 6 + ['C++'] * 4 + ['JavaScript'] * 3 + ['Go'] + ['Rust']
random.shuffle(langs)
pts = [random.randint(18, 97) for _ in langs]
best = max(pts); others = [i for i, l in enumerate(langs) if l == 'C#']
cs = max(others, key=lambda i: pts[i]); second = next(i for i in others if i != cs); pts[second] = pts[cs]   # holtverseny a C#-osok élén
pts[pts.index(79)] = 80                       # pontosan a 80 pontos határon
write('coding-contest.csv', ['Nev;Nyelv;Pont'] + [f'{n};{l};{p}' for (n, _), l, p in zip(people(len(langs)), langs, pts)])

# ---------- 17.3 name-days.txt (a három téli hónap; a naptár nyilvános adat) ----------
DEC = 'Elza|Melinda, Vivien|Ferenc, Olívia|Borbála, Barbara|Vilma|Miklós|Ambrus|Mária|Natália|Judit|Árpád|Gabriella|Luca, Otília|Szilárda|Valér|Etelka, Aletta|Lázár, Olimpia|Auguszta|Viola|Teofil|Tamás|Zénó|Viktória|Ádám, Éva|Eugénia|István|János|Kamilla|Tamás, Tamara|Dávid|Szilveszter'
JAN = 'Fruzsina|Ábel|Genovéva, Benjámin|Titusz, Leona|Simon|Boldizsár|Attila, Ramóna|Gyöngyvér|Marcell|Melánia|Ágota|Ernő|Veronika|Bódog|Lóránt, Loránd|Gusztáv|Antal, Antónia|Piroska|Sára, Márió|Fábián, Sebestyén|Ágnes|Vince, Artúr|Zelma, Rajmund|Timót|Pál|Vanda, Paula|Angelika|Károly, Karola|Adél|Martina, Gerda|Marcella'
FEB = 'Ignác|Karolina, Aida|Balázs|Ráhel, Csenge|Ágota, Ingrid|Dorottya, Dóra|Tódor, Rómeó|Aranka|Abigél, Alex|Elvira|Bertold, Marietta|Lívia, Lídia|Ella, Linda|Bálint, Valentin|Kolos, Georgina|Julianna, Lilla|Donát|Bernadett|Zsuzsanna|Aladár, Álmos|Eleonóra|Gerzson|Alfréd|Mátyás|Géza|Edina|Ákos, Bátor|Elemér'
lines = []
for m, names, days in ((12, DEC, 31), (1, JAN, 31), (2, FEB, 28)):
    names = names.split('|'); assert len(names) == days
    lines += [f'{m:02}.{d:02} {n}' for d, n in enumerate(names, 1)]
write('name-days.txt', lines)

# ---------- 17.4 meteors.txt (egy óra észlelései, perc:másodperc, rendezetlenül) ----------
random.seed(SEED + 4)
while True:
    secs = random.sample(range(3, 3597), 52)
    s = sorted(secs)
    if any(s[i + 2] - s[i] <= 3 for i in range(len(s) - 2)): continue
    secs += [1127, 1128, 1130]                    # 18:47, 18:48, 18:50: pontosan 3 mp
    secs += [2460, 2461, 2462, 2463]              # 41:00..41:03: két átfedő hármas
    secs += [3010, 3012, 3014]                    # 50:10, 50:12, 50:14: 4 mp, nem számít
    if len(set(secs)) != len(secs): continue
    s = sorted(secs)
    hits = [x for i, x in enumerate(s[:-2]) if s[i + 2] - x <= 3]
    per = {}
    for x in s: per[x // 60] = per.get(x // 60, 0) + 1
    top = [k for k, v in per.items() if v == max(per.values())]
    if hits == [1127, 2460, 2461] and len(top) == 2: break
random.shuffle(secs)
write('meteors.txt', [f'{x // 60:02}:{x % 60:02}' for x in secs])

# ---------- 17.5 run-results.csv ----------
random.seed(SEED + 5)
clubs = ['Folyópart SE', 'Hegyi Zergék', 'Kék Futócipő', 'Városi Kocogók', '-', '-']
rows = []
for no, (name, sex) in enumerate(people(64), 101):
    km = random.choice([5, 5, 10, 10, 10, 21])
    pace = random.gauss(355 if sex == 'nő' else 330, 38)
    rows.append([no, name, sex, random.randint(1958, 2011), random.choice(clubs), km, None if km > 5 and random.random() < .13 else round(pace * km)])
rows[7][3] = 2012; rows[33][3] = 2012; rows[15][3] = 1951
for r in (rows[7], rows[33], rows[15]):
    if r[6] is None: r[6] = r[5] * 402
[r for r in rows if r[5] == 21 and r[2] == 'férfi'][-1][6] = None      # a félmaratonon is legyen, aki feladta
random.shuffle(rows)
hms = lambda x: f'{x // 3600}:{x % 3600 // 60:02}:{x % 60:02}'
write('run-results.csv', ['Rajtszam,Nev,Nem,SzuletesiEv,Klub,Tav_km,Ido'] + [','.join(map(str, r[:6])) + ',' + (hms(r[6]) if r[6] else 'feladta') for r in rows])
fin = [r for r in rows if r[6]]
for km in (5, 10, 21):
    for sx in ('nő', 'férfi'):
        ts = sorted(r[6] for r in fin if r[5] == km and r[2] == sx); assert len(ts) >= 3 and len(set(ts[:4])) == len(ts[:4]), (km, sx, ts)

# ---------- 17.6 parcels.csv (pontosvessző) ----------
random.seed(SEED + 6)
rows = []
t = DT(2026, 11, 2, 8, 5)
for no in range(1, 81):
    pick = t + TD(minutes=random.randint(35, 70 * 60))
    rows.append([f'CS{no:03}', t, pick, random.choice('SSMMML'), random.choice([0, 0, 0, 3990, 5490, 8990, 12990, 24990])])
    t += TD(minutes=random.randint(12, 230))
    if t.hour >= 19 or t.hour < 7: t = (t + TD(hours=8 if t.hour >= 19 else 0)).replace(hour=7, minute=random.randint(10, 55)) + (TD(days=1) if t.hour >= 19 and (t + TD(hours=8)).day == t.day else TD())
rows[12][2] = rows[12][1] + TD(hours=72)                       # pontosan 72 óra: még határidőn belül
rows[25][2] = rows[25][1] + TD(hours=72, minutes=1)            # egy perccel túl
rows[40][2] = rows[40][1] + TD(hours=96)                       # pontosan 24 óra késés
rows[58][2] = rows[58][1] + TD(hours=121, minutes=10)          # a leghosszabb
last = rows[-1][1]
for r in rows:
    if r[2] > last + TD(hours=6): r[2] = None
rows[70][2] = None
write('parcels.csv', ['Csomagszam;Erkezett;Atveve;Meret;Utanvet_Ft'] + [f'{a};{b:%Y-%m-%d %H:%M};{c.strftime("%Y-%m-%d %H:%M") if c else ""};{d};{e}' for a, b, c, d, e in rows])

# ---------- 29.3 solar.csv ----------
random.seed(SEED + 7)
base = {'napos': (27, 34), 'felhős': (15, 25), 'borult': (6, 13), 'esős': (2, 8)}
rows, d = [], datetime.date(2026, 6, 1)
while d <= datetime.date(2026, 8, 31):
    w = random.choice(['napos'] * 5 + ['felhős'] * 3 + ['borult'] * 1 + ['esős'] * 2)
    rows.append([d, round(random.uniform(*base[w]), 1), round(random.uniform(9, 17) + (4 if d.weekday() > 4 else 0), 1), w]); d += TD(days=1)
rows[20][2] = rows[20][1]                                      # egyenlő: nem hiány
top = sorted(r[1] for r in rows)[-2:]; assert top[0] != top[1]
write('solar.csv', ['Datum,Termeles_kWh,Fogyasztas_kWh,Idojaras'] + [f'{a},{b:.1f},{c:.1f},{e}' for a, b, c, e in rows])

# ---------- 29.4 playlist.csv ----------
random.seed(SEED + 8)
songs = [('Borostyán', 'Hazafelé', 214, 1), ('Borostyán', 'Utolsó villamos', 187, 1), ('Kavicsok', 'Nyári szünet', 201, 1), ('Kavicsok', 'Papírhajó', 233, 1),
         ('Réz Angéla', 'Üres peron', 242, 1), ('Négy Évszak', 'Hóesés', 260, 1), ('Zsebrádió', 'Holnapután', 178, 1), ('Zsebrádió', 'Két megálló', 195, 1),
         ('The Paper Boats', 'Harbour Lights', 219, 0), ('The Paper Boats', 'Slow Train', 251, 0), ('Mira Holm', 'Northern Sky', 206, 0), ('Mira Holm', 'Glass', 183, 0),
         ('Cobalt Street', 'Midnight Bus', 228, 0), ('Cobalt Street', 'Run Again', 192, 0), ('Los Faroles', 'Verano', 210, 0), ('Echo Garden', 'Seventeen', 239, 0),
         ('Echo Garden', 'Open Window', 224, 0), ('Dana Reed', 'Letters', 247, 0), ('Dana Reed', 'Tomorrow Maybe', 198, 0), ('Velvet Moon', 'Satellites', 265, 0)]
play, t, prev, i = [], DT(2026, 12, 1, 6, 0), None, 0
while t < DT(2026, 12, 1, 12, 0):
    s = random.choice(songs)
    if prev and s[0] == prev[0] and i not in (17, 48): continue
    if i in (17, 48): s = random.choice([x for x in songs if x[0] == prev[0] and x[1] != prev[1]] or [prev])
    play.append((t, s)); prev = s; i += 1
    t += TD(seconds=s[2] + random.choice([0, 0, 5, 40, 95, 180]))
    if random.random() < .12: t += TD(minutes=3)
write('playlist.csv', ['Kezdet,Eloado,Cim,Masodperc,Magyar'] + [f'{a:%H:%M:%S},{s[0]},{s[1]},{s[2]},{"igen" if s[3] else "nem"}' for a, s in play])

# ---------- 29.5 ringing.csv ----------
random.seed(SEED + 9)
species = {'széncinege': (74, 18.0), 'kék cinege': (66, 11.0), 'vörösbegy': (72, 16.5), 'erdei pinty': (88, 22.0), 'tengelic': (79, 15.5), 'csuszka': (87, 23.0), 'zöldike': (87, 27.5)}
places = ['Nádas', 'Patakpart', 'Tölgyes', 'Arborétum']
birds = []
for no in range(1, 58):
    sp = random.choice(list(species) + ['széncinege', 'széncinege', 'kék cinege', 'vörösbegy'])
    w, m = species[sp]; birds.append((f'HU{4100 + no * 7}', sp, w + random.randint(-3, 3), m + random.uniform(-1.6, 1.6), random.choice(places)))
rows = []
for k, b in enumerate(birds):
    n = 4 if k in (6, 31) else 3 if k in (12, 40) else 2 if k % 5 == 0 else 1
    for d in sorted(random.sample(range(0, 60), n)):
        rows.append([b[0], b[1], datetime.date(2026, 9, 5) + TD(days=d), b[4] if random.random() < .8 else random.choice(places), b[2], round(b[3] + random.uniform(-.9, 1.2), 1)])
random.shuffle(rows)
m = sorted(r[5] for r in rows); assert m[-1] != m[-2]
write('ringing.csv', ['Gyuruszam,Faj,Datum,Helyszin,Szarny_mm,Tomeg_g'] + [f'{a},{b},{c},{d},{e},{f:.1f}' for a, b, c, d, e, f in rows])

# ---------- 10.1–10.3 donations.csv (szándékosan hibás sorokkal) ----------
write('donations.csv', ['Nev;Datum;Osszeg_Ft', 'Bárdos Kinga;2026-11-02;5000', 'Csorba Huba;2026-11-02;2500', 'Derzsi Flóra;2026-11-03;10000',
    'Fazekas Márk;2026-11-04;3000', 'Galambos Petra;2026-11-05;ötezer', 'Hajnal Ákos;2026-11-06;7500', 'Jánosik Nóra;2026-11-07;2000',
    'Kelemen Dénes;2026-11-08', 'Lengyel Rita;2026-11-09;12000', 'Major Csaba;2026-11-10;4000', 'Nyerges Alíz;2026-11-31;3500',
    'Ormos Keve;2026-11-12;1500', 'Pálfi Tünde;2026-11-13;-2000', 'Regős Vilmos;2026-11-14;6000', 'Somlai Janka;2026-11-15;8000'])

# ---------- 10.5 camp-registrations.csv (szándékosan hibás sorokkal) ----------
write('camp-registrations.csv', ['Nev,Szuletett,Turnus,Befizetve_Ft', 'Ács Bálint,2012-03-14,1,48000', 'Bakos Lilla,2011-11-02,2,24000',
    'Czakó Máté,2013-06-21,1,48000', 'Dékány Hanna,2012-09-09,3,0', 'Egri Soma,2011-02-17,2,negyvenezer', 'Fóris Zsombor,2013-01-30,1,12000',
    'Gergely Luca,2012-07-05,3,48000', 'Halász Noel,2011-12-24,2', 'Illés Boglárka,2013-04-11,1,48000', 'Jakab Dorina,2012-02-30,2,36000',
    'Kardos Milán,2011-08-19,3,48000', 'Lakatos Emma,2012-05-27,4,48000', 'Mohos Ádám,2013-10-03,2,48000', 'Nyári Zoé,2012-12-12,3,24000',
    ',2011-06-06,1,48000', 'Orosz Gréta,2013-03-08,2,60000', 'Pintér Áron,2011-09-15,1,0', 'Rigó Kata,2014-01-20,3,48000',
    'Sipos Dávid,2012-04-01,2,48000', 'Tordai Jázmin,2013-08-08,1,36000'])

# ---------- 11.4 pizza-orders.csv (két hibás állapottal) ----------
write('pizza-orders.csv', ['Azonosito,Pizza,Allapot', '101,Margherita,Delivered', '102,Hawaii,Delivered', '103,Songoku,Ready',
    '104,Négysajtos,Preparing', '105,Margherita,Preparing', '106,Vegetáriánus,Cancelled', '107,Húsimádó,Redy', '108,Diavola,Received',
    '109,Songoku,Received', '110,Tonhalas,ready'])

# ---------- 11.5 parking.csv (két hibás sorral; a rendszámok kitaláltak) ----------
PARKING = ['KLM-204,Car,1,5,06:48,08:15', 'RBX-771,Car,1,6,07:02,16:30', 'AAKP-318,Motorcycle,1,1,07:10,07:55', 'TZS-090,Van,2,14,07:15,09:15',
    'HGF-512,Car,3,2,07:31,12:04', 'PLD-663,Car,1,7,07:40,08:41', 'AABD-147,Car,2,3,07:55,15:20', 'MNO-885,Car,1,5,08:20,10:05',
    'ZXC-340,Van,2,15,08:32,11:47', 'JKL-026,Motorcycle,1,2,08:45,17:10', 'AAMC-552,Car,2,8,09:05,09:50', 'BNM-431,Truck,2,16,09:10,11:00',
    'DFG-209,Car,2,14,09:40,13:05', 'VBN-615,Van,3,10,10:02,10:58', 'AAZT-880,Car,4,3,10:15,12:00', 'UIO-777,Car,1,5,10:30,18:45',
    'ERT-354,Car,2,9,10:44,19:58', 'YXC-102,Motorcycle,3,1,11:05,11:35', 'SDF-476,Car,1,12,11:20,14:20', 'GHJ-833,Car,3,7,11:48,16:12',
    'CVB-298,Car,2,8,12:10,12:40', 'QWE-918,Car,3,2,12:30,13:30', 'AAEK-061,Van,2,15,13:00,17:30', 'TGB-727,Car,3,3,14:05,15:50',
    'OLP-183,Motorcycle,1,1,15:20,19:05', 'NHZ-469,Car,2,3,15:45,22:30', 'WER-540,Car,1,6,16:45,21:10', 'AARV-905,Car,1,13,17:15,18:15',
    'IKM-312,Car,3,7,17:40,20:20', 'BGT-658,Van,2,16,18:05,18:25']
rows = []
for line in PARKING:
    plate, kind, level, spot, arrived, left = line.split(',')
    rows.append(f'{plate},{kind},{level},{spot},2026-10-05 {arrived},2026-10-05 {left}')
write('parking.csv', ['Rendszam,Tipus,Szint,Hely,Erkezes,Tavozas'] + rows)

# ---------- 25.1 albums.csv, albums-old.txt (ugyanaz az adat két alakban; a másodikban egy hibás sor) ----------
write('albums.csv', ['Cim;Eloado;Ev;Perc', 'Hazafelé;Borostyán;2019;41', 'Papírhajó;Kavicsok;2021;38', 'Üres peron;Réz Angéla;2017;45',
    'Harbour Lights;The Paper Boats;2023;52', 'Glass;Mira Holm;2020;36'])
write('albums-old.txt', ['Négy Évszak - Hóesés (2009), 47 perc', 'Zsebrádió - Két megálló (2012), 39 perc', 'Cobalt Street - Midnight Bus, 44 perc', 'Velvet Moon - Satellites (2011), 61 perc'])

# ---------- 25.5 quiz-questions.txt (két sor egy kérdés) ----------
Q = [('Melyik évben volt a mohácsi csata?', 1526, 1, 'történelem'), ('Hány éle van egy kockának?', 12, 1, 'matematika'), ('Hány bit egy bájt?', 8, 1, 'informatika'),
     ('Hány méter magas a Kékes?', 1014, 2, 'földrajz'), ('Melyik évben adták ki az Aranybullát?', 1222, 2, 'történelem'), ('Mennyi az oxigén rendszáma?', 8, 1, 'kémia'),
     ('Hány fok egy háromszög belső szögeinek összege?', 180, 1, 'matematika'), ('Mi a HTTPS alapértelmezett portja?', 443, 2, 'informatika'), ('Hány játékosa van egyszerre a pályán egy labdarúgócsapatnak?', 11, 1, 'sport'),
     ('Mennyi 2 a tizediken?', 1024, 2, 'matematika'), ('Melyik évben végezték ki az aradi vértanúkat?', 1849, 1, 'történelem'), ('Hány országgal határos Magyarország?', 7, 1, 'földrajz'),
     ('Mennyi az arany rendszáma?', 79, 3, 'kémia'), ('Mennyi az 1-től 100-ig terjedő egész számok összege?', 5050, 3, 'matematika'), ('Hány méter hosszú a maratoni futás?', 42195, 2, 'sport'),
     ('Melyik évben lépett először ember a Holdra?', 1969, 2, 'történelem'), ('Mennyi az 1010 kettes számrendszerbeli szám tízes számrendszerben?', 10, 2, 'informatika'), ('Hány vármegyéje van Magyarországnak?', 19, 1, 'földrajz'),
     ('Melyik a legkisebb háromjegyű prímszám?', 101, 3, 'matematika'), ('Melyik évben foglalták vissza Budát a töröktől?', 1686, 3, 'történelem'), ('Mi az oldal nem található hiba HTTP-kódja?', 404, 1, 'informatika'),
     ('Mennyi 12 négyzete?', 144, 1, 'matematika'), ('Hány méter magas a Mount Everest, egészre kerekítve?', 8849, 3, 'földrajz'), ('Hány különböző értéke lehet egy bájtnak?', 256, 2, 'informatika')]
write('quiz-questions.txt', [x for q, a, p, t in Q for x in (q, f'{a} {p} {t}')])

# ---------- 15.5 inventory-spring.csv, inventory-autumn.csv (ugyanaz a leltár két időpontban; az őszi más sorrendben) ----------
INV = [('E-1001', 'laptop', 'Informatika 1', 'jó'), ('E-1002', 'laptop', 'Informatika 1', 'jó'), ('E-1003', 'laptop', 'Informatika 1', 'javítandó'),
       ('E-1004', 'laptop', 'Informatika 2', 'jó'), ('E-1005', 'laptop', 'Informatika 2', 'jó'), ('E-1006', 'projektor', 'Informatika 1', 'jó'),
       ('E-1007', 'projektor', 'Informatika 2', 'javítandó'), ('E-1008', 'projektor', 'Díszterem', 'jó'), ('E-1009', 'nyomtató', 'Tanári', 'jó'),
       ('E-1010', 'nyomtató', 'Könyvtár', 'javítandó'), ('E-1011', 'mikroszkóp', 'Fizika szertár', 'jó'), ('E-1012', 'mikroszkóp', 'Fizika szertár', 'jó'),
       ('E-1013', 'dokumentumkamera', 'Fizika szertár', 'jó'), ('E-1014', 'hangfal', 'Díszterem', 'jó'), ('E-1015', 'hangfal', 'Díszterem', 'jó'),
       ('E-1016', 'keverőpult', 'Díszterem', 'jó'), ('E-1017', 'mikrofon', 'Díszterem', 'javítandó'), ('E-1018', 'táblagép', 'Könyvtár', 'jó'),
       ('E-1019', 'táblagép', 'Könyvtár', 'jó'), ('E-1020', 'táblagép', 'Könyvtár', 'jó'), ('E-1021', 'írásvetítő', 'Raktár', 'selejt'),
       ('E-1022', 'monitor', 'Raktár', 'jó'), ('E-1023', 'monitor', 'Raktár', 'selejt'), ('E-1024', '3D nyomtató', 'Informatika 2', 'jó')]
GONE = {'E-1010', 'E-1021', 'E-1023'}                                   # ősszel már nincs meg
CHANGED = {'E-1003': ('Informatika 1', 'jó'), 'E-1007': ('Informatika 2', 'selejt'), 'E-1012': ('Fizika szertár', 'javítandó'),
           'E-1016': ('Stúdió', 'jó'), 'E-1017': ('Stúdió', 'jó'), 'E-1018': ('Fizika szertár', 'jó'), 'E-1022': ('Informatika 1', 'jó')}
NEW = [('E-1025', 'laptop', 'Informatika 1', 'jó'), ('E-1026', 'laptop', 'Informatika 2', 'jó'), ('E-1027', 'mikrofon', 'Stúdió', 'jó'),
       ('E-1028', 'kamera', 'Stúdió', 'jó')]
autumn = [(i, n) + CHANGED.get(i, (r, c)) for i, n, r, c in INV if i not in GONE] + NEW
autumn.sort(key=lambda x: (x[2], x[0]))                                 # terem, azon belül leltári szám szerint
HEAD = 'Leltari_szam,Megnevezes,Terem,Allapot'
write('inventory-spring.csv', [HEAD] + [','.join(x) for x in INV])
write('inventory-autumn.csv', [HEAD] + [','.join(x) for x in autumn])

# ---------- 26.1–26.5 pizza-menu.csv, pizza-order-log.csv (az étlap és egy nap rendelései; a Calzone szándékosan kimarad a rendelésekből) ----------
MENU = [('Margherita', 2490, 'igen'), ('Hawaii', 2990, 'nem'), ('Songoku', 3190, 'nem'), ('Négysajtos', 3390, 'igen'),
        ('Vegetáriánus', 2890, 'igen'), ('Diavola', 3290, 'nem'), ('Húsimádó', 3690, 'nem'), ('Tonhalas', 3490, 'nem'),
        ('Capricciosa', 3390, 'nem'), ("Dell'Orto", 2990, 'igen'), ('Prosciutto', 3090, 'nem'), ('Calzone', 3590, 'nem')]
write('pizza-menu.csv', ['Nev,Ar,Vegetarianus'] + [f'{n},{p},{v}' for n, p, v in MENU])
random.seed(SEED + 10)
ordered = [n for n, p, v in MENU if n != 'Calzone']
weights = [9, 6, 7, 4, 3, 5, 4, 2, 3, 2, 3]
STATES = ['Delivered'] * 24 + ['Ready'] * 3 + ['Preparing'] * 4 + ['Received'] * 5
for i in random.sample(range(24), 4):                                   # négy régebbi rendelést töröltek
    STATES[i] = 'Cancelled'
log = [f'{201 + i},{random.choices(ordered, weights)[0]},{random.choices([1, 2, 3], [6, 3, 1])[0]},{s}' for i, s in enumerate(STATES)]
write('pizza-order-log.csv', ['Azonosito,Pizza,Darab,Allapot'] + log)

# ---------- 26.6 rental-items.csv, rental-log.csv (vízi eszközök kölcsönzője; a nap eleje 14:00-ig, három eszköz még kint van) ----------
ITEMS = [('K1', 'kajak', 2400), ('K2', 'kajak', 2400), ('K3', 'kajak', 2400), ('S1', 'SUP', 2800), ('S2', 'SUP', 2800),
         ('S3', 'SUP', 2800), ('V1', 'vízibicikli', 4000), ('V2', 'vízibicikli', 4000), ('E1', 'elektromos csónak', 7200)]
write('rental-items.csv', ['Kod,Tipus,Oradij'] + [f'{c},{t},{f}' for c, t, f in ITEMS])
random.seed(SEED + 11)
rentals = []
for code, kind, fee in ITEMS:
    t = DT(2026, 7, 18, 9, 0) + TD(minutes=random.randint(0, 70))
    while t < DT(2026, 7, 18, 13, 40):
        end = t + TD(minutes=random.choice([25, 30, 40, 55, 60, 65, 85, 90, 115, 120, 150]))
        rentals.append((t, code, end))
        t = end + TD(minutes=random.randint(8, 45))
rentals.sort()
write('rental-log.csv', ['Eszkoz,Kezdes,Vege'] + [f'{c},{s:%H:%M},{"" if e > DT(2026, 7, 18, 14, 0) else format(e, "%H:%M")}' for s, c, e in rentals])
