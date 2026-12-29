// Összefoglaló program a 10. fejezethez: kivételkezelés.
// Műsorlista hibás sorokkal: a try egyetlen sort véd, ezért egy rossz sor után is megy tovább.
#nullable disable
string[] lines = ["Kék Bolygó;45", "Kavicsok;", "Zsebrádió", "Mira Holm;-5", "Borostyán;60"];

List<Show> shows = [];
int totalMinutes = 0;
for (int i = 0; i < lines.Length; i++)
{
    try                                                         // a try egyetlen sort véd
    {
        string[] parts = lines[i].Split(';');
        Show show = new(parts[0], int.Parse(parts[1]));         // itt háromféle kivétel keletkezhet
        shows.Add(show);                                        // hiba esetén ez a két sor kimarad
        totalMinutes += show.Minutes;
    }
    catch (FormatException ex)                                  // nem szám
    {
        Console.WriteLine($"{i + 1}. sor: {ex.Message}");
    }
    catch (IndexOutOfRangeException)                            // hiányzó mező
    {
        Console.WriteLine($"{i + 1}. sor: hiányzó mező");
    }
    catch (ArgumentException ex)                                // az osztály szabálya
    {
        Console.WriteLine($"{i + 1}. sor: szabálytalan adat ({ex.ParamName})");
    }
    finally                                                     // mindig lefut
    {
        Console.WriteLine($"   feldolgozva: {lines[i]}");
    }
}
Console.WriteLine($"{shows.Count} jó sor, összesen {totalMinutes} perc");

class Show             // a rövidség kedvéért itt egy fájlban; a saját projektedben külön fájlba kerül
{
    public string Performer { get; }
    public int Minutes { get; }

    public Show(string performer, int minutes)
    {
        if (minutes <= 0)                                       // a szabály az osztályban van
        {
            throw new ArgumentOutOfRangeException(nameof(minutes), minutes, "A műsoridő csak pozitív lehet.");
        }
        Performer = performer;
        Minutes = minutes;
    }
}

/*
A kimenete:

   feldolgozva: Kék Bolygó;45
2. sor: The input string '' was not in a correct format.
   feldolgozva: Kavicsok;
3. sor: hiányzó mező
   feldolgozva: Zsebrádió
4. sor: szabálytalan adat (minutes)
   feldolgozva: Mira Holm;-5
   feldolgozva: Borostyán;60
2 jó sor, összesen 105 perc
*/
