"""
Kapitel 08 – Zusatzaufgabe 2: Fakultät einer ganzen Zahl berechnen.

Aufgabenstellung:
Entwickle eine Funktion, die für eine nicht-negative ganze Zahl `n` deren
Fakultät (`n! = 1 * 2 * ... * n`, mit `0! = 1`) bestimmt und bei negativen
Werten einen `ValueError` auslöst.

# Praxisbeispiel:
# Berechnung möglicher Anordnungen (Permutationen) in der Kombinatorik, z. B. wie viele
# Reihenfolgen es für 5 Aufgaben gibt (5! = 120).
"""


def fakultaet(n: int) -> int:
    """Berechnet n! iterativ per Schleife und meldet negative Eingaben per ValueError.

    >>> fakultaet(0)
    1
    >>> fakultaet(4)
    24
    >>> fakultaet(6)
    720
    """
    if n < 0:
        raise ValueError("Fakultät ist für negative Zahlen nicht definiert.")

    ergebnis = 1
    for faktor in range(2, n + 1):
        ergebnis *= faktor
    return ergebnis


if __name__ == "__main__":
    for wert in (0, 1, 4, 6):
        print(f"{wert}! = {fakultaet(wert)}")
