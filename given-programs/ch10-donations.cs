#nullable disable
// Kapott program a 10. fejezethez: adományok összesítése. Lefut, nem jelez hibát, mégis rossz eredményt ír ki.
// Adatfájl: donations.csv (10.1 feladat).
const string FilePath = "..\\..\\..\\data\\donations.csv";

int count = 0;
int total = 0;
int largest = 0;
string largestName = "";
try
{
    using StreamReader reader = new(FilePath);
    reader.ReadLine();
    while (!reader.EndOfStream)
    {
        string[] parts = reader.ReadLine().Split(';');
        int amount = int.Parse(parts[2]);
        count++;
        total += amount;
        if (amount > largest)
        {
            largest = amount;
            largestName = parts[0];
        }
    }
}
catch
{
}
Console.WriteLine($"{count} adomány, összesen {total:N0} Ft");
Console.WriteLine($"A legnagyobb: {largestName}, {largest:N0} Ft");
