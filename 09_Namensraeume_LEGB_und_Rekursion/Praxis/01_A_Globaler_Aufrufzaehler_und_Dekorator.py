"""Kapitel 09 – Praxisaufgabe 1: Globaler Aufrufzähler `count` (mit Dekorator).

>>> count = 0
>>> begruesse("Lina")
'Hallo Lina!'
>>> verdopple(11)
22
>>> hole_count() >= 2
True
"""

from functools import wraps

# 1. Globaler Zähler im obersten Namensraum
count = 0


# 2. Dekorator, der jeden Aufruf über global count mitzählt
def zaehle_aufruf(func):
    """Dekorator, der bei jedem Aufruf der dekorierten Funktion `count` um 1 erhöht."""

    @wraps(func)
    def huellfunktion(*args, **kwargs):
        global count
        count += 1
        return func(*args, **kwargs)

    return huellfunktion


def hole_count() -> int:
    """Liest den aktuellen Stand des globalen Aufrufzählers aus."""
    return count


# 3. Zwei dekorierte Beispiel-Funktionen
@zaehle_aufruf
def begruesse(name: str) -> str:
    """Beispiel-Funktion 1 mit automatischer Aufrufzählung."""
    return f"Hallo {name}!"


@zaehle_aufruf
def verdopple(zahl: int) -> int:
    """Beispiel-Funktion 2 mit automatischer Aufrufzählung."""
    return zahl * 2


if __name__ == "__main__":
    import doctest

    doctest.testmod(verbose=False)
    count = 0
    print(begruesse("Lina"))
    print("Doppelt von 19:", verdopple(19))
    print("Gesamtanzahl selbst definierter Funktionsaufrufe (count):", count)
