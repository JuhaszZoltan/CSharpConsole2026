#nullable disable
// Kapott program a 24. fejezethez: okosotthon.
List<Lamp> lamps = [new("nappali", 9), new("konyha", 12), new("előszoba", 6)];
List<Heater> heaters = [new("fürdő", 1200), new("háló", 800)];
lamps[1].SwitchOff();

foreach (Lamp lamp in lamps.Where(l => l.IsOn))
{
    Console.WriteLine($"{lamp.Room} lámpa: {lamp.Watts} W");
}
foreach (Heater heater in heaters.Where(h => h.Active))
{
    Console.WriteLine($"{heater.Place} fűtés: {heater.Power} W");
}
int total = lamps.Where(l => l.IsOn).Sum(l => l.Watts) + heaters.Where(h => h.Active).Sum(h => h.Power);
Console.WriteLine($"Pillanatnyi fogyasztás: {total} W");

foreach (Lamp lamp in lamps)                             // éjszakai mód: minden kikapcsol
{
    lamp.SwitchOff();
}
foreach (Heater heater in heaters)
{
    heater.Stop();
}
int stillOn = lamps.Count(l => l.IsOn) + heaters.Count(h => h.Active);
Console.WriteLine($"Éjszakai mód: {stillOn} eszköz maradt bekapcsolva.");

class Lamp
{
    public string Room { get; }
    public int Watts { get; }
    public bool IsOn { get; private set; } = true;

    public Lamp(string room, int watts)
    {
        Room = room;
        Watts = watts;
    }

    public void SwitchOff() => IsOn = false;
}

class Heater
{
    public string Place { get; }
    public int Power { get; }
    public bool Active { get; private set; } = true;

    public Heater(string place, int power)
    {
        Place = place;
        Power = power;
    }

    public void Stop() => Active = false;
}
