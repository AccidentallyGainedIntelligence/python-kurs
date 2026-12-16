"""Kapitel 12 · Aufgabe 1 (A) – Basisklasse Form, Unterklassen und Polymorphie.

>>> zeichne_alle([Kreis(), Dreieck(), Rechteck()], mit_ausgabe=False)
['◯ Kreis', '△ Dreieck', '▭ Rechteck']
"""


class Form:
    """Basisklasse für geometrische Formen."""

    def zeichnen(self) -> str:
        """Platzhalter-Methode, die in jeder Unterklasse überschrieben wird."""
        return "Unbekannte Form"


# Drei Unterklassen überschreiben (Override) dieselbe Methode zeichnen()
class Kreis(Form):
    """Unterklasse für einen Kreis (Methodenüberschreibung von ``zeichnen``)."""

    def zeichnen(self) -> str:
        return "◯ Kreis"


class Dreieck(Form):
    """Unterklasse für ein Dreieck."""

    def zeichnen(self) -> str:
        return "△ Dreieck"


class Rechteck(Form):
    """Unterklasse für ein Rechteck."""

    def zeichnen(self) -> str:
        return "▭ Rechteck"


def zeichne_alle(formen: list[Form], mit_ausgabe: bool = True) -> list[str]:
    """Ruft polymorph ``zeichnen()`` auf jedem Objekt in ``formen`` auf."""
    darstellungen: list[str] = []
    # Polymorphie: einheitlicher Aufruf ohne if/elif nach konkreter Unterklasse
    for form in formen:
        text = form.zeichnen()
        darstellungen.append(text)
        if mit_ausgabe:
            print(text)
    return darstellungen


if __name__ == "__main__":
    zeichne_alle([Kreis(), Dreieck(), Rechteck()])
