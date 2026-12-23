#nullable disable
// Kapott program a 20. fejezethez: parkolóház.
ParkingGarage garage = new();
garage.Capacity = 3;
garage.PricePerHour = 600;

string[] events = ["be", "be", "ki 2", "be", "be", "be", "ki 5", "ki 1", "ki 1", "ki 3", "ki 2"];
foreach (string text in events)
{
    string[] parts = text.Split(' ');
    if (parts[0] == "be")
    {
        garage.Occupied++;
        Console.WriteLine($"Behajtás. Foglalt: {garage.Occupied}/{garage.Capacity}");
    }
    else
    {
        int fee = int.Parse(parts[1]) * garage.PricePerHour;
        garage.Occupied--;
        garage.Revenue += fee;
        Console.WriteLine($"Kihajtás, {fee} Ft. Foglalt: {garage.Occupied}/{garage.Capacity}");
    }
}
Console.WriteLine($"Bevétel: {garage.Revenue} Ft");

class ParkingGarage
{
    public int Capacity;
    public int PricePerHour;
    public int Occupied;
    public int Revenue;
}
