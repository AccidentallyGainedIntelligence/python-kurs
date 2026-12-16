"""Kapitel 08 – Praxisaufgabe 2: Funktion `max_index`. (Slim)."""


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
        if wert > bester_wert:
            bester_wert = wert
            bester_index = index
    return bester_index


if __name__ == "__main__":
    print("Index Maximum [5, 14, 7, 14, 1]:", max_index([5, 14, 7, 14, 1]))
    print("Index leere Liste []:", max_index([]))
