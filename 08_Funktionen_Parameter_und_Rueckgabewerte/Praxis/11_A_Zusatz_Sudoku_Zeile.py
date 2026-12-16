"""Kapitel 08 – Zusatzaufgabe 4: Gültige Sudoku-Zeile mit `set()` prüfen."""


# 1. Länge == 9 und exakte Ziffernmenge {1..9} in einem Ausdruck prüfen
def ist_gueltige_sudoku_zeile(zeile: list[int]) -> bool:
    """Prüft, ob `zeile` genau 9 Zahlen enthält und exakt die Ziffern 1 bis 9 abdeckt.

    >>> ist_gueltige_sudoku_zeile([8, 2, 7, 1, 5, 4, 3, 9, 6])
    True
    >>> ist_gueltige_sudoku_zeile([8, 2, 7, 1, 5, 4, 3, 9, 9])
    False
    >>> ist_gueltige_sudoku_zeile([1, 2, 3, 4, 5, 6, 7, 8, 0])
    False
    """
    return len(zeile) == 9 and set(zeile) == set(range(1, 10))


# 2. Demo-Prüfung einer gültigen und einer fehlerhaften Zeile
if __name__ == "__main__":
    gueltig = [8, 2, 7, 1, 5, 4, 3, 9, 6]
    duplikat = [8, 2, 7, 1, 5, 4, 3, 9, 9]
    print("Gültige Zeile:", ist_gueltige_sudoku_zeile(gueltig))
    print("Zeile mit doppelter 9:", ist_gueltige_sudoku_zeile(duplikat))
