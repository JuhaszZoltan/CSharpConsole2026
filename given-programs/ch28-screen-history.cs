#nullable disable
// Kapott program a 28. fejezethez: előzmények.
// egy alkalmazás képernyői: a szöveg egy képernyő megnyitása, a "vissza" a visszalépés gombja
string[] actions =
[
    "Hírek", "Sport", "Tabella", "vissza", "Időjárás", "vissza", "vissza",
    "Menetrend", "Hírek", "vissza", "vissza", "vissza", "vissza",
];

List<string> history = [];                  // a korábbi képernyők
string current = "Kezdőlap";
Console.WriteLine($"{"Művelet",-10} {"Képernyő",-10} Előzmények");
foreach (string action in actions)
{
    if (action != "vissza")
    {
        history.Add(current);               // ahonnan elindulunk, az előzmény lesz
        current = action;
    }
    else if (history.Count > 0)
    {
        current = history[history.Count - 1];
        history.RemoveAt(history.Count - 1);
    }
    Console.WriteLine($"{action,-10} {current,-10} {string.Join(" | ", history)}");
}
Console.WriteLine($"A végén: {current}, az előzmények száma: {history.Count}.");
