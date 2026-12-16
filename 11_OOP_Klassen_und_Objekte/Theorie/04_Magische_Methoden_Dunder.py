"""Kapitel 11 – Theorie 4: Magische Methoden (Dunder-Methoden) und Operatorüberladung.

Fachbegriffe im Überblick:
- **Magische Methode (Dunder-Methode):** Spezielle Methode mit doppeltem
  Unterstrich am Anfang und Ende (Double Underscore, z. B. ``__str__``). Sie
  wird von Python automatisch bei bestimmten Aktionen oder Operatoren aufgerufen.
- **Textdarstellung (``__str__`` und ``__repr__``):**
  - ``__str__`` liefert eine für Menschen gut lesbare Zeichenkette (genutzt von
    ``str(obj)`` und ``print(obj)``).
  - ``__repr__`` liefert eine eindeutige, entwicklerfreundliche Darstellung
    (genutzt im interaktiven Interpreter und beim Debugging).
- **Operatorüberladung:** Eigene Klassen definieren das Verhalten von Operatoren:
  - Arithmetisch: ``__add__`` (``+``), ``__sub__`` (``-``)
  - Erweiterte Zuweisung (In-Place): ``__iadd__`` (``+=``, Rückgabe von ``self``
    ist Pflicht!)
  - Vergleiche: ``__eq__`` (``==``), ``__lt__`` (``<``), ``__gt__`` (``>``)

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

# =============================================================================
# KERNTHEMA: MAGISCHE METHODEN (DUNDER-METHODEN) & OPERATORÜBERLADUNG
# -----------------------------------------------------------------------------
# Praxisbezug:
# Ohne Dunder-Methoden liefert print(objekt) nur eine kryptische Speicheradresse
# wie <__main__.Strecke object at 0x104a...>, und `s1 + s2` führt zu einem
# TypeError. Durch gezielte Operatorüberladung lassen sich eigene Fachklassen
# (z. B. Geld, Strecke, Punkte, Datum) so intuitiv bedienen wie normale Zahlen.
# =============================================================================


class Strecke:
    """Fachklasse für eine Wegstrecke in Kilometern mit Dunder-Methoden."""

    def __init__(self, kilometer: int) -> None:
        """Initialisiert die Strecke mit einer Kilometerzahl."""
        self.kilometer: int = kilometer

    # --- 1. Textdarstellung ---

    def __str__(self) -> str:
        """Lesbare Ausgabe für Benutzer (wird von ``print()`` und ``str()`` genutzt)."""
        return f"{self.kilometer} km"

    def __repr__(self) -> str:
        """Eindeutige Darstellung für Debugging und interaktiven Interpreter."""
        return f"Strecke(kilometer={self.kilometer})"

    # --- 2. Arithmetische Operatoren (+ und -) ---

    def __add__(self, other: object) -> "Strecke":
        """Überlädt ``+`` und liefert eine NEUE ``Strecke`` ohne ``self`` zu ändern."""
        # Kontrollstruktur: Typprüfung stellt sicher, dass nur passende Objekte
        # addiert werden. `NotImplemented` signalisiert Python sauber, dass diese
        # Klasse die Kombination nicht unterstützt.
        if not isinstance(other, Strecke):
            return NotImplemented
        return Strecke(self.kilometer + other.kilometer)

    def __sub__(self, other: object) -> "Strecke":
        """Überlädt ``-`` und liefert die Differenz als NEUE ``Strecke``."""
        if not isinstance(other, Strecke):
            return NotImplemented
        return Strecke(self.kilometer - other.kilometer)

    # --- 3. Erweiterte Zuweisung / In-Place (+=) ---

    def __iadd__(self, other: object) -> "Strecke":
        """Überlädt ``+=`` und verändert das bestehende Objekt direkt (In-Place).

        Wichtig: Bei In-Place-Methoden wie ``__iadd__`` ist die
        Rückgabe von ``self`` Pflicht, sonst wird die Variable zu ``None``.
        """
        if not isinstance(other, Strecke):
            return NotImplemented
        self.kilometer += other.kilometer
        return self

    # --- 4. Vergleichsoperatoren (==, <, >) ---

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

    # In-Place-Addition verändert das bestehende Objekt direkt:
    hinweg += Strecke(30)
    print("Nach hinweg += 30 km:", hinweg)

    # Vergleiche:
    print("hinweg > rueckweg:", hinweg > rueckweg)
    print("rueckweg < hinweg:", rueckweg < hinweg)
    print("gesamt == Strecke(200):", gesamt == Strecke(200))
