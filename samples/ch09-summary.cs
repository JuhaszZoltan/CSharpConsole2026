// Összefoglaló program a 9. fejezethez: fájlkezelés.
// Kvízpontok beolvasása, a legalább 25 pontosok kiírása új fájlba, napló hozzáfűzéssel.
// Adatfájl: quiz-scores.csv (a fejléce Nev,Pont). A program a data mappába írja a passed.csv és a log.txt fájlt.
#nullable disable
const string DataFolder = "..\\..\\..\\data\\";
const int Limit = 25;

List<Score> scores = [];
using StreamReader reader = new(DataFolder + "quiz-scores.csv");      // olvasás
reader.ReadLine();                                                    // fejléc
while (!reader.EndOfStream)                                           // soronként
{
    string[] parts = reader.ReadLine().Split(',');                    // darabolás
    scores.Add(new Score { Name = parts[0], Points = int.Parse(parts[1]) });
}
Console.WriteLine($"Beolvasott sorok: {scores.Count}");

int passed = 0;
using StreamWriter writer = new(DataFolder + "passed.csv");           // írás: felülír
writer.WriteLine("Nev,Pont");
foreach (Score score in scores)
{
    if (score.Points >= Limit)
    {
        writer.WriteLine($"{score.Name},{score.Points}");
        passed++;
    }
}
Console.WriteLine($"Legalább {Limit} pontos: {passed}");

using StreamWriter log = new(DataFolder + "log.txt", append: true);   // hozzáfűzés
log.WriteLine($"{DateTime.Now:yyyy-MM-dd HH:mm} határ: {Limit} pont, megfelelt: {passed}");

class Score            // a rövidség kedvéért itt egy fájlban; a saját projektedben külön fájlba kerül
{
    public string Name { get; set; }
    public int Points { get; set; }
}

/*
A kimenete:

Beolvasott sorok: 8
Legalább 25 pontos: 5
*/
