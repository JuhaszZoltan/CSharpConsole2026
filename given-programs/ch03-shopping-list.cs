// Kapott program a 3. fejezethez: bevásárlólista.
#nullable disable
List<string> items = ["kenyér", "tej", "alma", "sajt", "tej"];

Console.WriteLine($"A listán {items.Count} tétel van.");
for (int i = 0; i <= items.Count; i++)
{
    Console.WriteLine($"{i + 1}. {items[i]}");
}

items.Remove("tej");
Console.WriteLine($"Tej nélkül: {items.Count} tétel");
