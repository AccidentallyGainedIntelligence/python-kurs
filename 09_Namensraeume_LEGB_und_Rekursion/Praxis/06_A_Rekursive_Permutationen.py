"""Kapitel 09 – Praxisaufgabe 6: Alle Permutationen einer Zeichenkette rekursiv.

>>> permutationen("")
['']
>>> permutationen("x")
['x']
>>> permutationen("xy")
['xy', 'yx']
>>> permutationen("xyz")
['xyz', 'xzy', 'yxz', 'yzx', 'zxy', 'zyx']
"""


# 1. Rekursive Berechnung aller Zeichen-Anordnungen (Permutationen)
def permutationen(text: str) -> list[str]:
    """Berechnet rekursiv alle möglichen Zeichen-Reihenfolgen von `text`."""
    if len(text) <= 1:
        return [text]

    ergebnis: list[str] = []
    for index, zeichen in enumerate(text):
        rest = text[:index] + text[index + 1 :]
        for rest_perm in permutationen(rest):
            ergebnis.append(zeichen + rest_perm)
    return ergebnis


# 2. Doctest und Demo-Ausgabe
if __name__ == "__main__":
    import doctest

    doctest.testmod(verbose=False)
    print("=== Aufgabe 6: Rekursive Permutationen ===")
    print('permutationen("xyz") =', permutationen("xyz"))
