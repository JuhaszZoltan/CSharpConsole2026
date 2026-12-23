#nullable disable
// Kapott program a Kiegészítő A fejezetéhez: pattogó labda. Leállítás: bármelyik billentyű.
const int Width = 40;
const int Height = 12;
const int DelayMs = 50;

int column = 5;
int row = 3;
int columnStep = 1;
int rowStep = 1;

Console.CursorVisible = false;
Console.Clear();
while (!Console.KeyAvailable)
{
    Console.SetCursorPosition(column, row);
    Console.Write('O');
    Thread.Sleep(DelayMs);
    Console.SetCursorPosition(column, row);
    Console.Write(' ');

    if (column + columnStep < 0 || column + columnStep >= Width)
    {
        columnStep = -columnStep;
    }
    if (row + rowStep < 0 || row + rowStep >= Height)
    {
        rowStep = -rowStep;
    }
    column += columnStep;
    row += rowStep;
}
Console.ReadKey(true);
Console.SetCursorPosition(0, Height);
Console.CursorVisible = true;
