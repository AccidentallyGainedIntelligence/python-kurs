"""Kapitel 12 – Aufgabe 1: Basisklasse ``Form`` und Polymorphie. (Slim)

>>> zeichne_alle([Kreis(), Dreieck(), Rechteck()], mit_ausgabe=False)
['◯ Kreis', '△ Dreieck', '▭ Rechteck']
"""


class Form:
    """Basisklasse fuer geometrische Formen."""

    def zeichnen(self) -> str:
        """Platzhalter-Methode, die in jeder Unterklasse ueberschrieben wird."""
        return "Unbekannte Form"


class Kreis(Form):
    """Unterklasse fuer einen Kreis (Methodenueberschreibung von ``zeichnen``)."""

    def zeichnen(self) -> str:
        return "◯ Kreis"


class Dreieck(Form):
    """Unterklasse fuer ein Dreieck."""

    def zeichnen(self) -> str:
        return "△ Dreieck"


class Rechteck(Form):
    """Unterklasse fuer ein Rechteck."""

    def zeichnen(self) -> str:
        return "▭ Rechteck"


def zeichne_alle(formen: list[Form], mit_ausgabe: bool = True) -> list[str]:
    """Ruft polymorph ``zeichnen()`` auf jedem Objekt in ``formen`` auf."""
    darstellungen: list[str] = []

    for form in formen:
        text = form.zeichnen()

        darstellungen.append(text)

        if mit_ausgabe:
            print(text)

    return darstellungen


if __name__ == "__main__":
    zeichne_alle([Kreis(), Dreieck(), Rechteck()])
