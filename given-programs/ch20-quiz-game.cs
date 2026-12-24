#nullable disable
// Kapott program a 20. fejezethez: kvízverseny.
Player first = new("Antal Lili");
Player second = new("Bodó Máté");

first.Answer(true);
first.Answer(true);
second.Answer(false);
second.Answer(true);

Console.WriteLine($"{first.Name}: {first.Points} pont");
Console.WriteLine($"{second.Name}: {second.Points} pont");
Console.WriteLine($"Játékosok száma: {second.PlayerCount}");

class Player
{
    private static string name;
    private static int points;
    private int playerCount;
    private int pointsPerAnswer = 10;

    public string Name => name;
    public int Points => points;
    public int PlayerCount => playerCount;

    public Player(string playerName)
    {
        name = playerName;
        playerCount++;
    }

    public void Answer(bool correct)
    {
        if (correct)
        {
            points += pointsPerAnswer;
        }
    }
}
