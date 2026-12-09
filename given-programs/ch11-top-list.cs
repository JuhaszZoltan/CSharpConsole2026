#nullable disable
const string DataFolder = "..\\..\\..\\data\\";

List<Concert> concerts = [];
using (StreamReader reader = new(DataFolder + "concerts.csv"))
{
    reader.ReadLine();
    while (!reader.EndOfStream)
    {
        string[] parts = reader.ReadLine().Split(',');
        concerts.Add(new Concert
        {
            Day = DateTime.Parse(parts[0]),
            Start = TimeOnly.Parse(parts[1]),
            Stage = parts[2],
            Performer = parts[3],
            Genre = parts[4],
            Country = parts[5],
            Minutes = int.Parse(parts[6]),
            Audience = int.Parse(parts[7]),
        });
    }
}

// Kapott program a 11. fejezethez: a Nagyszínpad toplistája.
// Előtte: a concerts.csv beolvasása a concerts listába (11.1 feladat).

var top = concerts
    .Where(c => c.Stage == "Nagyszínpad")
    .OrderByDescending(c => c.Audience)
    .Take(5)
    .Select(c => $"{c.Performer} ({c.Audience} néző)");

Console.WriteLine("A Nagyszínpad öt legnézettebb koncertje:");
foreach (string line in top)
{
    Console.WriteLine($"  {line}");
}

var firstFive = concerts
    .Take(5)
    .Where(c => c.Stage == "Nagyszínpad")
    .OrderByDescending(c => c.Audience)
    .Select(c => $"{c.Performer} ({c.Audience} néző)");

Console.WriteLine("Ez mi lehet?");
foreach (string line in firstFive)
{
    Console.WriteLine($"  {line}");
}

var performers = concerts
    .Where(c => c.Stage == "Nagyszínpad")
    .Select(c => c.Performer)
    .Distinct()
    .Order();
Console.WriteLine($"A Nagyszínpad előadói ({performers.Count()}): {string.Join(", ", performers)}");
