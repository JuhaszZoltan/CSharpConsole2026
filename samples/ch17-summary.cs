// Összefoglaló program a 17. fejezethez: LINQ, vizsgaszintű feladatok.
// Utak indulási idővel: hiányzó adat, napi összesítés, összetett kulcs, futó összeg, szomszédos elemek.
// A számozott megjegyzések a program hat lépését jelölik.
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

/*
A kimenete:

6 indulás, 5 érkezés, átlagosan 38,0 perc
12. 01.: 3 indulás, az első: Kati
12. 02.: 2 indulás, az első: Kati
12. 03.: 1 indulás, az első: Bence
Kati egy napon többször indult: 12. 01.
A 100. perc: 12. 01. 16:05, Kati
A leghosszabb szünet: 34,3 óra
*/
