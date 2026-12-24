#nullable disable
// Kapott program a 11. fejezethez: az iskolai géptermek hibajegyeinek összesítése.
// Lefut, nem jelez hibát, mégis két számot rosszul ír ki.
List<Ticket> tickets =
[
    new(new Workstation("B12", 3), "nem kapcsol be a projektor", "nyitott"),
    new(new Workstation("A04", 1), "ragad a szóköz billentyű", "lezárt"),
    new(new Workstation("B12", 3), "recseg a hangszóró", "folyamatban"),
    new(new Workstation("C21", 7), "nem mozog az egér", "nyitott"),
    new(new Workstation("A04", 1), "villog a monitor", "Nyitott"),
    new(new Workstation("B12", 5), "hiányzik a tápkábel", "lezárt"),
    new(new Workstation("C21", 7), "két betű nem működik", "folyamatban"),
    new(new Workstation("B12", 3), "nincs hálózat", "nyitott")
];

int open = 0;
List<Workstation> machines = [];
foreach (Ticket ticket in tickets)
{
    if (ticket.Status == "nyitott")
    {
        open++;
    }
    if (!machines.Contains(ticket.Machine))
    {
        machines.Add(ticket.Machine);
    }
}
Console.WriteLine($"Hibajegyek: {tickets.Count}, ebből nyitott: {open}");
Console.WriteLine($"Érintett gépek: {machines.Count}");

class Workstation
{
    public string Room { get; }
    public int Number { get; }

    public Workstation(string room, int number)
    {
        Room = room;
        Number = number;
    }
}

class Ticket
{
    public Workstation Machine { get; }
    public string Problem { get; }
    public string Status { get; }

    public Ticket(Workstation machine, string problem, string status)
    {
        Machine = machine;
        Problem = problem;
        Status = status;
    }
}
