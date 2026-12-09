// Kapott program a 7. fejezethez: bevásárlókosár.
// Az osztály itt a Program.cs végén áll, hogy egy fájlban legyen; a saját programodban tedd külön fájlba.
#nullable disable
List<CartItem> cart = [];
cart.Add(new CartItem { Name = "tej", Price = 459, Quantity = 2 });
CartItem bread = new() { Name = "kenyér", Price = 899, Quantity = 1 };
cart.Add(bread);
cart.Add(bread);
bread.Quantity = 2;

int total = 0;
foreach (CartItem item in cart)
{
    total += item.Price;
}
Console.WriteLine($"Tételek: {cart.Count}, fizetendő: {total} Ft");
Console.WriteLine($"Első tétel: {cart[0]}");
foreach (CartItem item in cart)
{
    Console.WriteLine($"{item.Name}: {item.Quantity} db");
}

class CartItem
{
    public string Name { get; set; }
    public int Price { get; set; }
    public int Quantity { get; set; }
}
