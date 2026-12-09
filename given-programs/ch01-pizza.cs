// Kapott program az 1. fejezethez: pizzarendelés az osztálybulira.
#nullable disable
const int SlicesPerPizza = 8;
const decimal PizzaPrice = 4290m;
const decimal DeliveryFee = 990m;

Console.Write("Hányan lesztek? ");
int people = int.Parse(Console.ReadLine());
Console.Write("Hány szeletet eszik egy ember? ");
int slicesEach = int.Parse(Console.ReadLine());

int slices = people * slicesEach;
int pizzas = slices / SlicesPerPizza;
decimal total = pizzas * PizzaPrice + DeliveryFee;

Console.WriteLine($"Szelet összesen: {slices}");
Console.WriteLine($"Pizza: {pizzas} db");
Console.WriteLine($"Fizetendő: {total} Ft");
Console.WriteLine($"Fejenként: {total / people} Ft");
