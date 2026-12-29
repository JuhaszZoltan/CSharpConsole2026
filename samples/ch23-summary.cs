// Összefoglaló program a 23. fejezethez: absztrakt osztály, polimorfizmus.
// Üzenetek költsége: a főprogram nem kérdezi meg, melyik fajta üzenettel dolgozik.
#nullable disable
List<Message> outbox =
[
    new Email("Holnap 8-kor találkozunk a főbejáratnál."),
    new Sms("Úton vagyok."),
    new Sms(new string('x', 200)),                       // 200 karakter: két SMS-nyi szöveg
    new Letter("Tisztelt Címzett! Értesítjük, hogy a rendelése megérkezett."),
];

foreach (Message message in outbox)
{
    Console.WriteLine(message);                          // az ős ToString metódusa, a leszármazott adataival
}
Console.WriteLine($"Összesen: {TotalCost(outbox)} Ft");

static int TotalCost(List<Message> messages)             // ős típusú paraméter: bármilyen üzenet jöhet
{
    return messages.Sum(m => m.Cost());
}

abstract class Message                                   // absztrakt: „üzenet” önmagában nincs
{
    public string Text { get; }

    protected Message(string text)                       // csak a leszármazottak hívják
    {
        Text = text;
    }

    public abstract string Channel { get; }              // nincs törzse: a leszármazott dolga
    public abstract int Cost();

    public override string ToString() => $"{Channel,-6} {Text.Length,3} karakter, {Cost(),3} Ft";
}

class Email : Message
{
    public Email(string text) : base(text)
    {
    }

    public override string Channel => "e-mail";
    public override int Cost() => 0;
}

class Sms : Message
{
    private const int PartLength = 160;
    private const int PartPrice = 25;

    public Sms(string text) : base(text)
    {
    }

    public override string Channel => "SMS";
    public override int Cost() => (Text.Length + PartLength - 1) / PartLength * PartPrice;
}

class Letter : Message
{
    public Letter(string text) : base(text)
    {
    }

    public override string Channel => "levél";
    public override int Cost() => 250;
}

/*
A kimenete:

e-mail  40 karakter,   0 Ft
SMS     12 karakter,  25 Ft
SMS    200 karakter,  50 Ft
levél   59 karakter, 250 Ft
Összesen: 325 Ft
*/
