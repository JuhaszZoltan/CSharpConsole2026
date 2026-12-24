#nullable disable
// Kapott program a 25. fejezethez: taxióra.
const int BaseFare = 1_100;
const int PerKm = 440;

Console.Write("Megtett út (km): ");
int km = int.Parse(Console.ReadLine());
PrintFare(km);

Console.Write("Még egy út (km): ");
km = int.Parse(Console.ReadLine());
PrintFare(km);

static void PrintFare(int km)
{
    int fare = BaseFare + km * PerKm;
    int hour = DateTime.Now.Hour;
    if (hour >= 22 || hour < 6)
    {
        fare = fare * 120 / 100;                    // éjszakai pótdíj: 20%
        Console.WriteLine("Éjszakai díjszabás.");
    }
    if (km > 30)
    {
        fare = fare * 90 / 100;                     // hosszú út: 10% kedvezmény
    }
    Console.WriteLine($"Fizetendő: {fare:N0} Ft");
}
