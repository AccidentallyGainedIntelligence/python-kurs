"""Kapitel 09 – Praxisaufgabe 4: Globale Funktion lokal überschreiben.

Aufgabenstellung:
Lege zunächst eine globale Funktion `gruss()` an. Definiere anschließend
innerhalb einer zweiten Funktion (z. B. `outer_gruss()`) eine gleichnamige
lokale Funktion `gruss()`, rufe beide an geeigneten Stellen auf und prüfe,
welche Variante jeweils ausgeführt wird.

Erklärung (für Laien):
Nach der LEGB-Regel sucht Python immer zuerst im lokalen Namensraum (L).
Innerhalb von `outer_gruss()` gewinnt deshalb die lokale `gruss()`-Version.
Außerhalb existiert diese lokale Funktion nicht – dort bleibt die globale
`gruss()`-Funktion vollständig unberührt.

Beispiele (automatisch prüfbar per Doctest):
>>> gruss()
'Hallo aus dem GLOBALEN Namensraum!'
>>> outer_gruss()
'Hallo aus dem LOKALEN Namensraum von outer_gruss()!'
>>> gruss()
'Hallo aus dem GLOBALEN Namensraum!'
"""


def gruss() -> str:
    """Globale Version von `gruss()` auf oberster Dateiebene."""
    return "Hallo aus dem GLOBALEN Namensraum!"


def outer_gruss() -> str:
    """Definiert eine eigene lokale `gruss()`-Funktion und ruft sie direkt auf."""

    def gruss() -> str:
        # Überschreibt `gruss` ausschließlich im lokalen Namensraum von `outer_gruss`
        return "Hallo aus dem LOKALEN Namensraum von outer_gruss()!"

    # Hier findet Python zuerst die lokale Funktion (L vor G)
    return gruss()


if __name__ == "__main__":
    import doctest

    doctest.testmod(verbose=False)
    print("=== Aufgabe 4: Globales vs. lokales gruss() ===")
    print("1. Aufruf global:       ", gruss())
    print("2. Aufruf outer_gruss():", outer_gruss())
    print("3. Aufruf global danach:", gruss())
