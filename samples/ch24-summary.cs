// Összefoglaló program a 24. fejezethez: interfész.
// Médiatár: rendezhető műsorok (IComparable) és letölthető tételek (saját interfész) közös listában.
#nullable disable
List<Media> shelf = [new Film("A nagy út", 112), new Podcast("Kódbeszéd", 45, 38), new Film("Rövid nyár", 87)];
shelf.Sort();                                            // a Media.CompareTo szerint: hossz
foreach (Media media in shelf)
{
    Console.WriteLine(media);
}

List<IDownloadable> downloads = shelf.OfType<IDownloadable>().ToList();
downloads.Add(new Game("Toronyépítő", 950));             // nem műsor, mégis letölthető
Console.WriteLine($"Letölthető: {downloads.Count} db, összesen {TotalSize(downloads)} MB");
Console.WriteLine($"A leghosszabb műsor: {shelf.Max().Title}");

static int TotalSize(List<IDownloadable> items)          // interfész típusú paraméter
{
    return items.Sum(i => i.SizeMb);
}

interface IDownloadable                                  // szerződés: mit tud, aki megvalósítja
{
    int SizeMb { get; }
}

abstract class Media : IComparable<Media>                // az ős vállalja a rendezhetőséget
{
    public string Title { get; }
    public int Minutes { get; }

    protected Media(string title, int minutes)
    {
        Title = title;
        Minutes = minutes;
    }

    public abstract string Kind { get; }
    public int CompareTo(Media other) => Minutes.CompareTo(other.Minutes);
    public override string ToString() => $"{Kind,-8} {Title,-12} {Minutes,3} perc";
}

class Film : Media
{
    public Film(string title, int minutes) : base(title, minutes)
    {
    }

    public override string Kind => "film";
}

class Podcast : Media, IDownloadable                     // egy ős, mellette interfész
{
    public int SizeMb { get; }

    public Podcast(string title, int minutes, int sizeMb) : base(title, minutes)
    {
        SizeMb = sizeMb;
    }

    public override string Kind => "podcast";
}

class Game : IDownloadable                               // ős nélkül is megvalósítható
{
    public string Title { get; }
    public int SizeMb { get; }

    public Game(string title, int sizeMb)
    {
        Title = title;
        SizeMb = sizeMb;
    }
}

/*
A kimenete:

podcast  Kódbeszéd     45 perc
film     Rövid nyár    87 perc
film     A nagy út    112 perc
Letölthető: 2 db, összesen 988 MB
A leghosszabb műsor: A nagy út
*/
