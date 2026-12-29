// Összefoglaló program a 28. fejezethez: adatszerkezetek.
// Ugyanaz a hét szám veremben, sorban, láncolt listában, halmazban és rendezett halmazban: mi lesz a sorrend?
#nullable disable
int[] numbers = [42, 7, 19, 7, 73, 42, 5];

Stack<int> stack = new();
Queue<int> queue = new();
LinkedList<int> linked = new();
HashSet<int> set = [];
SortedSet<int> sorted = [];
foreach (int number in numbers)
{
    stack.Push(number);             // a tetejére
    queue.Enqueue(number);          // a végére
    linked.AddFirst(number);        // az elejére
    set.Add(number);                // ha még nincs benne
    sorted.Add(number);             // ha még nincs benne, a helyére
}

Console.WriteLine($"Verem (felülről):  {string.Join(" ", stack)}");
Console.WriteLine($"Sor (elölről):     {string.Join(" ", queue)}");
Console.WriteLine($"Láncolt lista:     {string.Join(" ", linked)}");
Console.WriteLine($"Halmaz:            {set.Count} különböző elem; a 19 benne van: {set.Contains(19)}");
Console.WriteLine($"Rendezett halmaz:  {string.Join(" ", sorted)}");
Console.WriteLine($"Pop: {stack.Pop()}, Dequeue: {queue.Dequeue()}, Min: {sorted.Min}, Last: {linked.Last.Value}");

/*
A kimenete:

Verem (felülről):  5 42 73 7 19 7 42
Sor (elölről):     42 7 19 7 73 42 5
Láncolt lista:     5 42 73 7 19 7 42
Halmaz:            5 különböző elem; a 19 benne van: True
Rendezett halmaz:  5 7 19 42 73
Pop: 5, Dequeue: 42, Min: 5, Last: 42
*/
