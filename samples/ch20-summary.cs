// Összefoglaló program a 20. fejezethez: statikus tagok.
// Csomagfeladás: közös számláló, statikus gyártómetódus, statikus osztály a szabályokkal, bővítő metódus.
#nullable disable
string[] lines = ["Fehér Zalán;2,4", "Cseh Anna;0,3", "Barta Olivér;12"];
List<Parcel> parcels = [];
foreach (string line in lines)
{
    parcels.Add(Parcel.Parse(line));                     // statikus metódus: az osztály nevén át hívod
}

foreach (Parcel parcel in parcels)
{
    Console.WriteLine($"{parcel.Code}  {parcel.Recipient,-13}{parcel.WeightKg,5:F1} kg {parcel.Fee.ToForint(),9}");
}
try
{
    parcels.Add(Parcel.Parse("Dudás Bence;25"));         // túl nehéz: nem jön létre, sorszámot sem kap
}
catch (ArgumentOutOfRangeException)
{
    Console.WriteLine("A 25 kg-os csomag nem adható fel.");
}
Console.WriteLine($"Feladott csomagok: {Parcel.Count}");                 // statikus tulajdonság
Console.WriteLine($"Összesen: {parcels.Sum(p => p.Fee).ToForint()}");    // bővítő metódus
Console.WriteLine($"Legfeljebb {Shipping.MaxWeightKg} kg adható fel, {Shipping.LastPickup:HH:mm}-ig aznap indul.");

static class MoneyExtensions                             // a rövidség kedvéért itt egy fájlban
{
    public static string ToForint(this int amount) => $"{amount:N0} Ft";
}

static class Shipping                                    // statikus osztály: szabályok, saját adat nélkül
{
    public const int BaseFee = 990;
    public const int FeePerKg = 150;
    public const int MaxWeightKg = 20;
    public static readonly TimeOnly LastPickup = new(16, 30);            // TimeOnly nem lehet const

    public static int FeeFor(double weightKg) => BaseFee + (int)Math.Ceiling(weightKg) * FeePerKg;
}

class Parcel
{
    private static int count;                            // az osztályé: egyetlen számláló

    public static int Count => count;

    public string Code { get; }                          // a példányé: minden csomagnak sajátja van
    public string Recipient { get; }
    public double WeightKg { get; }

    public int Fee => Shipping.FeeFor(WeightKg);

    public Parcel(string recipient, double weightKg)
    {
        if (weightKg <= 0 || weightKg > Shipping.MaxWeightKg)
        {
            throw new ArgumentOutOfRangeException(nameof(weightKg), weightKg, "A csomag tömege nem megengedett.");
        }
        Recipient = recipient;
        WeightKg = weightKg;
        count++;
        Code = $"CS-{count:D4}";
    }

    public static Parcel Parse(string line)              // gyártó metódus: szövegből objektum
    {
        string[] parts = line.Split(';');
        return new Parcel(parts[0], double.Parse(parts[1]));
    }
}

/*
A kimenete:

CS-0001  Fehér Zalán    2,4 kg  1 440 Ft
CS-0002  Cseh Anna      0,3 kg  1 140 Ft
CS-0003  Barta Olivér  12,0 kg  2 790 Ft
A 25 kg-os csomag nem adható fel.
Feladott csomagok: 3
Összesen: 5 370 Ft
Legfeljebb 20 kg adható fel, 16:30-ig aznap indul.
*/
