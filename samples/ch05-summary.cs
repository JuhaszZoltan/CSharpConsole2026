// Összefoglaló program az 5. fejezethez: saját metódusok.
// Dolgozatpontok feldolgozása: minden részfeladat külön metódus, a főprogram csak hívja őket.
// Van benne visszatérési érték, két érték egyszerre (tuple), megálló ciklusos keresés és void metódus.
#nullable disable
int[] scores = [12, 18, 7, 20];
Console.WriteLine($"Átlag: {Average(scores):F2}");       // hívás: név, zárójelben az argumentum
(int min, int max) = MinMax(scores);                     // két érték egyszerre
Console.WriteLine($"Legkisebb: {min}, legnagyobb: {max}");
int index = IndexOfFirstBelow(scores, 10);               // keresés: hol az első 10 pont alatti?
Console.WriteLine(index >= 0 ? $"Az első 10 pont alatti: a(z) {index + 1}. dolgozat" : "Nincs 10 pont alatti.");
AddBonus(scores, 2);                                     // a tömböt a metódus módosítja
Console.WriteLine($"Pótponttal: {string.Join(", ", scores)}");
if (IsPassed(scores[2]))
{
    WriteLineColored("A 3. dolgozat megfelelt.", ConsoleColor.Green);
}
else
{
    WriteLineColored("A 3. dolgozat nem felelt meg.", ConsoleColor.Red);
}

static double Average(int[] numbers)                     // visszatérési típus, név, paraméterek
{
    int sum = 0;
    foreach (int n in numbers)
    {
        sum += n;
    }
    return (double)sum / numbers.Length;                 // return: az eredmény
}

static (int Min, int Max) MinMax(int[] numbers)          // tuple: több visszatérési érték
{
    int min = numbers[0];
    int max = numbers[0];
    foreach (int n in numbers)
    {
        min = Math.Min(min, n);
        max = Math.Max(max, n);
    }
    return (min, max);
}

static int IndexOfFirstBelow(int[] numbers, int limit)   // a ciklus megáll a találatnál
{
    int i = 0;
    while (i < numbers.Length && numbers[i] >= limit)
    {
        i++;
    }
    return i < numbers.Length ? i : -1;                  // -1: nincs ilyen elem
}

static void AddBonus(int[] numbers, int bonus)           // void: nincs visszatérési érték
{
    for (int i = 0; i < numbers.Length; i++)
    {
        numbers[i] += bonus;
    }
}

static bool IsPassed(int score) => score >= 10;          // egysoros metódus

static void WriteLineColored(string text, ConsoleColor color)
{
    Console.ForegroundColor = color;
    Console.WriteLine(text);
    Console.ResetColor();
}

/*
A kimenete (az utolsó sor piros):

Átlag: 14,25
Legkisebb: 7, legnagyobb: 20
Az első 10 pont alatti: a(z) 3. dolgozat
Pótponttal: 14, 20, 9, 22
A 3. dolgozat nem felelt meg.
*/
