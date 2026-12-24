#nullable disable
// Kapott program a 27. fejezethez: közös törzsvásárlók.
const int Count = 20_000;

Random random = new(27);
int[] northCards = MakeCards(random, Count);    // az északi bolt törzsvásárlói kártyái
int[] southCards = MakeCards(random, Count);    // a déli bolt kártyái

int common = 0;
foreach (int card in northCards)
{
    int index = 0;
    while (index < southCards.Length && southCards[index] != card)
    {
        index++;
    }
    if (index < southCards.Length)
    {
        common++;
    }
}
Console.WriteLine($"Északi bolt: {northCards.Length:N0} kártya, déli bolt: {southCards.Length:N0} kártya.");
Console.WriteLine($"Mindkét boltban vásárolt: {common:N0} kártya.");

static int[] MakeCards(Random random, int count)
{
    int[] pool = new int[3 * count];            // háromszor annyi kártyaszám közül választunk
    for (int i = 0; i < pool.Length; i++)
    {
        pool[i] = 500_000 + i;
    }
    random.Shuffle(pool);
    return pool.Take(count).ToArray();          // az első count darab: nincs köztük két egyforma
}
