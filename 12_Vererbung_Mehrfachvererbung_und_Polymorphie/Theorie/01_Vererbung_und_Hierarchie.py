"""Kapitel 12 – Theorie 1: Vererbung, Spezialisierung, Generalisierung und Hierarchie.

Fachbegriffe im Ueberblick:
- **Basisklasse (Oberklasse / Superklasse):** Stellt gemeinsame Attribute und
  Methoden bereit (Generalisierung).
- **Unterklasse (Subklasse):** Erbt alle nicht-privaten Attribute und Methoden
  der Basisklasse und erweitert oder ueberschreibt sie (Spezialisierung).
- **Objekt (Instanz):** Konkrete Auspraegung einer Klasse zur Laufzeit.

>>> hund = Hund("Bello", "Labrador")
>>> hund.beschreiben()
'Tier: Bello (Rasse: Labrador)'
>>> isinstance(hund, Tier) and issubclass(Hund, Tier)
True
"""


class Tier:
    """Basisklasse (Generalisierung) fuer gemeinsame Eigenschaften aller Tiere."""

    def __init__(self, name: str) -> None:
        self.name = name

    def beschreiben(self) -> str:
        """Methode der Basisklasse mit allgemeinem Rueckgabewert."""
        return f"Tier: {self.name}"


class Hund(Tier):
    """Unterklasse (Spezialisierung), die von der Basisklasse ``Tier`` erbt."""

    def __init__(self, name: str, rasse: str) -> None:
        super().__init__(name)
        self.rasse = rasse

    def beschreiben(self) -> str:
        """Ueberschreibt ``beschreiben()`` und nutzt die geerbte Logik mit."""
        return f"{super().beschreiben()} (Rasse: {self.rasse})"


if __name__ == "__main__":
    bello = Hund("Bello", "Labrador")
    print(bello.beschreiben())
    print("bello ist Instanz von Tier:", isinstance(bello, Tier))
    print("Hund ist Unterklasse von Tier:", issubclass(Hund, Tier))
