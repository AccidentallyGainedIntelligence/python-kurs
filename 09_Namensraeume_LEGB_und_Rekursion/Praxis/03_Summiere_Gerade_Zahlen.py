"""Kapitel 09 – Praxisaufgabe 3: Alle geraden Zahlen einer Liste summieren.

Aufgabenstellung:
Entwickle eine Funktion `summiere_gerade_zahlen`, die alle Elemente einer
übergebenen Zahlenliste prüft und die Summe sämtlicher gerader Zahlen liefert.
Beispielwerte: `mehr_zahlen = [11, 84, 42, 37, 65, 28, 91, 54, 120, 19, 76, 63]`

Erklärung (für Laien):
Eine ganze Zahl ist gerade, wenn bei der Teilung durch 2 kein Rest bleibt
(`zahl % 2 == 0`). Alle anderen Zahlen werden übersprungen.

Beispiele (automatisch prüfbar per Doctest):
>>> summiere_gerade_zahlen([3, 4, 7, 8, 9, 10])
22
>>> summiere_gerade_zahlen(mehr_zahlen)
404
"""

mehr_zahlen = [11, 84, 42, 37, 65, 28, 91, 54, 120, 19, 76, 63]


def summiere_gerade_zahlen(liste: list[int]) -> int:
    """Durchläuft `liste` und addiert ausschließlich alle geraden Zahlen."""
    gesamtsumme = 0
    for zahl in liste:
        if zahl % 2 == 0:
            gesamtsumme += zahl
    return gesamtsumme


if __name__ == "__main__":
    import doctest

    doctest.testmod(verbose=False)
    print("=== Aufgabe 3: summiere_gerade_zahlen ===")
    print("Summe der geraden Zahlen in mehr_zahlen:", summiere_gerade_zahlen(mehr_zahlen))
