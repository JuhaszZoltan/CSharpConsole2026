// Összefoglaló program a 16. fejezethez: szótár és csoportosítás.
// Ugyanaz a megszámlálás szótárral és GroupBy metódussal, utána csoportonként egy-egy összesítő sor.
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

/*
A kimenete:

A B csoport létszáma: 2
D csoport nincs.
A: 3 fő, átlag: 84,7
B: 2 fő, átlag: 46,5
C: 1 fő, átlag: 64,0
A csoport (3 fő) legjobbja: Cseh Anna, 91 pont
C csoport (1 fő) legjobbja: Fehér Zalán, 64 pont
B csoport (2 fő) legjobbja: Dudás Bence, 55 pont
A legnagyobb csoport: A
*/
