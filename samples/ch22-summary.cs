// Összefoglaló program a 22. fejezethez: felülírás (virtual, override).
// Bankszámlák: ugyanaz a Withdraw hívás számlánként mást csinál; az Equals és a GetHashCode együtt.
#nullable disable
List<Account> accounts =
[
    new Account("HU-1001", 50_000),
    new FeeAccount("HU-1002", 50_000),
    new LockedAccount("HU-1003", 50_000),
];

Bank bank = new();
foreach (Account account in accounts)
{
    bool success = account.Withdraw(20_000);             // a tényleges típus Withdraw metódusa fut le
    Console.WriteLine($"{account} | kivét sikerült: {success}");
    bank.Open(account);
}
bool opened = bank.Open(new Account("HU-1002", 0));      // másik objektum, de ugyanaz a számlaszám
Console.WriteLine($"Ugyanazzal a számmal: {opened} | számlák: {bank.Count} | összesen: {bank.Total:N0} Ft");

class Account
{
    public string Number { get; }
    public int Balance { get; private set; }

    public Account(string number, int balance)
    {
        Number = number;
        Balance = balance;
    }

    public virtual bool Withdraw(int amount)              // virtual: a leszármazott felülírhatja
    {
        bool enough = amount > 0 && amount <= Balance;
        if (enough)
        {
            Balance -= amount;
        }
        return enough;
    }

    public override bool Equals(object obj) => obj is Account other && Number == other.Number;

    public override int GetHashCode() => Number.GetHashCode();     // az Equals párja, mindig együtt

    public override string ToString() => $"{Number}: {Balance,7:N0} Ft";
}

class FeeAccount : Account                                // díjas számla: minden kivétnek díja van
{
    private const int Fee = 500;

    public FeeAccount(string number, int balance) : base(number, balance)
    {
    }

    public override bool Withdraw(int amount) => amount > 0 && base.Withdraw(amount + Fee);     // kiegészíti

    public override string ToString() => $"{base.ToString()} (díjas)";
}

class LockedAccount : Account                             // zárolt számla: nem lehet róla pénzt kivenni
{
    public LockedAccount(string number, int balance) : base(number, balance)
    {
    }

    public override bool Withdraw(int amount) => false;   // teljesen lecseréli az ősét
}

class Bank                                                // a banknak VANNAK számlái (tartalmazás)
{
    private readonly List<Account> accounts = [];

    public int Count => accounts.Count;
    public int Total => accounts.Sum(a => a.Balance);

    public bool Open(Account account)
    {
        bool isNew = !accounts.Contains(account);         // a Contains az Equals metódust hívja
        if (isNew)
        {
            accounts.Add(account);
        }
        return isNew;
    }
}

/*
A kimenete:

HU-1001:  30 000 Ft | kivét sikerült: True
HU-1002:  29 500 Ft (díjas) | kivét sikerült: True
HU-1003:  50 000 Ft | kivét sikerült: False
Ugyanazzal a számmal: False | számlák: 3 | összesen: 109 500 Ft
*/
