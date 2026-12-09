#nullable disable
class Train
{
    public string Number { get; set; }
    public string Type { get; set; }
    public string Destination { get; set; }
    public TimeOnly Departure { get; set; }
    public int Platform { get; set; }
    public int Cars { get; set; }
    public int Passengers { get; set; }
    public int Price { get; set; }
    public int Delay { get; set; }

    public override string ToString() =>
        $"{Number} ({Type}) {Destination}, {Departure:HH\\:mm}, {Platform}. vágány, {Cars} kocsi, {Passengers} utas, késés: {Delay} perc";
}
