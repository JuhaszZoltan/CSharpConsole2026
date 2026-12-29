// Összefoglaló program a 14. fejezethez: LINQ, sorozatból sorozat.
// Kiválogatás, leképezés, különböző értékek, rendezés két szempont szerint, a végén négy lépés láncban.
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

/*
A kimenete:

A csoport: 3 fő
Antal Lili, Bodó Máté, Cseh Anna, Dudás Bence, Erdős Dóra
Csoportok: A, B
 91  Cseh Anna
 91  Erdős Dóra
 72  Antal Lili
 55  Dudás Bence
 38  Bodó Máté
B csoport legjobbjai: Dudás Bence (55), Bodó Máté (38)
*/
