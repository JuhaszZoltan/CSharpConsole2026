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

// Kapott program a 12. fejezethez: a pályaudvar napi adatai ciklusokkal.
// Előtte: a trains.csv beolvasása a trains listába (12.1 feladat).

int longTrains = 0;
foreach (Train train in trains)
{
    if (train.Cars >= 8)
    {
        longTrains++;
    }
}
Console.WriteLine($"1. Legalább 8 kocsis szerelvények: {longTrains}");

int fastPassengers = 0;
foreach (Train train in trains)
{
    if (train.Type == "gyors")
    {
        fastPassengers += train.Passengers;
    }
}
Console.WriteLine($"2. A gyorsvonatok utasai: {fastPassengers}");

int localSum = 0;
int localCount = 0;
foreach (Train train in trains)
{
    if (train.Type == "személy")
    {
        localSum += train.Price;
        localCount++;
    }
}
Console.WriteLine($"3. A személyvonatok átlagos jegyára: {(double)localSum / localCount:F0} Ft");

int mostPassengers = trains[0].Passengers;
foreach (Train train in trains)
{
    if (train.Passengers > mostPassengers)
    {
        mostPassengers = train.Passengers;
    }
}
Console.WriteLine($"4. A legtöbb utas egy vonaton: {mostPassengers}");

Train cheapestIc = null;
foreach (Train train in trains)
{
    if (train.Type == "InterCity" && (cheapestIc == null || train.Price < cheapestIc.Price))
    {
        cheapestIc = train;
    }
}
Console.WriteLine($"5. A legolcsóbb InterCity: {cheapestIc.Number} ({cheapestIc.Destination}), {cheapestIc.Price} Ft");

int lateBeforeNoon = 0;
int lateAfterNoon = 0;
foreach (Train train in trains)
{
    if (train.Delay > 0)
    {
        if (train.Departure.Hour < 12)
        {
            lateBeforeNoon++;
        }
        else
        {
            lateAfterNoon++;
        }
    }
}
Console.WriteLine($"6. Késő járatok: délelőtt {lateBeforeNoon}, délután {lateAfterNoon}");
