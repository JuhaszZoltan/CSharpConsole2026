// Összefoglaló program a 25. fejezethez: tesztelhető kód.
// Jegyrendelés: az értelmezés, a számolás és a kiírás külön helyen áll, ezért a számolás tesztelhető.
// Tesztkeretrendszer helyett itt egy saját Check metódus hasonlítja össze a két értéket.
#nullable disable
Order order = OrderParser.FromLine("Kék Bolygó;3;2500");            // a sor alakját csak az értelmező ismeri
Console.WriteLine($"{order.Show}: {Pricing.Total(order):N0} Ft");   // a számolás nem ír ki: a főprogram ír

Check("3 jegy", 7_500, Pricing.Total(order));                       // kézi teszt: elvárt és tényleges érték
Check("4 jegy: még nincs kedvezmény", 10_000, Pricing.Total(new Order("x", 4, 2_500)));
Check("5 jegy: 10% kedvezmény", 11_250, Pricing.Total(new Order("x", 5, 2_500)));

static void Check(string name, int expected, int actual)
{
    string result = expected == actual ? "rendben" : $"HIBA: elvárt {expected}, tényleges {actual}";
    Console.WriteLine($"{name,-30}{result}");
}

class Order                                         // csak azt tudja, mi egy rendelés
{
    public string Show { get; }
    public int Tickets { get; }
    public int UnitPrice { get; }

    public Order(string show, int tickets, int unitPrice)
    {
        Show = show;
        Tickets = tickets;
        UnitPrice = unitPrice;
    }
}

static class OrderParser                            // a fájl formája külön osztályban
{
    public static Order FromLine(string line)
    {
        string[] parts = line.Split(';');
        return new Order(parts[0], int.Parse(parts[1]), int.Parse(parts[2]));
    }
}

static class Pricing                                // tesztelhető: paramétert kap, eredményt ad vissza
{
    public const int GroupSize = 5;

    public static int Total(Order order)
    {
        int full = order.Tickets * order.UnitPrice;
        return order.Tickets >= GroupSize ? full * 90 / 100 : full;
    }
}

/*
A kimenete:

Kék Bolygó: 7 500 Ft
3 jegy                        rendben
4 jegy: még nincs kedvezmény  rendben
5 jegy: 10% kedvezmény        rendben
*/
