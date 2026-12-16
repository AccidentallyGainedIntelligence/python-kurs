"""Kapitel 09 – Theorie 3: Die eingebauten Funktionen globals() und locals(). (Slim)

>>> zeige_lokale_namen(3, 4)
{'a': 3, 'b': 4, 'summe': 7}
>>> ist_name_global("kurs_thema")
True
"""


kurs_thema = "Namensräume und Rekursion"


def zeige_lokale_namen(a: int, b: int) -> dict[str, int]:
    """Gibt das lokale Namensraum-Dictionary dieser Funktion zurück."""
    summe = a + b
    return dict(locals())


def ist_name_global(variablen_name: str) -> bool:
    """Prüft, ob ein Bezeichner aktuell im globalen Namensraum existiert."""
    return variablen_name in globals()


def demo_locals_schreibschutz() -> int:
    """Zeigt, dass Schreiben in `locals()` die lokale Variable nicht verändert.

    >>> demo_locals_schreibschutz()
    10
    """
    wert = 10
    locals()["wert"] = 999
    return wert


if __name__ == "__main__":
    import doctest

    print("=== Theorie 3: globals() und locals() ===")
    print("Lokale Namen in zeige_lokale_namen(3, 4):", zeige_lokale_namen(3, 4))
    print("Ist 'kurs_thema' global vorhanden?", ist_name_global("kurs_thema"))
    print("Wert nach locals()['wert'] = 999:", demo_locals_schreibschutz())
    doctest.testmod(verbose=False)
