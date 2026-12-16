"""Kapitel 09 – Praxisaufgabe 2: Globale Variable schrittweise erhöhen.

Aufgabenstellung:
Implementiere eine Funktion `erhoehe_wert`, die einen übergebenen Summanden
auf die globale Variable `globale_Variable` aufschlägt. Rufe die Funktion
nacheinander für jedes Element der Liste `zahlen` auf und gib den jeweiligen
Zwischenstand per `print` aus.
Beispielwerte: `zahlen = [3, 7, 4, 12, 6]`

Beispiele (automatisch prüfbar per Doctest):
>>> globale_Variable = 0
>>> fuehre_liste_aus([3, 7, 4, 12, 6])
[3, 10, 14, 26, 32]
"""

globale_Variable = 0
zahlen = [3, 7, 4, 12, 6]


def erhoehe_wert(wert: int) -> int:
    """Addiert `wert` zur globalen Variable `globale_Variable` und gibt sie zurück."""
    global globale_Variable
    globale_Variable += wert
    return globale_Variable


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
