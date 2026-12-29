// Összefoglaló program a 7. fejezethez: összetett programozási tételek.
// Szétválogatás, metszet, összefuttatás, minimumkiválasztásos rendezés,
// a végén egy keresés ugróutasítással (7.7).
#nullable disable
int[] morning = [3, 8, 12, 15];                          // két rendezett sorozat
int[] evening = [5, 8, 20];

List<int> even = [];                                     // szétválogatás: egy listából kettő
List<int> odd = [];
foreach (int number in morning)
{
    if (number % 2 == 0)
    {
        even.Add(number);
    }
    else
    {
        odd.Add(number);
    }
}
Console.WriteLine($"Párosak: {string.Join(" ", even)}; páratlanok: {string.Join(" ", odd)}");

List<int> common = [];                                   // metszet: mindkettőben benne van
List<int> eveningList = [.. evening];
foreach (int number in morning)
{
    if (eveningList.Contains(number))
    {
        common.Add(number);
    }
}
Console.WriteLine($"Közös: {string.Join(" ", common)}");

List<int> merged = [];                                   // összefuttatás: két index
int i = 0;
int j = 0;
while (i < morning.Length && j < evening.Length)
{
    if (morning[i] <= evening[j])
    {
        merged.Add(morning[i]);
        i++;
    }
    else
    {
        merged.Add(evening[j]);
        j++;
    }
}
while (i < morning.Length)                               // a maradék
{
    merged.Add(morning[i]);
    i++;
}
while (j < evening.Length)
{
    merged.Add(evening[j]);
    j++;
}
Console.WriteLine($"Összefuttatva: {string.Join(" ", merged)}");

int[] numbers = [9, 4, 7, 1];                            // minimumkiválasztásos rendezés
for (int start = 0; start < numbers.Length - 1; start++)
{
    int minIndex = start;
    for (int k = start + 1; k < numbers.Length; k++)
    {
        if (numbers[k] < numbers[minIndex])
        {
            minIndex = k;
        }
    }
    (numbers[start], numbers[minIndex]) = (numbers[minIndex], numbers[start]);
}
Console.WriteLine($"Rendezve: {string.Join(" ", numbers)}");

int firstBig = -1;                                       // keresés ugróutasítással (7.7)
foreach (int number in merged)
{
    if (number > 10)
    {
        firstBig = number;
        break;
    }
}
Console.WriteLine($"Az első 10-nél nagyobb: {firstBig}");

/*
A kimenete:

Párosak: 8 12; páratlanok: 3 15
Közös: 8
Összefuttatva: 3 5 8 8 12 15 20
Rendezve: 1 4 7 9
Az első 10-nél nagyobb: 12
*/
