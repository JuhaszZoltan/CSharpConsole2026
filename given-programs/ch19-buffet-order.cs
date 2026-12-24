#nullable disable
// Kapott program a 19. fejezethez: büférendelés.
Order first = new("Antal Lili");
first.Items.Add(new OrderItem("szendvics", 650, 2));
first.Items.Add(new OrderItem("tea", 300, 1));
Console.WriteLine($"{first.Customer}: {first.Total()} Ft");

Order second = new("", 150);
second.Items.Add(new OrderItem("pizzaszelet", 890, 2));
Console.WriteLine($"{second.Customer}: {second.Total()} Ft");

Order third = new("Cseh Anna", 10);
third.Items.Add(new OrderItem("kakaós csiga", 420, -3));
third.Items.Add(new OrderItem("üdítő", 450, 1));
Console.WriteLine($"{third.Customer}: {third.Total()} Ft");

first.Items.Clear();
Console.WriteLine($"{first.Customer}: {first.Total()} Ft");

record OrderItem(string Name, int UnitPrice, int Quantity);

class Order
{
    public string Customer;
    public int DiscountPercent;
    public List<OrderItem> Items = [];

    public Order(string customer)
    {
        if (string.IsNullOrWhiteSpace(customer))
        {
            throw new ArgumentException("A megrendelő neve nem lehet üres.", nameof(customer));
        }
        Customer = customer;
        DiscountPercent = 0;
    }

    public Order(string customer, int discountPercent)
    {
        Customer = customer;
        DiscountPercent = discountPercent;
    }

    public int Total()
    {
        int sum = 0;
        foreach (OrderItem item in Items)
        {
            sum += item.UnitPrice * item.Quantity;
        }
        return sum - sum * DiscountPercent / 100;
    }
}
