# Adatgenerátor a jegyzet 09., 12–14. és 16. fejezetéhez (fájlkezelés, LINQ). Rögzített seed, kitalált adatok.
# Futtatás a jegyzet gyökeréből: python tools/gen_data_1.py
import random, datetime
SEED = 20261210
OUT = 'data/'

def write(name, lines):
    with open(OUT + name, 'w', encoding='utf-8', newline='') as f:
        f.write('\n'.join(lines) + '\n')

# ---------- 9.1 choir.txt ----------
random.seed(SEED + 1)
choir = ['Antal Boróka', 'Bartos Levente', 'Csernus Hanga', 'Dobos Áron', 'Erdei Zsófia', 'Fodor Máté',
         'Gulyás Emese', 'Halmos Kristóf', 'Illés Dorka', 'Juhos Benedek', 'Kádár Lilla', 'Lantos Vince']
write('choir.txt', choir)

# ---------- 9.2 pool-temperatures.txt ----------
random.seed(SEED + 2)
temps = [21.5, 22.0, 22.4, 23.1, 23.9, 24.0, 24.6, 25.2, 25.8, 26.3, 26.3, 25.1, 24.2, 23.6, 22.8, 23.0, 23.7, 24.4, 25.0, 25.5, 24.9]
write('pool-temperatures.txt', ['Tóparti strand, a víz hőmérséklete reggel 8 órakor, 2026. július 1–21.'] + [f'{t:.1f}' for t in temps])

# ---------- 9.3, 9.6 boardgames.csv ----------
random.seed(SEED + 3)
games = [
    ('Kincses Sziget', 2, 4, 45, 8990, 7.8), ('Várépítők', 2, 5, 90, 14990, 8.4), ('Űrkikötő', 1, 4, 120, 21990, 8.9),
    ('Sárkányvadászok', 3, 6, 60, 11990, 7.2), ('Betűvihar', 2, 8, 20, 4990, 6.5), ('Piaci Nap', 2, 4, 30, 6490, 7.0),
    ('Vasútbárók', 2, 5, 75, 16990, 8.1), ('Erdei Ösvény', 1, 4, 40, 8000, 7.6), ('Kockapóker', 2, 6, 15, 2990, 6.1),
    ('Titkos Ügynökök', 4, 8, 25, 7490, 7.9), ('Dzsungeltúra', 2, 4, 61, 9990, 6.8), ('Lovagi Torna', 2, 2, 30, 5990, 7.4),
    ('Gyémántbánya', 3, 5, 50, 8001, 7.1), ('Tengeri Csata', 2, 2, 20, 3490, 6.0), ('Mesterdetektív', 3, 8, 60, 12490, 8.0),
    ('Szüret', 1, 5, 90, 21990, 8.6),
]
write('boardgames.csv', ['Cim,MinFo,MaxFo,Perc,Ar_Ft,Ertekeles'] + [f'{c},{a},{b},{p},{ar},{e:.1f}' for c, a, b, p, ar, e in games])

# ---------- 9.4 market-prices.csv (fejléc nélkül, pontosvessző, tizedesvessző, szóközök, üres sor) ----------
random.seed(SEED + 4)
market = [('paradicsom', 'kg', '899,5', 'nem'), ('paprika', 'kg', '1190', 'nem'), ('újhagyma', 'csomó', '349,9', 'igen'),
          ('tojás', 'db', '89,5', 'igen'), ('alma', 'kg', '549', 'igen'), ('burgonya', 'kg', '399,9', 'nem'),
          ('méz', 'üveg', '3490', 'igen'), ('sárgarépa', 'kg', '459,5', 'nem'), ('retek', 'csomó', '299', 'igen'),
          ('dió', 'kg', '4990', 'nem'), ('szamóca', 'kg', '2490,5', 'igen')]
lines = []
for i, (t, e, a, b) in enumerate(market):
    sep = ' ; ' if i in (2, 6) else ';'
    lines.append(sep.join([t, e, a, b]))
    if i == 4: lines.append('')
write('market-prices.csv', lines)

