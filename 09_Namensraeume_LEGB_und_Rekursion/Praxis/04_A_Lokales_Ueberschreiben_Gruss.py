"""Kapitel 09 – Praxisaufgabe 4: Globale Funktion lokal überschreiben.

>>> gruss()
'Hallo aus dem GLOBALEN Namensraum!'
>>> outer_gruss()
'Hallo aus dem LOKALEN Namensraum von outer_gruss()!'
>>> gruss()
'Hallo aus dem GLOBALEN Namensraum!'
"""


# 1. Globale Version auf oberster Dateiebene
def gruss() -> str:
    """Globale Version von `gruss()` auf oberster Dateiebene."""
    return "Hallo aus dem GLOBALEN Namensraum!"


# 2. Lokale Funktion mit identischem Namen innerhalb von outer_gruss()
def outer_gruss() -> str:
    """Definiert eine eigene lokale `gruss()`-Funktion und ruft sie direkt auf."""

    def gruss() -> str:
        return "Hallo aus dem LOKALEN Namensraum von outer_gruss()!"

    return gruss()


# 3. Demo-Aufrufe zeigen: globales gruss() bleibt nach outer_gruss() unverändert
if __name__ == "__main__":
    import doctest

    doctest.testmod(verbose=False)
    print("=== Aufgabe 4: Globales vs. lokales gruss() ===")
    print("1. Aufruf global:       ", gruss())
    print("2. Aufruf outer_gruss():", outer_gruss())
    print("3. Aufruf global danach:", gruss())
