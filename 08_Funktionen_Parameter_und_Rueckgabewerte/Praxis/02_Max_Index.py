"""
Kapitel 08 – Praxisaufgabe 2: Funktion `max_index`.

Aufgabenstellung:
Entwickle eine Funktion `max_index`, die für eine übergebene Zahlenliste die
Position (den Index) des höchsten Wertes ermittelt. Kommt der Höchstwert
mehrfach vor, zählt ausschließlich das erste Vorkommen. Für eine leere Liste
wird `-1` zurückgegeben.

# Praxisbeispiel:
# Ermitteln des ersten Tages (Index) in einer Woche mit der höchsten gemessenen Temperatur
# oder dem höchsten Umsatz.
"""


def max_index(zahlen: list[float]) -> int:
    """Liefert den Index des ersten größten Elements oder -1 bei leerer Liste.

    >>> max_index([5, 14, 7, 14, 1])
    1
    >>> max_index([-12, -4, -9])
    1
    >>> max_index([])
    -1
    """
    if not zahlen:
        return -1

    bester_index = 0
    bester_wert = zahlen[0]
    for index, wert in enumerate(zahlen):
        # Strikter Vergleich `>` (nicht `>=`), damit bei Gleichstand der erste Index bleibt.
        if wert > bester_wert:
            bester_wert = wert
            bester_index = index
    return bester_index


if __name__ == "__main__":
    print("Index Maximum [5, 14, 7, 14, 1]:", max_index([5, 14, 7, 14, 1]))
    print("Index leere Liste []:", max_index([]))
