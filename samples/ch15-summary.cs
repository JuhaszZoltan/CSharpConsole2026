// Összefoglaló program a 15. fejezethez: LINQ, halmazműveletek.
// Szakkörök névsorai: metszet, unió, különbség; ugyanez kulcs szerint; párosítás a Zip metódussal.
// Az első fele a 7.2 feladat két névsorával dolgozik.
#nullable disable
List<string> robotics = ["Anna", "Bence", "Csilla", "Dani", "Emese", "Feri", "Gréta"];
List<string> chess = ["Bence", "Hanna", "Dani", "Imre", "Gréta", "Janka"];

var both = robotics.Intersect(chess);                                        // metszet
Console.WriteLine($"Mindkettőre jár ({both.Count()}): {string.Join(", ", both)}");

var any = robotics.Union(chess);                                             // unió
Console.WriteLine($"Legalább az egyikre jár ({any.Count()}): {string.Join(", ", any)}");

var onlyRobotics = robotics.Except(chess);                                   // különbség
var onlyChess = chess.Except(robotics);                                      // a sorrend számít
Console.WriteLine($"Csak robotikára jár ({onlyRobotics.Count()}): {string.Join(", ", onlyRobotics)}");
Console.WriteLine($"Csak sakkra jár ({onlyChess.Count()}): {string.Join(", ", onlyChess)}");

var exactlyOne = onlyRobotics.Union(onlyChess);                              // szimmetrikus különbség
Console.WriteLine($"Pontosan az egyikre jár ({exactlyOne.Count()}): {string.Join(", ", exactlyOne)}");

Console.WriteLine($"Jelentkezések: {robotics.Concat(chess).Count()}");       // összefűzés: ismétlődésekkel

List<Member> members = [new("Anna", "9.a"), new("Bence", "9.b"), new("Csilla", "9.a"), new("Dani", "10.a")];
var onePerClass = members.DistinctBy(m => m.Class);                          // kulcsonként az első
Console.WriteLine($"Osztályonként egy: {string.Join(", ", onePerClass.Select(m => m.Name))}");

var notInChess = members.ExceptBy(chess, m => m.Name);                       // különbség kulcs szerint
Console.WriteLine($"Nem sakkozik: {string.Join(", ", notInChess.Select(m => $"{m.Name} ({m.Class})"))}");

Console.WriteLine(members.Contains(new Member("Dani", "10.a")));             // rekord: adat szerint egyenlő

string[] clubs = ["robotika", "sakk", "rajz"];
string[] days = ["hétfő", "szerda"];
var timetable = clubs.Zip(days, (club, day) => $"{club}: {day}");            // párosítás: a rövidebb dönt
Console.WriteLine(string.Join("; ", timetable));

record Member(string Name, string Class);        // a rövidség kedvéért itt egy fájlban

/*
A kimenete:

Mindkettőre jár (3): Bence, Dani, Gréta
Legalább az egyikre jár (10): Anna, Bence, Csilla, Dani, Emese, Feri, Gréta, Hanna, Imre, Janka
Csak robotikára jár (4): Anna, Csilla, Emese, Feri
Csak sakkra jár (3): Hanna, Imre, Janka
Pontosan az egyikre jár (7): Anna, Csilla, Emese, Feri, Hanna, Imre, Janka
Jelentkezések: 13
Osztályonként egy: Anna, Bence, Dani
Nem sakkozik: Anna (9.a), Csilla (9.a)
True
robotika: hétfő; sakk: szerda
*/
