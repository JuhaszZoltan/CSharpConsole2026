// Összefoglaló program a 8. fejezethez: saját osztály.
// Kisállatok: osztály konstruktorral, metódussal és ToString metódussal, tételek objektumlistán,
// és két változó, amely ugyanarra az objektumra mutat.
#nullable disable
List<Pet> pets =
[
    new Pet("Bodri", 3),                               // példányosítás
    new Pet("Cirmi", 1),
    new Pet("Morzsa", 7),
];

Pet oldest = pets[0];                                  // szélsőérték objektumlistán
int young = 0;
foreach (Pet pet in pets)
{
    if (pet.Age > oldest.Age)
    {
        oldest = pet;
    }
    if (pet.IsYoung())
    {
        young++;
    }
}
Console.WriteLine($"Legidősebb: {oldest}");            // ToString hívódik
Console.WriteLine($"Fiatal: {young}");

Pet same = pets[1];                                    // referencia: ugyanaz az objektum
same.Age++;
Console.WriteLine($"{pets[1].Name} most {pets[1].Age} éves");

// A saját projektedben az osztály külön fájlba kerül (Pet.cs); itt azért áll a végén, hogy a minta egy fájl legyen.
class Pet                                              // osztály: saját típus
{
    public string Name { get; }                        // csak olvasható tulajdonság
    public int Age { get; set; }                       // átírható tulajdonság

    public Pet(string name, int age)                   // konstruktor
    {
        Name = name;
        Age = age;
    }

    /// <summary>Kétévesnél fiatalabb-e az állat.</summary>
    public bool IsYoung() => Age < 2;                  // metódus az osztályban

    public override string ToString() => $"{Name} ({Age} éves)";   // szöveges alak
}

/*
A kimenete:

Legidősebb: Morzsa (7 éves)
Fiatal: 1
Cirmi most 2 éves
*/
