// Összefoglaló program a 12. fejezethez: LINQ, sorozatból egy érték.
// Megszámlálás, összeg, átlag, szélsőérték egy csoport tanulóin; mi a teendő üres sorozatnál.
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

/*
A kimenete:

Létszám: 5
A csoport: 3 fő
Összpontszám: 347
Átlag: 69,4
Legjobb pontszám: 91
Leggyengébb: Bodó Máté (38 pont)
B csoport átlaga: 46,5
C csoport nincs.
*/
