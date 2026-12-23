// Kapott program az 5. fejezethez: dolgozatpontok.
#nullable disable
int[] points = [12, 18, 7, 20, 15];

AddBonus(points[2]);
Console.WriteLine($"A 3. dolgozat a pótpontokkal: {points[2]} pont");
Console.WriteLine($"Átlag: {Average(points)} pont");
for (int i = 0; i < points.Length; i++)
{
    Console.WriteLine($"{i + 1}. dolgozat: {points[i]} pont, {Grade(points[i])}");
}

static void AddBonus(int score)
{
    score += 2;
}

static double Average(int[] numbers)
{
    int sum = 0;
    foreach (int n in numbers)
    {
        sum += n;
    }
    return sum / numbers.Length;
}

static string Grade(int score)
{
    string grade;
    if (score >= 18)
    {
        grade = "jeles";
    }
    else if (score >= 15)
    {
        grade = "jó";
    }
    else if (score >= 12)
    {
        grade = "közepes";
    }
    else if (score >= 9)
    {
        grade = "elégséges";
    }
    else
    {
        grade = "elégtelen";
    }
    return grade;
}
