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

    public int Price() => Kind switch
    {
        "felnőtt" => Count * FullPrice,
        "diák" => Count * FullPrice / 2,
        "csoportos" => (Count - Count / 10) * FullPrice * 8 / 10,
        _ => 0,
    };

    public string Description() => Kind switch
    {
        "felnőtt" => $"{Count} teljes árú jegy",
        "diák" => $"{Count} diákjegy",
        "csoportos" => $"csoport, {Count} fő",
        _ => "ismeretlen jegy",
    };
}
