"""
Kapitel 08 – Zusatzaufgabe 4: Gültige Sudoku-Zeile prüfen.

Aufgabenstellung:
Implementiere eine Funktion, die überprüft, ob eine Liste genau neun Zahlen
umfasst und jede Ziffer von 1 bis 9 exakt einmal enthält.

# Praxisbeispiel:
# Regelprüfung in einem Logikspiel oder Prüfung eindeutiger Pflichtwerte in einem Datensatz
# mittels `set()` (ein Set entfernt Duplikate automatisch).
"""


def ist_gueltige_sudoku_zeile(zeile: list[int]) -> bool:
    """Prüft, ob `zeile` genau 9 Zahlen enthält und exakt die Ziffern 1 bis 9 abdeckt.

    >>> ist_gueltige_sudoku_zeile([8, 2, 7, 1, 5, 4, 3, 9, 6])
    True
    >>> ist_gueltige_sudoku_zeile([8, 2, 7, 1, 5, 4, 3, 9, 9])
    False
    >>> ist_gueltige_sudoku_zeile([1, 2, 3, 4, 5, 6, 7, 8, 0])
    False
    """
    # Länge == 9 UND Set-Vergleich mit {1..9} garantieren Vollständigkeit ohne Duplikate.
    return len(zeile) == 9 and set(zeile) == set(range(1, 10))


if __name__ == "__main__":
    gueltig = [8, 2, 7, 1, 5, 4, 3, 9, 6]
    duplikat = [8, 2, 7, 1, 5, 4, 3, 9, 9]
    print("Gültige Zeile:", ist_gueltige_sudoku_zeile(gueltig))
    print("Zeile mit doppelter 9:", ist_gueltige_sudoku_zeile(duplikat))
