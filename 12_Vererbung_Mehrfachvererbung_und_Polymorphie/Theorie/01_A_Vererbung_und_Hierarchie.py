"""Kapitel 12 · Theorie 1 (A) – Vererbung, Generalisierung, Spezialisierung und Hierarchie.

>>> hund = Hund("Bello", "Labrador")
>>> hund.beschreiben()
'Tier: Bello (Rasse: Labrador)'
>>> isinstance(hund, Tier) and issubclass(Hund, Tier)
True
"""


# Basisklasse (Generalisierung) für gemeinsame Eigenschaften
class Tier:
    """Basisklasse (Generalisierung) für gemeinsame Eigenschaften aller Tiere."""

    def __init__(self, name: str) -> None:
        self.name = name

    def beschreiben(self) -> str:
        """Methode der Basisklasse mit allgemeinem Rückgabewert."""
        return f"Tier: {self.name}"


# Unterklasse (Spezialisierung) erbt von Tier und erweitert beschreiben()
class Hund(Tier):
    """Unterklasse (Spezialisierung), die von der Basisklasse ``Tier`` erbt."""

    def __init__(self, name: str, rasse: str) -> None:
        super().__init__(name)
        self.rasse = rasse

    def beschreiben(self) -> str:
        """Überschreibt ``beschreiben()`` und nutzt die geerbte Logik mit."""
        return f"{super().beschreiben()} (Rasse: {self.rasse})"


if __name__ == "__main__":
    bello = Hund("Bello", "Labrador")
    print(bello.beschreiben())
    print("bello ist Instanz von Tier:", isinstance(bello, Tier))
    print("Hund ist Unterklasse von Tier:", issubclass(Hund, Tier))
