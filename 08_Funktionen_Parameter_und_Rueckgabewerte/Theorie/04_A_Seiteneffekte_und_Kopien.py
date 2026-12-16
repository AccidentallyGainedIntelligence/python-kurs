"""Kapitel 08 – Theorie 04: Seiteneffekte bei veränderlichen Daten (`list`, `dict`, `set`)."""


# 1. Veränderliche Liste direkt im Speicher ändern (Seiteneffekt!)
def verdopple_mit_seiteneffekt(zahlen: list[int]) -> list[int]:
    """Verändert die übergebene Liste direkt im Speicher (Achtung: Seiteneffekt!).

    >>> werte = [3, 1, 4]
    >>> verdopple_mit_seiteneffekt(werte)
    [6, 2, 8]
    >>> werte
    [6, 2, 8]
    """
    for i in range(len(zahlen)):
        zahlen[i] *= 2
    return zahlen


# 2. Saubere Alternative: neue Liste erzeugen, Original bleibt unberührt
def verdopple_ohne_seiteneffekt(zahlen: list[int]) -> list[int]:
    """Erstellt sauber eine neue Liste und lässt das Original unangetastet.

    >>> original = [3, 1, 4, 1, 5]
    >>> verdopple_ohne_seiteneffekt(original)
    [6, 2, 8, 2, 10]
    >>> original
    [3, 1, 4, 1, 5]
    """
    return [wert * 2 for wert in zahlen]


# 3. Vergleich: Schutz über Kopie (.copy()) vs. reine Funktion
if __name__ == "__main__":
    basis = [3, 1, 4, 1, 5]
    print("Kopie verdoppelt (.copy()):", verdopple_mit_seiteneffekt(basis.copy()))
    print("Original bleibt unverändert:", basis)
    print("Saubere Funktion ohne Seiteneffekt:", verdopple_ohne_seiteneffekt(basis))
    print("Original weiterhin unverändert:", basis)
