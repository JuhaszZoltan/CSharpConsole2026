// Összefoglaló program a 18. fejezethez: egységbe zárás.
// Törzsvásárlói kártya: az objektum maga vigyáz az adataira, a rossz kérésre nem változik.
#nullable disable
LoyaltyCard first = new("Fehér Zalán");
LoyaltyCard second = new("Cseh Anna");

Console.WriteLine(first.Collect(4_990) ? "Pont jóváírva." : "Hibás összeg.");
Console.WriteLine(first.Collect(-500) ? "Pont jóváírva." : "Hibás összeg.");
second.Collect(12_000);
Console.WriteLine(second.Redeem(200) ? "Beváltva." : "Nincs elég pont.");
Console.WriteLine(second.Redeem(100) ? "Beváltva." : "Nincs elég pont.");

first.Email = "zalan@example.com";                       // a set ellenőriz, és beírja
try
{
    second.Email = "nincs benne kukac";                  // a set kivételt dob, az adat nem változik
}
catch (ArgumentException)
{
    Console.WriteLine("Hibás e-mail-cím.");
}

Console.WriteLine(first);                                // a felülírt ToString
Console.WriteLine(second);
Console.WriteLine($"Több pontja van: {(first.HasMoreThan(second) ? first.Owner : second.Owner)}");

class LoyaltyCard          // a rövidség kedvéért itt egy fájlban
{
    private const int ForintPerPoint = 100;              // szabály: névvel ellátott állandó
    private string email = "";                           // privát mező: csak az osztály éri el

    public string Owner { get; }                         // csak olvasható: a konstruktor állítja be
    public int Points { get; private set; }              // kívülről olvasható, csak belülről írható
    public bool HasEmail => Email != "";                 // számított: nincs tárolva

    public string Email                                  // tulajdonság ellenőrzéssel
    {
        get => email;
        set
        {
            if (!value.Contains('@'))
            {
                throw new ArgumentException("Az e-mail-címben legyen @ jel.", nameof(value));
            }
            email = value;
        }
    }

    public LoyaltyCard(string owner)
    {
        Owner = owner;
    }

    public bool Collect(int amount)
    {
        bool valid = amount > 0;
        if (valid)
        {
            Points += amount / ForintPerPoint;
        }
        return valid;                                    // rossz kérésre az objektum nem változik
    }

    public bool Redeem(int points)
    {
        bool valid = points > 0 && points <= Points;
        if (valid)
        {
            Points -= points;
        }
        return valid;
    }

    public bool HasMoreThan(LoyaltyCard other) => Points > other.Points;

    public override string ToString() => $"{Owner}: {Points} pont{(HasEmail ? ", " + Email : "")}";
}

/*
A kimenete:

Pont jóváírva.
Hibás összeg.
Nincs elég pont.
Beváltva.
Hibás e-mail-cím.
Fehér Zalán: 49 pont, zalan@example.com
Cseh Anna: 20 pont
Több pontja van: Fehér Zalán
*/