# ---------- 9.5 rentals.csv ----------
random.seed(SEED + 5)
tools = [('ütvefúró', 3500), ('betonkeverő', 6000), ('magasnyomású mosó', 4500), ('láncfűrész', 5500), ('alumíniumlétra', 2000),
         ('csempevágó', 3000), ('parkettacsiszoló', 9000), ('utánfutó', 8000), ('lombszívó', 2500), ('festékszóró', 4000)]
D = datetime.date
rent = [  # (eszköz index, kiadás, visszahozás)
    (0, D(2026, 9, 3), D(2026, 9, 3)),    # aznap visszahozta: 1 nap
    (1, D(2026, 9, 5), D(2026, 9, 7)),
    (7, D(2026, 9, 11), D(2026, 9, 13)),  # vasárnapi visszahozás
    (4, D(2026, 9, 14), D(2026, 9, 15)),
    (6, D(2026, 9, 18), D(2026, 9, 21)),
    (2, D(2026, 9, 25), D(2026, 9, 26)),  # szombati visszahozás
    (3, D(2026, 9, 30), D(2026, 10, 2)),  # hónaphatáron át
    (5, D(2026, 10, 1), D(2026, 10, 1)),  # október első napja, 1 nap
    (0, D(2026, 10, 5), D(2026, 10, 9)),
    (8, D(2026, 10, 9), D(2026, 10, 10)),
    (6, D(2026, 10, 12), D(2026, 10, 19)),  # leghosszabb: 8 nap
    (9, D(2026, 10, 16), D(2026, 10, 18)),
    (1, D(2026, 10, 20), D(2026, 10, 27)),  # holtverseny a leghosszabbnál: 8 nap
    (7, D(2026, 10, 23), D(2026, 10, 25)),
    (4, D(2026, 10, 31), D(2026, 11, 2)),   # október utolsó napja
    (2, D(2026, 11, 1), D(2026, 11, 1)),    # november első napja
    (3, D(2026, 11, 6), D(2026, 11, 8)),
    (5, D(2026, 11, 10), D(2026, 11, 12)),
    (8, D(2026, 11, 14), D(2026, 11, 14)),
    (9, D(2026, 11, 20), D(2026, 11, 24)),
]
write('rentals.csv', ['Azonosito,Eszkoz,Kiadas,Visszahozas,NapiDij_Ft'] +
      [f'K{i + 101},{tools[t][0]},{a.isoformat()},{b.isoformat()},{tools[t][1]}' for i, (t, a, b) in enumerate(rent)])

# ---------- 9.8 calls.csv ----------
random.seed(SEED + 6)
DT = datetime.datetime
mob = ['06 20 000 0101', '06 30 000 0202', '06 70 000 0303', '06 20 000 0404', '06 30 000 0505']
bp = ['06 1 000 1111', '06 1 000 2222', '06 1 000 3333']
vid = ['06 62 000 111', '06 52 000 222', '06 96 000 333', '06 72 000 444']
fixed = [  # határesetek: (szám, kezdet, hossz másodpercben)
    (mob[0], DT(2026, 9, 1, 6, 59, 59), 60),     # csúcsidő előtt 1 mp-cel indul, pontosan 1 perc
    (bp[0], DT(2026, 9, 3, 7, 0, 0), 61),        # csúcsidő első másodperce, 61 mp = 2 megkezdett perc
    (mob[1], DT(2026, 9, 2, 17, 59, 59), 125),   # csúcsidő utolsó másodperce
    (vid[0], DT(2026, 9, 4, 18, 0, 0), 59),      # csúcsidő után, 59 mp = 1 perc
    (mob[2], DT(2026, 9, 5, 23, 58, 30), 420),   # éjfélen átnyúló hívás
    (bp[1], DT(2026, 9, 9, 12, 0, 0), 1),        # 1 másodperces hívás
    (mob[3], DT(2026, 9, 14, 9, 15, 0), 3600),   # pontosan 1 óra, a leghosszabb
    (vid[1], DT(2026, 9, 30, 23, 50, 0), 300),   # a hónap utolsó estéje
]
calls = list(fixed)
def overlaps(c):
    for o in calls:
        if c[1] < o[1] + datetime.timedelta(seconds=o[2] + 60) and o[1] < c[1] + datetime.timedelta(seconds=c[2] + 60):
            return True
    return False
