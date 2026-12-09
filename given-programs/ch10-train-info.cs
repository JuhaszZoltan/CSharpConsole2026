#nullable disable
const string FilePath = "..\\..\\..\\data\\trains.csv";

List<Train> trains = [];
using (StreamReader reader = new(FilePath))
{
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
}

// Kapott program a 10. fejezethez: információs pult.
// Előtte: a trains.csv beolvasása a trains listába (9.1 feladat).

Console.Write("Járatszám: ");
string number = Console.ReadLine();

Train train = trains.First(t => t.Number == number);
Console.WriteLine(train);

bool hasLater = false;
foreach (Train other in trains)
{
    if (other.Destination == train.Destination && other.Departure > train.Departure)
    {
        hasLater = true;
        break;
    }
}
Console.WriteLine(hasLater ? "Később még indul járat ugyanoda." : "Ma ez az utolsó járat oda.");

int index = -1;
for (int i = 0; i < trains.Count; i++)
{
    if (trains[i].Platform == train.Platform && trains[i].Departure > train.Departure)
    {
        index = i;
        break;
    }
}
if (index == -1)
{
    Console.WriteLine("Erről a vágányról ma már nem indul több vonat.");
}
else
{
    Console.WriteLine($"A vágányról a következő vonat: {trains[index].Number}, {trains[index].Departure:HH\\:mm}");
}

bool allOnTime = true;
foreach (Train other in trains)
{
    if (other.Destination == train.Destination && other.Delay > 0)
    {
        allOnTime = false;
        break;
    }
}
Console.WriteLine(allOnTime ? "Ide ma minden járat pontosan indult." : "Ide ma volt késő járat.");
