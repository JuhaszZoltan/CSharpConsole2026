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

// Kapott program a 12. fejezethez: nézőszámok színpadonként, szótárral.
// Előtte: a concerts.csv beolvasása a concerts listába (11.1 feladat).

Dictionary<string, int> audienceByStage = [];
Dictionary<string, int> concertsByStage = [];
foreach (Concert concert in concerts)
{
    if (!audienceByStage.ContainsKey(concert.Stage))
    {
        audienceByStage[concert.Stage] = 0;
        concertsByStage[concert.Stage] = 0;
    }
    audienceByStage[concert.Stage] += concert.Audience;
    concertsByStage[concert.Stage]++;
}

foreach (var pair in audienceByStage)
{
    double average = (double)pair.Value / concertsByStage[pair.Key];
    Console.WriteLine($"{pair.Key}: {concertsByStage[pair.Key]} koncert, {pair.Value} néző, átlag: {average:F0}");
}

string busiest = "";
int most = -1;
foreach (var pair in audienceByStage)
{
    if (pair.Value > most)
    {
        most = pair.Value;
        busiest = pair.Key;
    }
}
Console.WriteLine($"A legtöbb nézőt vonzó színpad: {busiest}");
