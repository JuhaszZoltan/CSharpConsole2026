// Összefoglaló program a 21. fejezethez: öröklődés.
// Kerti növények: ősosztály, két szint mélységű leszármazás, base, protected, is és OfType.
#nullable disable
List<Plant> garden =
[
    new Tree("tölgy", 2012, 9.5),
    new FruitTree("almafa", 2019, 3.2, "alma"),
    new Flower("tulipán", 2026, "piros"),
    new FruitTree("meggyfa", 2024, 1.8, "meggy"),
];

foreach (Plant plant in garden)                                  // egy lista, többféle objektum
{
    Console.WriteLine(plant);
}
Console.WriteLine($"Fák: {garden.OfType<Tree>().Count()}");      // a gyümölcsfa is fa
foreach (Plant plant in garden)
{
    if (plant is FruitTree fruitTree && fruitTree.BearsFruitIn(2026))        // vizsgálat és átalakítás egyben
    {
        Console.WriteLine($"Idén terem: {fruitTree.Name} ({fruitTree.Fruit})");
    }
}

class Plant                                                      // ősosztály: ami minden növényben közös
{
    public string Name { get; }
    public int PlantedIn { get; }

    public Plant(string name, int plantedIn)
    {
        Name = name;
        PlantedIn = plantedIn;
    }

    protected int AgeIn(int year) => year - PlantedIn;           // csak a leszármazottak látják

    public override string ToString() => $"{Name} ({PlantedIn})";
}

class Tree : Plant                                               // leszármazott: a fa egyfajta növény
{
    public double HeightM { get; }

    public Tree(string name, int plantedIn, double heightM) : base(name, plantedIn)   // előbb az ős konstruktora
    {
        HeightM = heightM;
    }

    public override string ToString() => $"{base.ToString()}, {HeightM:F1} m";         // az ős szövege, kiegészítve
}

class FruitTree : Tree                                           // második szint: a gyümölcsfa egyfajta fa
{
    public string Fruit { get; }

    public FruitTree(string name, int plantedIn, double heightM, string fruit) : base(name, plantedIn, heightM)
    {
        Fruit = fruit;
    }

    public bool BearsFruitIn(int year) => AgeIn(year) >= 4;      // a Plant védett metódusát használja

    public override string ToString() => $"{base.ToString()}, termése: {Fruit}";
}

class Flower : Plant
{
    public string Colour { get; }

    public Flower(string name, int plantedIn, string colour) : base(name, plantedIn)
    {
        Colour = colour;
    }

    public override string ToString() => $"{base.ToString()}, {Colour}";
}

/*
A kimenete:

tölgy (2012), 9,5 m
almafa (2019), 3,2 m, termése: alma
tulipán (2026), piros
meggyfa (2024), 1,8 m, termése: meggy
Fák: 3
Idén terem: almafa (alma)
*/
