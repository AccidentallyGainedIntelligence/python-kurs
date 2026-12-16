"""Kapitel 11 · Theorie 4 (A) – Magische Methoden (Dunder) und Operatorüberladung.

>>> s1 = Strecke(120)
>>> s2 = Strecke(80)
>>> str(s1)
'120 km'
>>> repr(s1)
'Strecke(kilometer=120)'
>>> s3 = s1 + s2
>>> (s3.kilometer, s1.kilometer)
(200, 120)
>>> (s1 - s2).kilometer
40
>>> s1 += s2
>>> s1.kilometer
200
>>> (s1 == s3, s2 < s1, s1 > s2)
(True, True, True)
"""


class Strecke:
    """Fachklasse für eine Wegstrecke in Kilometern mit Dunder-Methoden."""

    def __init__(self, kilometer: int) -> None:
        """Initialisiert die Strecke mit einer Kilometerzahl."""
        self.kilometer: int = kilometer

    # Textdarstellung für Benutzer (__str__) und Entwickler (__repr__)
    def __str__(self) -> str:
        """Lesbare Ausgabe für Benutzer (wird von ``print()`` und ``str()`` genutzt)."""
        return f"{self.kilometer} km"

    def __repr__(self) -> str:
        """Eindeutige Darstellung für Debugging und interaktiven Interpreter."""
        return f"Strecke(kilometer={self.kilometer})"

    # Arithmetische Operatoren (+ und -) liefern neue Instanzen
    def __add__(self, other: object) -> "Strecke":
        """Überlädt ``+`` und liefert eine NEUE ``Strecke`` ohne ``self`` zu ändern."""
        if not isinstance(other, Strecke):
            return NotImplemented
        return Strecke(self.kilometer + other.kilometer)

    def __sub__(self, other: object) -> "Strecke":
        """Überlädt ``-`` und liefert die Differenz als NEUE ``Strecke``."""
        if not isinstance(other, Strecke):
            return NotImplemented
        return Strecke(self.kilometer - other.kilometer)

    # In-Place-Addition (+=) ändert self direkt und gibt self zurück
    def __iadd__(self, other: object) -> "Strecke":
        """Überlädt ``+=`` und verändert das bestehende Objekt direkt (In-Place)."""
        if not isinstance(other, Strecke):
            return NotImplemented
        self.kilometer += other.kilometer
        return self

    # Vergleichsoperatoren (==, <, >)
    def __eq__(self, other: object) -> bool:
        """Überlädt ``==``: Zwei Strecken sind gleich bei identischer Kilometerzahl."""
        if not isinstance(other, Strecke):
            return NotImplemented
        return self.kilometer == other.kilometer

    def __lt__(self, other: object) -> bool:
        """Überlädt ``<`` (kleiner als): Vergleicht die Kilometerzahlen."""
        if not isinstance(other, Strecke):
            return NotImplemented
        return self.kilometer < other.kilometer

    def __gt__(self, other: object) -> bool:
        """Überlädt ``>`` (größer als): Vergleicht die Kilometerzahlen."""
        if not isinstance(other, Strecke):
            return NotImplemented
        return self.kilometer > other.kilometer


if __name__ == "__main__":
    hinweg = Strecke(120)
    rueckweg = Strecke(80)

    print("str(hinweg): ", str(hinweg))
    print("repr(hinweg):", repr(hinweg))

    gesamt = hinweg + rueckweg
    differenz = hinweg - rueckweg
    print("hinweg + rueckweg =", gesamt)
    print("hinweg - rueckweg =", differenz)

    hinweg += Strecke(30)
    print("Nach hinweg += 30 km:", hinweg)

    print("hinweg > rueckweg:", hinweg > rueckweg)
    print("rueckweg < hinweg:", rueckweg < hinweg)
    print("gesamt == Strecke(200):", gesamt == Strecke(200))
