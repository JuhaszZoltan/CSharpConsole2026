// Kapott program a 6. fejezethez: téli hőmérsékletek.
#nullable disable
int[] temperatures = [-3, -7, -1, -12, -5, -2, -8];

int sum = 0;
for (int i = 0; i < temperatures.Length; i++)
{
    sum += temperatures[i];
}
Console.WriteLine($"Átlag: {sum / temperatures.Length} °C");

int max = 0;
int maxDay = 0;
for (int i = 1; i < temperatures.Length; i++)
{
    if (temperatures[i] > max)
    {
        max = temperatures[i];
        maxDay = i;
    }
}
Console.WriteLine($"A legmelegebb nap: {maxDay + 1}. nap, {max} °C");

int day = 0;
while (temperatures[day] > -10)
{
    day++;
}
Console.WriteLine($"-10 °C alatt először: {day + 1}. nap");
