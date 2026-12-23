#nullable disable
// Kapott program a 23. fejezethez: jegypénztár.
List<Ticket> tickets =
[
    new("felnőtt", 1),
    new("diák", 1),
    new("csoportos", 12),
    new("diák", 2),
    new("csoportos", 25),
];

foreach (Ticket ticket in tickets)
{
    Console.WriteLine($"{ticket.Description()}: {ticket.Price()} Ft");
}
Console.WriteLine($"Összesen: {tickets.Sum(t => t.Price())} Ft, {tickets.Sum(t => t.Count)} fő");

class Ticket
{
    private const int FullPrice = 3200;

    public string Kind { get; }
    public int Count { get; }

    public Ticket(string kind, int count)
    {
        Kind = kind;
        Count = count;
    }

    public int Price()
    {
        if (Kind == "felnőtt")
        {
            return Count * FullPrice;
        }
        if (Kind == "diák")
        {
            return Count * FullPrice / 2;
        }
        if (Kind == "csoportos")
        {
            int free = Count / 10;
            return (Count - free) * FullPrice * 8 / 10;
        }
        return 0;
    }

    public string Description()
    {
        if (Kind == "felnőtt")
        {
            return $"{Count} teljes árú jegy";
        }
        if (Kind == "diák")
        {
            return $"{Count} diákjegy";
        }
        if (Kind == "csoportos")
        {
            return $"csoport, {Count} fő";
        }
        return "ismeretlen jegy";
    }
}
