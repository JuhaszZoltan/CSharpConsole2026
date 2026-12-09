// Kapott program a 08. fejezethez: túranapló. Egy túra adatai három sorban állnak.
#nullable disable
using System.Globalization;

const string FilePath = "..\\..\\..\\data\\hikes.txt";

using StreamReader reader = new(FilePath);
int count = 0;
while (!reader.EndOfStream)
{
    string name = reader.ReadLine();
    DateTime date = DateTime.Parse(reader.ReadLine());
    double km = double.Parse(reader.ReadLine(), CultureInfo.InvariantCulture);
    count++;
    Console.WriteLine($"{count}. {name}: {date:yyyy. MM. dd.}, {km:F1} km");
}
Console.WriteLine($"Túrák száma: {count}");
