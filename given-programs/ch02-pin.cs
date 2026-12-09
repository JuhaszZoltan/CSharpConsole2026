// Kapott program a 2. fejezethez: a telefon PIN-kódjának bekérése.
#nullable disable
const string Pin = "4321";
const int MaxTries = 3;

int tries = 0;
bool unlocked = false;
while (tries <= MaxTries && !unlocked)
{
    Console.Write("PIN: ");
    string input = Console.ReadLine();
    tries++;
    if (input == Pin)
    {
        unlocked = true;
    }
    else
    {
        Console.WriteLine($"Hibás PIN. Még {MaxTries - tries} próbálkozás.");
    }
}

if (unlocked)
{
    Console.WriteLine("A telefon feloldva.");
}
else
{
    Console.WriteLine("Hibás PIN-kód, csak a 112 hívható!");
}
