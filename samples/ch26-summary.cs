// Összefoglaló program a 26. fejezethez: adatbázis (SQLite).
// Italok táblája: létrehozás, beszúrás tranzakcióban, módosítás, egyetlen érték és több sor lekérdezése.
// A projekthez a Microsoft.Data.Sqlite NuGet-csomag kell (26.1). Az adatbázis a memóriában él, fájl nem marad utána.
#nullable disable
using Microsoft.Data.Sqlite;

using SqliteConnection connection = new("Data Source=:memory:");   // a memóriában: a program végén eltűnik
connection.Open();

using SqliteCommand create = connection.CreateCommand();
create.CommandText = "CREATE TABLE drinks (id INTEGER PRIMARY KEY, name TEXT NOT NULL, price INTEGER NOT NULL)";
create.ExecuteNonQuery();

string[] names = ["limonádé", "kakaó", "tea", "forró csoki"];
int[] prices = [890, 750, 590, 990];
using SqliteTransaction transaction = connection.BeginTransaction();    // a négy beszúrás: mind vagy egyik sem
for (int i = 0; i < names.Length; i++)
{
    using SqliteCommand insert = connection.CreateCommand();
    insert.CommandText = "INSERT INTO drinks (name, price) VALUES ($name, $price)";
    insert.Parameters.AddWithValue("$name", names[i]);                  // az érték paraméter, nem a szöveg része
    insert.Parameters.AddWithValue("$price", prices[i]);
    insert.ExecuteNonQuery();
}
transaction.Commit();

using SqliteCommand update = connection.CreateCommand();
update.CommandText = "UPDATE drinks SET price = price + 100 WHERE price < $limit";
update.Parameters.AddWithValue("$limit", 800);
Console.WriteLine($"Drágult: {update.ExecuteNonQuery()} ital");             // az érintett sorok száma

using SqliteCommand count = connection.CreateCommand();
count.CommandText = "SELECT COUNT(*) FROM drinks WHERE price >= $limit";
count.Parameters.AddWithValue("$limit", 800);
Console.WriteLine($"Legalább 800 Ft: {Convert.ToInt32(count.ExecuteScalar())} ital");    // egyetlen érték

using SqliteCommand select = connection.CreateCommand();
select.CommandText = "SELECT id, name, price FROM drinks ORDER BY price DESC, id";
using SqliteDataReader reader = select.ExecuteReader();
while (reader.Read())                                                       // soronként halad
{
    Console.WriteLine($"{reader.GetInt32(0)}. {reader.GetString(1),-12}{reader.GetInt32(2),5:N0} Ft");
}

/*
A kimenete:

Drágult: 2 ital
Legalább 800 Ft: 3 ital
4. forró csoki   990 Ft
1. limonádé      890 Ft
2. kakaó         850 Ft
3. tea           690 Ft
*/
