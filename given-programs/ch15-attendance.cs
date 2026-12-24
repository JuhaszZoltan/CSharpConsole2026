#nullable disable
// Kapott program a 15. fejezethez: egy szakkör névsora és két alkalom jelenléti íve.
// Lefut, de egy tagot tévesen hiányzónak mutat: az ok az adatokban van.
List<string> group =
    ["Antal Lili", "Bodó Máté", "Cseh Anna", "Dudás Bence", "Erdős Dóra", "Fodor Gergő", "Gál Hanna", "Halmai Zsolt"];
List<string> monday =
    ["Cseh Anna", "Antal Lili", "Gál Hanna", "Bodó Máté", "Halmai Zsolt", "Cseh Anna", "Vendég Viktor"];
List<string> tuesday =
    ["Dudás Bence", "Antal Lili", "Erdős Dóra", "Halmai Zsolt", "Cseh Anna", "Gál Hanna "];

Console.WriteLine($"Hétfő: {monday.Count} aláírás, {monday.Distinct().Count()} név");
Console.WriteLine($"Hétfőn hiányzott: {string.Join(", ", group.Except(monday))}");
Console.WriteLine($"Kedden hiányzott: {string.Join(", ", group.Except(tuesday))}");

var bothDays = monday.Intersect(tuesday);
Console.WriteLine($"Mindkét nap jelen volt: {string.Join(", ", bothDays)}");

var missedSomething = group.Except(bothDays);
Console.WriteLine($"Legalább egyszer hiányzott: {string.Join(", ", missedSomething)}");

var neverCame = group.Except(monday.Union(tuesday));
Console.WriteLine($"Egyszer sem volt jelen: {string.Join(", ", neverCame)}");

var strangers = monday.Union(tuesday).Except(group);
Console.WriteLine($"Nem a csoport tagja: {string.Join(", ", strangers)}");
