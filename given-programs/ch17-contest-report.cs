#nullable disable
const string DataFolder = "..\\..\\..\\data\\";

List<Contestant> contestants = [];
using StreamReader reader = new(DataFolder + "coding-contest.csv");
reader.ReadLine();
while (!reader.EndOfStream)
{
    string[] parts = reader.ReadLine().Split(';');
    contestants.Add(new Contestant { Name = parts[0], Language = parts[1], Points = int.Parse(parts[2]) });
}

// Kapott program a 17. fejezethez: versenyjegyzőkönyv. Lefordul és lefut, de négy sora rossz eredményt ír ki.
// Előtte: a coding-contest.csv beolvasása a contestants listába (17.2 feladat).

double average = contestants.Sum(c => c.Points) / contestants.Count;
Console.WriteLine($"Átlagos pontszám: {average:F1}");

int strong = contestants.Count(c => c.Points > 80);
Console.WriteLine($"Legalább 80 pontot ért el: {strong} fő");

Console.WriteLine("A három legjobb:");
foreach (Contestant c in contestants.Take(3).OrderByDescending(c => c.Points))
{
    Console.WriteLine($"  {c.Name} ({c.Language}): {c.Points} pont");
}

Console.WriteLine("Legalább 4 versenyző választotta:");
foreach (var g in contestants.Where(c => c.Points >= 4).GroupBy(c => c.Language))
{
    Console.WriteLine($"  {g.Key}: {g.Count()} fő");
}

var csharp = contestants.Where(c => c.Language == "C#").ToList();
Console.WriteLine($"A C#-osok átlaga: {csharp.Average(c => c.Points):F1} pont");
