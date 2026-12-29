// Összefoglaló program a 13. fejezethez: LINQ, egy elem és igaz-hamis válasz.
// Any, All, First, Last, FirstOrDefault és FindIndex. A keresett nevet te adod meg.
#nullable disable
List<Student> students =
[
    new() { Name = "Antal Lili", Group = "A", Points = 72 },
    new() { Name = "Bodó Máté", Group = "B", Points = 38 },
    new() { Name = "Cseh Anna", Group = "A", Points = 91 },
    new() { Name = "Dudás Bence", Group = "B", Points = 55 },
    new() { Name = "Erdős Dóra", Group = "A", Points = 91 },
];
const int PassLimit = 40;

Console.WriteLine($"Volt bukás: {students.Any(s => s.Points < PassLimit)}");          // van-e olyan?
Console.WriteLine($"Mindenki átment: {students.All(s => s.Points >= PassLimit)}");    // mind olyan?

Student firstTop = students.First(s => s.Points == 91);                    // biztosan van ilyen
Console.WriteLine($"Az első 91 pontos: {firstTop.Name}");
Student lastTop = students.Last(s => s.Points == 91);
Console.WriteLine($"Az utolsó 91 pontos: {lastTop.Name}");

Console.Write("Kit keresel? ");
string name = Console.ReadLine();
Student found = students.FirstOrDefault(s => s.Name == name);              // lehet, hogy nincs ilyen
if (found is null)
{
    Console.WriteLine("Nincs ilyen nevű tanuló.");
}
else
{
    int index = students.FindIndex(s => s.Name == name);                   // hányadik?
    Console.WriteLine($"{found.Name}: {found.Points} pont, a névsor {index + 1}. tanulója");
}

class Student          // a rövidség kedvéért itt egy fájlban
{
    public string Name { get; set; }
    public string Group { get; set; }
    public int Points { get; set; }
}

/*
A kimenete, ha a keresett név Dudás Bence:

Volt bukás: True
Mindenki átment: False
Az első 91 pontos: Cseh Anna
Az utolsó 91 pontos: Erdős Dóra
Kit keresel? «Dudás Bence»
Dudás Bence: 55 pont, a névsor 4. tanulója
*/
