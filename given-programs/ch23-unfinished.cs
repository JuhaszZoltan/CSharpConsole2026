#nullable disable
// Kapott program a 23. fejezethez: félbemaradt megoldás. Nem fordul le; a feladat az, hogy tíz percen belül működjön.
// Adatfájl: used-cars.csv (14.8 feladat). Az osztály a rövidség kedvéért a fájl végén van.
const string FilePath = "..\\..\\..\\data\\used-cars.csv";

List<UsedCar> cars = [];
using StreamReader reader = new(FilePath);
while (!reader.EndOfStream)
{
    string[] parts = reader.ReadLine().Split(',');
    cars.Add(new UsedCar
    {
        Brand = parts[0],
        Model = parts[1],
        Year = int.Parse(parts[2]),
        Km = parts[3],
        Fuel = parts[4],
        Price = int.Parse(parts[5]),
    });
}

Console.WriteLine($"1. feladat: {cars.Count} autó");

UsedCar cheapest = cars.Min(c => c.Price);
Console.WriteLine($"2. feladat: A legolcsóbb: {cheapest.Brand} {cheapest.Model}, {cheapest.Price:N0} Ft")

Console.WriteLine($"3. feladat: Az átlagár: {car.Average(c => c.Price):N0} Ft");

Console.WriteLine("4. feladat:");
foreach (var g in cars.GroupBy(c => c.Fuel).OrderByDescending(g => g.Count()))
{
    Console.WriteLine($"    {g.Fuel}: {g.Count()} db");
}

class UsedCar
{
    public string Brand { get; set; }
    public string Model { get; set; }
    public int Year { get; set; }
    public int Km { get; set; }
    public string Fuel { get; set; }
    public int Price { get; set; }
}
