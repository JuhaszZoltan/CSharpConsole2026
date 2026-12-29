// Összefoglaló program a 19. fejezethez: több konstruktor, saját lista.
// Két busz utasai: rövidebb és hosszabb konstruktor, a lista a buszé, kifelé csak másolat megy.
#nullable disable
Bus first = new("1. busz", 3);
Bus second = new("2. busz");                             // a rövidebb konstruktor: 4 ülés

string[] names = ["Antal Lili", "Bodó Máté", "Cseh Anna", "Bodó Máté", "Dudás Bence", "Erdős Dóra"];
foreach (string name in names)
{
    Bus bus = first;
    BoardResult result = first.Board(name);
    if (result == BoardResult.Full)                      // ha az első megtelt, a második következik
    {
        bus = second;
        result = second.Board(name);
    }
    Console.WriteLine($"{name}: {bus.Name}, {Describe(result)}");
}

List<string> copy = first.Passengers;                    // másolat: a busz listája nem ez
copy.Add("potyautas");
Console.WriteLine($"{first.Name}: {first.Passengers.Count} utas, szabad hely: {first.FreeSeats}");
Console.WriteLine(first);
Console.WriteLine(second);

try
{
    Bus wrong = new("3. busz", 0);
}
catch (ArgumentOutOfRangeException ex)
{
    Console.WriteLine($"Hibás adat: {ex.ParamName}");
}

static string Describe(BoardResult result) => result switch
{
    BoardResult.Boarded => "felszállt",
    BoardResult.AlreadyOnBoard => "már a buszon ül",
    _ => "nem fért fel",
};

enum BoardResult                                         // a rövidség kedvéért itt egy fájlban
{
    Boarded,
    AlreadyOnBoard,
    Full,
}

class Bus
{
    public const int DefaultSeats = 4;

    private readonly List<string> passengers = [];       // a lista a buszé, kívülről nem látszik

    public string Name { get; }
    public int Seats { get; }

    public int FreeSeats => Seats - passengers.Count;
    public List<string> Passengers => passengers.ToList();           // kifelé csak másolat megy

    public Bus(string name, int seats)                   // minden ellenőrzés itt van
    {
        if (seats <= 0)
        {
            throw new ArgumentOutOfRangeException(nameof(seats), seats, "Az ülések száma csak pozitív lehet.");
        }
        Name = name;
        Seats = seats;
    }

    public Bus(string name) : this(name, DefaultSeats)   // a rövidebb a hosszabbra épít
    {
    }

    public BoardResult Board(string passenger)
    {
        BoardResult result;
        if (passengers.Contains(passenger))
        {
            result = BoardResult.AlreadyOnBoard;
        }
        else if (FreeSeats == 0)
        {
            result = BoardResult.Full;
        }
        else
        {
            passengers.Add(passenger);
            result = BoardResult.Boarded;
        }
        return result;
    }

    public override string ToString() => $"{Name} ({passengers.Count}/{Seats}): {string.Join(", ", passengers)}";
}

/*
A kimenete:

Antal Lili: 1. busz, felszállt
Bodó Máté: 1. busz, felszállt
Cseh Anna: 1. busz, felszállt
Bodó Máté: 1. busz, már a buszon ül
Dudás Bence: 2. busz, felszállt
Erdős Dóra: 2. busz, felszállt
1. busz: 3 utas, szabad hely: 0
1. busz (3/3): Antal Lili, Bodó Máté, Cseh Anna
2. busz (2/4): Dudás Bence, Erdős Dóra
Hibás adat: seats
*/
