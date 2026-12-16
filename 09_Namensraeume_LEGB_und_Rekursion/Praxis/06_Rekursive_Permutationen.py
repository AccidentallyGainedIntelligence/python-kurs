"""Kapitel 09 – Praxisaufgabe 6: Alle Permutationen einer Zeichenkette rekursiv.

Aufgabenstellung:
Implementiere eine rekursive Funktion, die sämtliche möglichen Anordnungen
(Permutationen) der Zeichen einer übergebenen Zeichenkette bestimmt (z. B.
für `"xyz"` alle sechs Kombinationen).

Erklärung (für Laien):
Eine Permutation ist eine mögliche Reihenfolge aller Zeichen.
- Basisfall: Hat der Text höchstens 1 Zeichen (z. B. `"x"` oder `""`), gibt es
  genau eine Reihenfolge: `[text]`.
- Rekursiver Fall: Wir setzen nacheinander jedes Zeichen an die erste Stelle
  und lassen die Funktion rekursiv alle Reihenfolgen für die restlichen Zeichen
  berechnen.

Beispiele (automatisch prüfbar per Doctest):
>>> permutationen("")
['']
>>> permutationen("x")
['x']
>>> permutationen("xy")
['xy', 'yx']
>>> permutationen("xyz")
['xyz', 'xzy', 'yxz', 'yzx', 'zxy', 'zyx']
"""


def permutationen(text: str) -> list[str]:
    """Berechnet rekursiv alle möglichen Zeichen-Reihenfolgen von `text`."""
    # Basisfall: ein einzelnes Zeichen (oder leerer Text) lässt sich nicht weiter umstellen
    if len(text) <= 1:
        return [text]

    ergebnis: list[str] = []
    # Jedes Zeichen einmal als Startzeichen wählen und Rest rekursiv durchmischen
    for index, zeichen in enumerate(text):
        rest = text[:index] + text[index + 1 :]
        for rest_perm in permutationen(rest):
            ergebnis.append(zeichen + rest_perm)
    return ergebnis


if __name__ == "__main__":
    import doctest

    doctest.testmod(verbose=False)
    print("=== Aufgabe 6: Rekursive Permutationen ===")
    print('permutationen("xyz") =', permutationen("xyz"))
