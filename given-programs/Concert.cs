#nullable disable
class Concert
{
    public DateTime Day { get; set; }
    public TimeOnly Start { get; set; }
    public string Stage { get; set; }
    public string Performer { get; set; }
    public string Genre { get; set; }
    public string Country { get; set; }
    public int Minutes { get; set; }
    public int Audience { get; set; }

    public override string ToString() =>
        $"{Day:MM. dd.} {Start:HH\\:mm} {Performer} ({Genre}, {Country}), {Stage}, {Minutes} perc, {Audience:N0} néző";
}
