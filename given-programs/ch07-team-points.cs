// Kapott program a 7. fejezethez: két csapat pontjai.
#nullable disable
int[] teamA = [12, 15, 15, 21, 30];
int[] teamB = [9, 15, 18, 22, 27, 35];

List<int> merged = [];
int i = 0;
int j = 0;
while (true)
{
    if (i == teamA.Length || j == teamB.Length)
    {
        break;
    }
    if (teamA[i] < teamB[j])
    {
        merged.Add(teamA[i]);
        i++;
        continue;
    }
    merged.Add(teamB[j]);
    j++;
}
Console.WriteLine($"Összefuttatva ({merged.Count} db): {string.Join(" ", merged)}");

List<int> common = [];
foreach (int a in teamA)
{
    foreach (int b in teamB)
    {
        if (a == b)
        {
            common.Add(a);
            break;
        }
    }
}
Console.WriteLine($"Közös pontszámok: {string.Join(" ", common)}");
