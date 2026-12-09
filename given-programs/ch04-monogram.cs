// Kapott program a 4. fejezethez: monogram.
#nullable disable
Console.Write("Teljes név: ");
string name = Console.ReadLine();
int space = name.IndexOf(' ');
string monogram = name[0] + "." + name[space] + ".";
Console.WriteLine($"Monogram: {monogram}");
Console.WriteLine($"Vezetéknév: {name.Substring(0, space)}, keresztnév: {name.Substring(space)}");
