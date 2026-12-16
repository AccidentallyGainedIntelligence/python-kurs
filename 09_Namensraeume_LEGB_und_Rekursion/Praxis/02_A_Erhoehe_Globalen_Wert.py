"""Kapitel 09 – Praxisaufgabe 2: Globale Variable schrittweise erhöhen.

>>> globale_Variable = 0
>>> fuehre_liste_aus([3, 7, 4, 12, 6])
[3, 10, 14, 26, 32]
"""

globale_Variable = 0
zahlen = [3, 7, 4, 12, 6]


# 1. Übergebenen Summanden per global auf globale_Variable addieren
def erhoehe_wert(wert: int) -> int:
    """Addiert `wert` zur globalen Variable `globale_Variable` und gibt sie zurück."""
    global globale_Variable
    globale_Variable += wert
    return globale_Variable


# 2. Alle Elemente einer Liste schrittweise aufaddieren und Zwischenstände sammeln
def fuehre_liste_aus(werte: list[int], mit_ausgabe: bool = False) -> list[int]:
    """Ruft `erhoehe_wert` für jeden Eintrag in `werte` auf und sammelt die Stände."""
    global globale_Variable
    globale_Variable = 0
    verlauf: list[int] = []
    for eintrag in werte:
        aktueller_stand = erhoehe_wert(eintrag)
        verlauf.append(aktueller_stand)
        if mit_ausgabe:
            print(f"Nach +{eintrag}: globale_Variable = {aktueller_stand}")
    return verlauf


if __name__ == "__main__":
    import doctest

    doctest.testmod(verbose=False)
    print("=== Aufgabe 2: erhoehe_wert ===")
    fuehre_liste_aus(zahlen, mit_ausgabe=True)
