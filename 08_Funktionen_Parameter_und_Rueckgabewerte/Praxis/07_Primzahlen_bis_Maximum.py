"""
Kapitel 08 – Praxisaufgabe 7: Alle Primzahlen bis zu einer Obergrenze.

Aufgabenstellung:
Entwickle eine Funktion, die sämtliche Primzahlen im Bereich von 0 bis zu einem
übergebenen Höchstwert ermittelt, ausgibt und als Liste zurückliefert.

# Praxisbeispiel:
# Wiederverwendung bestehender Funktionen: Statt die Primzahl-Prüfung neu zu schreiben,
# ruft `primzahlen_bis` direkt die Hilfsfunktion `ist_primzahl` auf.
"""


def ist_primzahl(zahl: int) -> bool:
    """Hilfsfunktion zur Primzahlprüfung."""
    if zahl < 2:
        return False
    for teiler in range(2, int(zahl ** 0.5) + 1):
        if zahl % teiler == 0:
            return False
    return True


def primzahlen_bis(maximum: int) -> list[int]:
    """Findet alle Primzahlen von 0 bis einschließlich `maximum`, druckt und liefert sie.

    >>> primzahlen_bis(25)
    [2, 3, 5, 7, 11, 13, 17, 19, 23]
    [2, 3, 5, 7, 11, 13, 17, 19, 23]
    >>> primzahlen_bis(1)
    []
    []
    """
    ergebnis = [n for n in range(0, maximum + 1) if ist_primzahl(n)]
    print(ergebnis)
    return ergebnis


if __name__ == "__main__":
    primzahlen_bis(35)
