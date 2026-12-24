#nullable disable
// Kapott program a 21. fejezethez: iskolai könyvtár.
const int CurrentYear = 2026;
List<Book> books = [new("Egri csillagok", 2004, 520), new("Programozás lépésről lépésre", 2016, 310)];
List<Dvd> dvds = [new("Madarak nyomában", 2011, 52), new("A Balaton élővilága", 2016, 47)];

foreach (Book book in books)
{
    Console.WriteLine(book);
}
foreach (Dvd dvd in dvds)
{
    Console.WriteLine(dvd);
}
int old = books.Count(b => b.IsOld(CurrentYear)) + dvds.Count(d => d.IsOld(CurrentYear));
Console.WriteLine($"Selejtezhető (10 évnél régebbi): {old} tétel");

class Book
{
    public string Title { get; }
    public int Year { get; }
    public int Pages { get; }

    public Book(string title, int year, int pages)
    {
        Title = title;
        Year = year;
        Pages = pages;
    }

    public bool IsOld(int currentYear) => currentYear - Year > 10;

    public override string ToString() => $"{Title} ({Year}), {Pages} oldal";
}

class Dvd
{
    public string Title { get; }
    public int Year { get; }
    public int Minutes { get; }

    public Dvd(string title, int year, int minutes)
    {
        Title = title;
        Year = year;
        Minutes = minutes;
    }

    public bool IsOld(int currentYear) => currentYear - Year >= 10;

    public override string ToString() => $"{Title} ({Year}), {Minutes} perc";
}