while len(calls) < 40:
    day = random.randint(1, 30)
    h = random.choice([6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22])
    start = DT(2026, 9, day, h, random.randint(0, 59), random.randint(0, 59))
    length = random.choice([random.randint(5, 59), random.randint(62, 300), random.randint(301, 1500)])
    c = (random.choice(mob * 3 + bp * 2 + vid), start, length)
    if not overlaps(c): calls.append(c)
calls.sort(key=lambda c: c[1])
write('calls.csv', ['Hivott,Kezdet,Veg'] +
      [f'{n},{s:%Y-%m-%d %H:%M:%S},{s + datetime.timedelta(seconds=l):%Y-%m-%d %H:%M:%S}' for n, s, l in calls])

# ---------- 9. fejezet vége: quiz-scores.csv (összefoglaló), hikes.txt (kapott program) ----------
write('quiz-scores.csv', ['Nev,Pont', 'Ács Lili,34', 'Bodó Máté,21', 'Cser Anna,40', 'Dudás Bence,24', 'Erős Kata,25', 'Füzi Dani,12', 'Gál Emma,38', 'Hegyi Zalán,25'])
hikes = [('Sas-hegyi körtúra', '2026-04-11', 12.5), ('Malom-völgy', '2026-04-25', 8.0), ('Kilátó-ösvény', '2026-05-09', 21.3),
         ('Tóparti séta', '2026-05-30', 5.2), ('Gerinctúra', '2026-06-13', 17.8), ('Barlang-kör', '2026-06-27', 21.3)]
write('hikes.txt', [x for n, d, k in hikes for x in (n, d, f'{k:.1f}')])

# ---------- 12–13. fejezet: trains.csv ----------
random.seed(SEED + 7)
price = {'Szeged': 4290, 'Debrecen': 4990, 'Pécs': 5290, 'Győr': 3190, 'Miskolc': 4390, 'Kecskemét': 2590, 'Szolnok': 2390,
         'Székesfehérvár': 1590, 'Sopron': 4990, 'Nyíregyháza': 5490, 'Békéscsaba': 4690, 'Eger': 3390, 'Vác': 790, 'Cegléd': 1790,
         'Bécs': 9900, 'Pozsony': 8400, 'Kolozsvár': 14500, 'Zágráb': 11900}
plan = [  # (típus, cél, hányszor)
    ('személy', 'Vác', 5), ('személy', 'Cegléd', 4), ('személy', 'Székesfehérvár', 4), ('személy', 'Szolnok', 3),
    ('gyors', 'Szeged', 3), ('gyors', 'Miskolc', 3), ('gyors', 'Győr', 2), ('gyors', 'Kecskemét', 2), ('gyors', 'Eger', 1), ('gyors', 'Békéscsaba', 2),
    ('InterCity', 'Szeged', 3), ('InterCity', 'Debrecen', 4), ('InterCity', 'Pécs', 3), ('InterCity', 'Sopron', 2), ('InterCity', 'Nyíregyháza', 2), ('InterCity', 'Miskolc', 2),
    ('nemzetközi', 'Bécs', 3), ('nemzetközi', 'Pozsony', 1), ('nemzetközi', 'Kolozsvár', 1), ('nemzetközi', 'Zágráb', 1),
]
trains = []
for typ, dest, n in plan:
    for _ in range(n):
        trains.append([typ, dest])
random.shuffle(trains)
minute = 4 * 60 + 35
rows = []
numbers = random.sample(range(100, 999), len(trains))
for i, (typ, dest) in enumerate(trains):
    minute += random.choice([9, 12, 15, 18, 21, 24, 27, 30])
    cars = {'személy': random.choice([3, 4, 5]), 'gyors': random.choice([5, 6, 7]), 'InterCity': random.choice([6, 7, 8, 9]), 'nemzetközi': random.choice([7, 8, 9, 10])}[typ]
    passengers = int(cars * 80 * random.uniform(0.25, 0.97))
    delay = random.choice([0, 0, 0, 0, 0, 2, 3, 4, 5, 6, 8, 11, 14, 19, 26])
    prefix = {'személy': 'S', 'gyors': 'G', 'InterCity': 'IC', 'nemzetközi': 'EC'}[typ]
    rows.append([f'{prefix}{numbers[i]}', typ, dest, f'{minute // 60:02d}:{minute % 60:02d}', random.randint(1, 12), cars, passengers, price[dest], delay])
