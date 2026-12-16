"""Kapitel 09 – Praxisaufgabe 1: Globaler Aufrufzähler `count` (mit Dekorator).

Aufgabenstellung:
Lege im globalen Namensraum eine Zählvariable `count = 0` an. Jeder Aufruf
einer selbst definierten Funktion in dieser Datei soll `count` automatisch um
1 hochzählen; am Ende wird der Gesamtwert ausgegeben.
Optional (Zusatz): Löse das Zählen elegant über einen Python-Dekorator.

Erklärung (für Laien):
Ein Dekorator ist eine kleine Hüll-Funktion (`@zaehle_aufruf`), die man direkt
über eine andere Funktion schreibt. Bei jedem Aufruf erhöht die Hülle zuerst
den globalen Zähler `count` um 1 und führt dann die eigentliche Funktion aus.

Beispiele (automatisch prüfbar per Doctest):
>>> count = 0
>>> begruesse("Lina")
'Hallo Lina!'
>>> verdopple(11)
22
>>> hole_count() >= 2
True
"""

from functools import wraps

# Globaler Zähler im obersten Namensraum dieser Datei
count = 0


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
    # Frischer Durchlauf für klare Konsolenausgabe
    count = 0
    print(begruesse("Lina"))
    print("Doppelt von 19:", verdopple(19))
    print("Gesamtanzahl selbst definierter Funktionsaufrufe (count):", count)
