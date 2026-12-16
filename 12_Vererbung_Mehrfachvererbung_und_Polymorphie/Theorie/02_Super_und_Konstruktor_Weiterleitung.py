"""Kapitel 12 – Theorie 2: ``super()`` – Konstruktor- und Methoden-Weiterleitung.

Warum nutzt man ``super()``?
- Im Konstruktor ``__init__`` der Unterklasse verhindert ``super().__init__(...)``
  Code-Duplikate, weil die Initialisierung gemeinsamer Attribute sauber an die
  Basisklasse delegiert wird.
- Bei Methodenaufrufen folgt ``super()`` der Method Resolution Order (MRO),
  sodass auch mehrstufige Vererbungshierarchien zuverlaessig funktionieren.

>>> azubi = Fachinformatiker("Lina", 1200.0, "Daten- und Prozessanalyse")
>>> azubi.profil()
'Lina | Verguetung: 1200.00 EUR | Fachrichtung: Daten- und Prozessanalyse'
"""


class Mitarbeiter:
    """Basisklasse fuer alle Beschaeftigten eines Betriebs."""

    def __init__(self, name: str, gehalt: float) -> None:
        self.name = name
        self.gehalt = gehalt

    def profil(self) -> str:
        """Gibt Basisdaten als Zeichenkette zurueck."""
        return f"{self.name} | Verguetung: {self.gehalt:.2f} EUR"


class Fachinformatiker(Mitarbeiter):
    """Unterklasse, die per ``super()`` den Konstruktor und ``profil()`` erweitert."""

    def __init__(self, name: str, gehalt: float, fachrichtung: str) -> None:
        # Uebergabeparameter fuer die Basisklasse nach oben weitergeben
        super().__init__(name, gehalt)
        self.fachrichtung = fachrichtung

    def profil(self) -> str:
        """Ruft ``Mitarbeiter.profil()`` ueber ``super()`` auf und haengt Details an."""
        basis = super().profil()
        return f"{basis} | Fachrichtung: {self.fachrichtung}"


if __name__ == "__main__":
    azubi = Fachinformatiker("Lina", 1200.0, "Daten- und Prozessanalyse")
    print(azubi.profil())