# kézi határesetek: holtverseny a legnagyobb késésnél (47 perc), egy telt ház (9 kocsi = 720 hely)
for r in rows:
    if r[8] > 30: r[8] = 26
late = [r for r in rows if r[1] == 'nemzetközi'][1], [r for r in rows if r[2] == 'Nyíregyháza'][-1]
for r in late: r[8] = 47
full = [r for r in rows if r[2] == 'Pécs'][-1]
full[6] = full[5] * 80
write('trains.csv', ['Jaratszam,Tipus,Celallomas,Indulas,Vagany,Kocsik,Utasok,Jegyar_Ft,Keses_perc'] + [','.join(map(str, r)) for r in rows])

# ---------- 12.6 theatre.csv ----------
random.seed(SEED + 8)
rooms = {'Nagyterem': 320, 'Kamaraterem': 96, 'Stúdió': 48}
plays = [('A molnár lánya', 'dráma', 'Nagyterem', 5900), ('Három kívánság', 'mesejáték', 'Kamaraterem', 2900),
         ('Éjféli vonat', 'krimi', 'Nagyterem', 6400), ('A hallgatag szomszéd', 'vígjáték', 'Kamaraterem', 4900),
         ('Tavaszi zápor', 'musical', 'Nagyterem', 7900), ('A kölcsönkért esernyő', 'vígjáték', 'Nagyterem', 5400),
         ('Üres szék', 'dráma', 'Stúdió', 3900), ('Csipkebogyó királyfi', 'mesejáték', 'Stúdió', 2500)]
sched = [(3, 0), (4, 4), (5, 3), (6, 1), (7, 2), (7, 4), (8, 7), (8, 5), (10, 6), (11, 0), (12, 3), (13, 2), (14, 4), (14, 1),
         (15, 7), (15, 5), (17, 6), (18, 2), (19, 3), (20, 0), (21, 4), (21, 1), (22, 5), (22, 7), (24, 6), (26, 3), (27, 2), (28, 4), (29, 5), (29, 1)]
th = []
for day, pi in sched:
    title, genre, room, pr = plays[pi]
    cap = rooms[room]
    sold = int(cap * random.uniform(0.45, 1.0))
    th.append([f'2026-11-{day:02d}', title, genre, room, cap, sold, pr])
# határesetek: telt ház (eladott = férőhely) három előadáson, köztük a legkisebb teremben; holtverseny a legkevesebb nézőnél
th[4][5] = 320; th[13][5] = 96; th[23][5] = 48; th[8][5] = 19; th[16][5] = 19
write('theatre.csv', ['Datum,Cim,Mufaj,Terem,Ferohely,EladottJegy,Jegyar_Ft'] + [','.join(map(str, r)) for r in th])

