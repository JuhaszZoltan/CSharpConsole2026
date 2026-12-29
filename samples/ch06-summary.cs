// Összefoglaló program a 6. fejezethez: egyszerű programozási tételek.
// Dolgozatpontok: összegzés, megszámlálás, szélsőérték, eldöntés, keresés, kiválogatás,
// rendezés és gyakoriság szótárral. Nézd meg, melyik ciklus megy végig, és melyik áll meg előbb.
#nullable disable
int[] points = [12, 18, 7, 20, 15, 9];

int sum = 0;                                    // összegzés: 0-ról indul
int passed = 0;                                 // megszámlálás: 0-ról indul
int maxIndex = 0;                               // szélsőérték: az első elem
foreach (int p in points)
{
    sum += p;
    if (p >= 10)
    {
        passed++;
    }
}
for (int i = 1; i < points.Length; i++)
{
    if (points[i] > points[maxIndex])
    {
        maxIndex = i;
    }
}
Console.WriteLine($"Összeg: {sum}, megfelelt: {passed}, legjobb: {points[maxIndex]} ({maxIndex + 1}. dolgozat)");

int full = 0;                                   // eldöntés: megáll az első 20 pontosnál vagy a végén
while (full < points.Length && points[full] != 20)
{
    full++;
}
bool hasFull = full < points.Length;            // a vége előtt állt meg?
int firstFail = 0;                              // keresés: megáll az első 10 pont alattinál vagy a végén
while (firstFail < points.Length && points[firstFail] >= 10)
{
    firstFail++;
}
Console.WriteLine($"Van teljes pontszám: {hasFull}; első bukás: {(firstFail == points.Length ? "nincs" : firstFail + 1 + ". dolgozat")}");

List<int> good = [];                            // kiválogatás: üres lista
foreach (int p in points)
{
    if (p >= 15)
    {
        good.Add(p);
    }
}
good.Sort();                                    // rendezés
Console.WriteLine($"Legalább 15 pont, növekvő sorrendben: {string.Join(", ", good)}");

string[] groups = ["A", "B", "A", "C", "A", "B"];
Dictionary<string, int> headcount = [];         // gyakoriság szótárral: kulcs a csoport, érték a létszám
foreach (string g in groups)
{
    if (headcount.ContainsKey(g))
    {
        headcount[g]++;                         // volt már ilyen kulcs
    }
    else
    {
        headcount[g] = 1;                       // új kulcs
    }
}
Console.WriteLine($"Csoportok: {headcount.Count}, az A csoport létszáma: {headcount["A"]}");

/*
A kimenete:

Összeg: 81, megfelelt: 4, legjobb: 20 (4. dolgozat)
Van teljes pontszám: True; első bukás: 3. dolgozat
Legalább 15 pont, növekvő sorrendben: 15, 18, 20
Csoportok: 3, az A csoport létszáma: 3
*/
