#nullable disable
const string FilePath = "..\\..\\..\\data\\trains.csv";

List<Train> trains = [];
using StreamReader reader = new(FilePath);
reader.ReadLine();
while (!reader.EndOfStream)
{
    string[] parts = reader.ReadLine().Split(',');
    trains.Add(new Train
    {
        Number = parts[0],
        Type = parts[1],
        Destination = parts[2],
        Departure = TimeOnly.Parse(parts[3]),
        Platform = int.Parse(parts[4]),
        Cars = int.Parse(parts[5]),
        Passengers = int.Parse(parts[6]),
        Price = int.Parse(parts[7]),
        Delay = int.Parse(parts[8]),
    });
}

// Kapott program a 13. fejezethez: járatinformáció.
// Előtte: a trains.csv beolvasása a trains listába (12.1 feladat).

Console.Write("Járatszám: ");
string number = Console.ReadLine();

Train train = trains.First(t => t.Number == number);
Console.WriteLine(train);

int later = 0;
while (later < trains.Count
    && !(trains[later].Destination == train.Destination && trains[later].Departure > train.Departure))
{
    later++;
}
bool hasLater = later < trains.Count;
Console.WriteLine(hasLater ? "Később még indul járat ugyanoda." : "Ma ez az utolsó járat oda.");

int next = 0;
while (next < trains.Count
    && !(trains[next].Platform == train.Platform && trains[next].Departure > train.Departure))
{
    next++;
}
if (next == trains.Count)
{
    Console.WriteLine("Erről a vágányról ma már nem indul több vonat.");
}
else
{
    Console.WriteLine($"A vágányról a következő vonat: {trains[next].Number}, {trains[next].Departure:HH:mm}");
}

int late = 0;
while (late < trains.Count
    && !(trains[late].Destination == train.Destination && trains[late].Delay > 0))
{
    late++;
}
bool allOnTime = late == trains.Count;
Console.WriteLine(allOnTime ? "Ide ma minden járat pontosan indult." : "Ide ma volt késő járat.");