# ---------- 13.7 matches.csv ----------
random.seed(SEED + 9)
teams = ['Tiszakanyar SE', 'Bükkalja FC', 'Rétköz SK', 'Homokhát SC', 'Vadvirág TE', 'Kőhíd FC']
# körmérkőzés oda-vissza: 10 forduló, fordulónként 3 mérkőzés
def round_robin(ts):
    ts = ts[:]
    rounds = []
    for r in range(len(ts) - 1):
        rounds.append([(ts[i], ts[-1 - i]) for i in range(len(ts) // 2)])
        ts = [ts[0]] + [ts[-1]] + ts[1:-1]
    return rounds
first_half = round_robin(teams)
all_rounds = first_half + [[(b, a) for a, b in rnd] for rnd in first_half]
start = datetime.date(2026, 8, 15)
ms = []
for ri, rnd in enumerate(all_rounds):
    d = start + datetime.timedelta(days=7 * ri)
    for hi, (h, a) in enumerate(rnd):
        hg = random.choice([0, 1, 1, 2, 2, 3, 4]); ag = random.choice([0, 0, 1, 1, 2, 3])
        if h == 'Vadvirág TE' and hg > ag: hg = ag  # a Vadvirág otthon egyszer sem nyer
        ms.append([ri + 1, (d + datetime.timedelta(days=hi % 2)).isoformat(), h, a, hg, ag, random.randint(120, 900)])
ms[5][4:6] = [0, 0]          # egyetlen gól nélküli mérkőzés
ms[17][4:7] = [5, 4, 1240]   # a legtöbb gól, és az egyetlen 1000 fő feletti nézőszám
ms[22][6] = 1000             # pontosan 1000 néző: nem "több mint 1000"
write('matches.csv', ['Fordulo,Datum,Hazai,Vendeg,HazaiGol,VendegGol,Nezok'] + [','.join(map(str, r)) for r in ms])

# ---------- 14–16. fejezet: concerts.csv, stages.csv ----------
random.seed(SEED + 10)
acts = [  # (előadó, műfaj, ország)
    ('Hajnali Járat', 'rock', 'HU'), ('Kék Bolygó', 'pop', 'HU'), ('Szélkakas', 'népzene', 'HU'), ('Parázs', 'rock', 'HU'),
    ('Neon Liget', 'elektronikus', 'HU'), ('Vadgesztenye', 'pop', 'HU'), ('Holdvilág Kvartett', 'jazz', 'HU'), ('DJ Tücsök', 'elektronikus', 'HU'),
    ('Ötödik Évszak', 'pop', 'HU'), ('Rozsda', 'rock', 'HU'), ('Tengerszem', 'jazz', 'HU'), ('Búzavirág Banda', 'népzene', 'HU'),
    ('Kontraszt', 'hiphop', 'HU'), ('Villanyfény', 'elektronikus', 'HU'), ('Mákvirág', 'pop', 'HU'), ('Árnyékbokszoló', 'hiphop', 'HU'),
    ('Cserebogár', 'népzene', 'HU'), ('Öreg Híd', 'rock', 'HU'), ('Zápor', 'pop', 'HU'), ('Éjjeli Őrjárat', 'rock', 'HU'),
    ('Northern Lanterns', 'rock', 'UK'), ('Velvet Harbour', 'pop', 'UK'), ('Kaltwasser', 'elektronikus', 'DE'), ('Los Girasoles', 'pop', 'ES'),
    ('Mare Blu', 'jazz', 'IT'), ('Alpenglühen Trio', 'népzene', 'AT'), ('Static Garden', 'elektronikus', 'DE'), ('Piccola Luna', 'pop', 'IT'),
]
stage_cap = {'Nagyszínpad': 12000, 'Tóparti színpad': 4000, 'Akusztik sátor': 800}
stage_genres = {'Nagyszínpad': ['rock', 'pop', 'elektronikus', 'hiphop'], 'Tóparti színpad': ['pop', 'elektronikus', 'hiphop', 'rock', 'jazz'], 'Akusztik sátor': ['jazz', 'népzene', 'pop']}
days = ['2026-07-17', '2026-07-18', '2026-07-19']
slots = {'Nagyszínpad': ['17:00', '18:30', '20:00', '21:45', '23:30'], 'Tóparti színpad': ['16:00', '17:30', '19:00', '20:30', '22:00'], 'Akusztik sátor': ['15:00', '16:15', '17:30', '18:45', '20:00']}
cons = []
for d in days:
    today = set()
    for st, times in slots.items():
        for t in times:
            cand = [a for a in acts if a[1] in stage_genres[st] and a[0] not in today]
            a = random.choice(cand)
            today.add(a[0])
            hour = int(t[:2])
            fill = random.uniform(0.25, 0.6) if hour < 18 else random.uniform(0.5, 1.0)
            length = random.choice([45, 50, 60, 60, 75, 90]) if st != 'Nagyszínpad' else random.choice([60, 75, 90, 90, 105])
            cons.append([d, t, st, a[0], a[1], a[2], length, int(stage_cap[st] * fill)])
random.shuffle(cons)  # a fájl nincs időrendben
# kézi határesetek
for r in cons:
    key = (r[0], r[1], r[2])
    if key == ('2026-07-17', '20:30', 'Tóparti színpad'): r[7] = 4150   # a befogadóképesség (4000) felett
    if key == ('2026-07-17', '18:45', 'Akusztik sátor'): r[7] = 800     # pontosan a befogadóképesség
top = sorted(cons, key=lambda r: -r[7])
top[3][7] = top[2][7]   # holtverseny a nézőszám szerinti 3–4. helyen
write('concerts.csv', ['Nap,Kezdes,Szinpad,Eloado,Mufaj,Orszag,Hossz_perc,Nezok'] + [','.join(map(str, r)) for r in cons])
write('stages.csv', ['Szinpad,Befogadokepesseg,Fedett', 'Nagyszínpad,12000,nem', 'Tóparti színpad,4000,nem', 'Akusztik sátor,800,igen', 'Gyerekszínpad,300,igen'])

# ---------- 14.7 used-cars.csv ----------
random.seed(SEED + 11)
models = [('Suzuki', 'Swift'), ('Suzuki', 'Vitara'), ('Opel', 'Astra'), ('Opel', 'Corsa'), ('Skoda', 'Octavia'), ('Skoda', 'Fabia'),
          ('Toyota', 'Yaris'), ('Toyota', 'Corolla'), ('Ford', 'Focus'), ('Volkswagen', 'Golf'), ('Dacia', 'Duster'), ('Kia', 'Ceed')]
sites = ['Győr', 'Szeged', 'Debrecen', 'Pécs']
cars = []
for i in range(34):
    b, m = random.choice(models)
    year = random.randint(2008, 2025)
    if b == 'Dacia' and year < 2011: year = 2011
    km = max(4000, int((2026 - year) * random.uniform(9000, 17000)))
    fuel = random.choice(['benzin', 'benzin', 'benzin', 'dízel', 'dízel'])
    if b in ('Toyota', 'Kia', 'Suzuki') and year >= 2017 and random.random() < 0.45: fuel = 'hibrid'
    if b in ('Suzuki', 'Dacia') and fuel == 'dízel' and year >= 2019: fuel = 'benzin'
    base = 9_300_000 if fuel == 'hibrid' else 7_800_000
    pr = int(base * (0.87 ** (2026 - year)) * random.uniform(0.88, 1.12) / 10000) * 10000 + 490_000
    cars.append([b, m, year, km, fuel, pr, random.choice(sites)])
# kézi határesetek
cars[3][2] = 2016; cars[3][5] = 3_000_000          # pontosan 3 millió Ft
cars[9][3] = 100_000                               # pontosan 100 000 km
cars[12][2] = 2020; cars[20][2] = 2020             # 2020-as évjárat: a "2020 utáni" határa
oldest = sorted(range(len(cars)), key=lambda i: cars[i][2])[:2]
cars[oldest[0]][5] = cars[oldest[1]][5] = 890_000  # holtverseny a legolcsóbbnál
write('used-cars.csv', ['Marka,Modell,Evjarat,Km,Uzemanyag,Ar_Ft,Telephely'] + [','.join(map(str, r)) for r in cars])

# ---------- 16.8 election.csv ----------
random.seed(SEED + 12)
fam = ['Balla', 'Cseh', 'Deák', 'Egri', 'Fehér', 'Gergely', 'Hajdú', 'Jakab', 'Kelemen', 'Lukács', 'Major', 'Nemes', 'Oláh', 'Pál', 'Rigó', 'Sipos', 'Tar', 'Udvardi', 'Vadász', 'Zsigmond']
giv = ['Ábel', 'Bori', 'Csongor', 'Dorina', 'Emma', 'Flóra', 'Gergő', 'Hanna', 'Imre', 'Janka', 'Kende', 'Luca', 'Milán', 'Nóra', 'Olivér', 'Panna', 'Rozi', 'Soma', 'Tímea', 'Zalán']
names = random.sample([f'{a} {b}' for a in fam for b in giv], 40)
groups = ['Zöld Suli', 'Sportkör', 'Művészkör', 'Kockák', '-']
el = []
k = 0
for district, n in zip(range(1, 9), [5, 6, 4, 5, 6, 4, 5, 5]):
    gs = random.sample(groups, min(n, 5)) + ['-'] * max(0, n - 5)
    for j in range(n):
        el.append([district, random.randint(18, 240), names[k], gs[j]]); k += 1
el[7][1] = el[30][1] = max(e[1] for e in el) + 7   # holtverseny a legtöbb szavazatnál, két külön körzetben
random.shuffle(el)
write('election.csv', ['Korzet,Szavazat,Nev,Csoport'] + [','.join(map(str, r)) for r in el])


