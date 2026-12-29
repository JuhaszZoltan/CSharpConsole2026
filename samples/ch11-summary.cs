// Összefoglaló program a 11. fejezethez: érték vagy hivatkozás.
// Felsorolás, rekord, osztály és struktúra: mikor egyenlő két változó, és mit másol az értékadás?
#nullable disable
// Felsorolás: a változó csak a felsorolt értékek egyikét veheti fel.
Level level = Level.Medium;
Console.WriteLine($"{level} {(int)level} {level > Level.Easy}");

// Rekord: adat szerint egyenlő, nem módosítható; a with másolatot készít.
Card first = new("tök", 7);
Card second = new("tök", 7);
Card third = first with { Rank = 8 };
Console.WriteLine($"{first == second} {first == third} {third}");

// Osztály: a változó hivatkozás; két külön objektum akkor sem egyenlő, ha az adataik egyformák.
Player anna = new() { Name = "Anna", Score = 10 };
Player same = anna;
Player other = new() { Name = "Anna", Score = 10 };
same.Score = 20;
Console.WriteLine($"{anna.Score} {anna == same} {anna == other}");

// Struktúra: a változó maga az érték; az értékadás másol.
Size small = new() { Width = 2, Height = 3 };
Size copy = small;
copy.Width = 9;
Console.WriteLine($"{small.Width} {copy.Width} {small.Equals(copy)}");

// A típusok a rövidség kedvéért itt egy fájlban állnak; a saját projektedben külön fájlba kerülnek.
enum Level { Easy, Medium, Hard }

record Card(string Suit, int Rank);

class Player
{
    public string Name { get; set; }
    public int Score { get; set; }
}

struct Size
{
    public int Width { get; set; }
    public int Height { get; set; }
}

/*
A kimenete:

Medium 1 True
True False Card { Suit = tök, Rank = 8 }
20 True False
2 9 False
*/
