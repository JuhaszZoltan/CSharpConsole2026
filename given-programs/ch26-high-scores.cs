#nullable disable
// Kapott program a 26. fejezethez: pontszámtábla. A projekthez a Microsoft.Data.Sqlite NuGet-csomag kell (26.1).
using Microsoft.Data.Sqlite;

using SqliteConnection connection = new("Data Source=scores.db");
connection.Open();

using SqliteCommand create = connection.CreateCommand();
create.CommandText = @"
    CREATE TABLE IF NOT EXISTS scores (
        id INTEGER PRIMARY KEY,
        player TEXT NOT NULL,
        points INTEGER NOT NULL
    );";
create.ExecuteNonQuery();

Console.Write("Játékos neve (üres: vége): ");
string player = Console.ReadLine();
while (player != "")
{
    Console.Write("Pontszám: ");
    int points = int.Parse(Console.ReadLine());

    using SqliteCommand insert = connection.CreateCommand();
    insert.CommandText = "INSERT INTO scores (player, points) VALUES ('" + player + "', " + points + ")";
    insert.ExecuteNonQuery();

    Console.Write("Játékos neve (üres: vége): ");
    player = Console.ReadLine();
}

using SqliteCommand select = connection.CreateCommand();
select.CommandText = "SELECT * FROM scores ORDER BY points DESC";
using SqliteDataReader reader = select.ExecuteReader();
int place = 1;
while (reader.Read())
{
    Console.WriteLine($"{place,2}. {reader.GetString(1),-12}{reader.GetInt32(2),5}");
    place++;
}
