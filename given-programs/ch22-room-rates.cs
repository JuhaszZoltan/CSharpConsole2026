#nullable disable
// Kapott program a 22. fejezethez: szállásdíj.
const int Nights = 3;

List<Room> rooms =
[
    new Room("101", 2),
    new Suite("201", 2, true),
    new Suite("202", 4, false),
    new Dorm("005", 6),
];

foreach (Room room in rooms)
{
    Console.WriteLine($"{room}: {room.Price(Nights),8:N0} Ft");
}
Console.WriteLine($"Összesen {Nights} éjszakára: {rooms.Sum(r => r.Price(Nights)):N0} Ft");

class Room
{
    public string Number { get; }
    public int Beds { get; }

    public Room(string number, int beds)
    {
        Number = number;
        Beds = beds;
    }

    public virtual int NightlyRate() => 9_000 * Beds;

    public int Price(int nights) => nights >= 3 ? NightlyRate() * nights * 9 / 10 : NightlyRate() * nights;

    public override string ToString() => $"{Number}. szoba, {Beds} ágy";
}

class Suite : Room
{
    public bool HasBalcony { get; }

    public Suite(string number, int beds, bool hasBalcony) : base(number, beds)
    {
        HasBalcony = hasBalcony;
    }

    public override int NightlyRate() => 9_000 * Beds + 5_000 + (HasBalcony ? 3_000 : 0);
}

class Dorm : Room
{
    public Dorm(string number, int beds) : base(number, beds)
    {
    }

    public int NightlyRate() => 4_000 * Beds;
}
