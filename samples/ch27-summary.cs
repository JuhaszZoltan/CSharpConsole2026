// Összefoglaló program a 27. fejezethez: algoritmusok.
// Beszúrásos rendezés, bináris keresés, rekurzív összegzés.
#nullable disable
int[] numbers = [42, 7, 19, 73, 5, 28, 61, 34];

InsertionSort(numbers);
Console.WriteLine($"Rendezve: {string.Join(" ", numbers)}");
Console.WriteLine($"A 28 indexe: {BinarySearch(numbers, 28)}");
Console.WriteLine($"A 30 indexe: {BinarySearch(numbers, 30)}");
Console.WriteLine($"Az elemek összege rekurzívan: {Sum(numbers, numbers.Length)}");

static void InsertionSort(int[] numbers)      // a tömb elejét mindig rendezve tartja
{
    for (int i = 1; i < numbers.Length; i++)
    {
        int current = numbers[i];               // ezt az elemet illesztjük a helyére
        int j = i - 1;
        while (j >= 0 && numbers[j] > current)  // a nagyobbak egy hellyel jobbra lépnek
        {
            numbers[j + 1] = numbers[j];
            j--;
        }
        numbers[j + 1] = current;               // itt szabadult fel a helye
    }
}

static int BinarySearch(int[] numbers, int target)      // csak rendezett tömbön működik
{
    int low = 0;
    int high = numbers.Length - 1;
    int position = -1;                          // -1: nincs ilyen elem
    while (low <= high && position == -1)
    {
        int middle = low + (high - low) / 2;    // a még szóba jövő rész közepe
        if (numbers[middle] == target)
        {
            position = middle;
        }
        else if (numbers[middle] < target)
        {
            low = middle + 1;                   // a bal fele kiesik
        }
        else
        {
            high = middle - 1;                  // a jobb fele kiesik
        }
    }
    return position;
}

static int Sum(int[] numbers, int count)        // az első count darab elem összege
{
    int result = 0;                             // megállási feltétel: nulla darab elem összege 0
    if (count > 0)
    {
        result = Sum(numbers, count - 1) + numbers[count - 1];      // eggyel kisebb feladat, plusz az utolsó elem
    }
    return result;
}

/*
A kimenete:

Rendezve: 5 7 19 28 34 42 61 73
A 28 indexe: 3
A 30 indexe: -1
Az elemek összege rekurzívan: 269
*/
