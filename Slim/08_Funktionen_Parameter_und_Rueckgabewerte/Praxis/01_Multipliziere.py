"""Kapitel 08 – Praxisaufgabe 1: Funktion `multipliziere`. (Slim)."""


def multipliziere(zahl1: float, zahl2: float = 1) -> float:
    """Multipliziert zwei Zahlen (Standard für `zahl2` ist 1), druckt und liefert das Ergebnis.

    >>> multipliziere(4, 8)
    32
    32
    >>> multipliziere(13)
    13
    13
    """
    ergebnis = zahl1 * zahl2
    print(ergebnis)
    return ergebnis


if __name__ == "__main__":
    wert1 = multipliziere(4, 8)
    wert2 = multipliziere(13)
    print("Rückgabewerte:", wert1, wert2)
