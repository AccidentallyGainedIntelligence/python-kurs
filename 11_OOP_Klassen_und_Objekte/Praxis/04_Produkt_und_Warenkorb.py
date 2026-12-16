"""Kapitel 11 – Aufgabe 7: Klassen ``Produkt`` und ``Warenkorb``.

Aufgabenstellung:
Entwerfen Sie eine Klasse ``Produkt`` (Attribute: Name und Preis) sowie eine
Klasse ``Warenkorb``, die beliebig viele Produkte aufnimmt. Stellen Sie die
Methoden ``gesamtpreis()``, ``entfernen()`` und ``anzeigen()`` bereit und
überladen Sie ``__add__``, sodass Artikel direkt per ``warenkorb + produkt``
hinzugefügt werden können.

>>> p1 = Produkt("Kaffee", 4.80)
>>> p2 = Produkt("Hafermilch", 1.95)
>>> p3 = Produkt("Banane", 1.15)
>>> korb = Warenkorb()
>>> korb = korb + p1 + p2 + p3
>>> korb.gesamtpreis()
7.9
>>> korb.entfernen("Hafermilch")
True
>>> korb.gesamtpreis()
5.95
>>> korb.entfernen("Tee")
False
>>> korb.anzeigen()
'Kaffee – 4.80 EUR\\nBanane – 1.15 EUR\\nGesamtpreis: 5.95 EUR'
"""

# =============================================================================
# KERNTHEMA: ZUSAMMENSPIEL MEHRERER KLASSEN & OPERATORÜBERLADUNG (`__add__`)
# -----------------------------------------------------------------------------
# Praxisbezug:
# Ein Online-Shop trennt Produktdaten (Name, Preis) sauber vom Warenkorb
# (Liste von Produkten, Summenberechnung, Entfernen von Positionen).
#
# Hinweis zu `__add__`:
# Gemäß Aufgabenstellung (`warenkorb + produkt`) überlädt `Warenkorb.__add__`
# den +-Operator für die Kombination `Warenkorb + Produkt`. Durch die Rückgabe
# von `self` funktionieren sowohl Kettenausdrücke (`korb = korb + p1 + p2`)
# als auch einzelne Aufrufe (`korb + p1`).
# =============================================================================


class Produkt:
    """Stellt einen einzelnen Artikel mit Name und Preis dar."""

    def __init__(self, name: str, preis: float) -> None:
        if preis < 0:
            raise ValueError("Der Preis eines Produkts darf nicht negativ sein.")
        self.name: str = name
        self.preis: float = float(preis)

    def __str__(self) -> str:
        """Lesbare Darstellung einer Produktzeile (z. B. ``Kaffee – 4.80 EUR``)."""
        return f"{self.name} – {self.preis:.2f} EUR"


class Warenkorb:
    """Sammelt ``Produkt``-Objekte und bietet Summe, Entfernen und Übersicht."""

    def __init__(self) -> None:
        # Instanzattribut: Jeder Warenkorb verwaltet seine eigene Produktliste.
        self.produkte: list[Produkt] = []

    def __add__(self, other: object) -> "Warenkorb":
        """Fügt ein ``Produkt`` per ``warenkorb + produkt`` hinzu und gibt ``self`` zurück."""
        if not isinstance(other, Produkt):
            return NotImplemented
        self.produkte.append(other)
        return self

    def gesamtpreis(self) -> float:
        """Berechnet die gerundete Gesamtsumme aller enthaltenen Produkte in EUR."""
        return round(sum(produkt.preis for produkt in self.produkte), 2)

    def entfernen(self, produktname: str) -> bool:
        """Entfernt alle Produkte mit dem Namen ``produktname`` aus dem Warenkorb.

        Rückgabewert:
        - ``True``, wenn mindestens ein Produkt entfernt wurde.
        - ``False``, wenn kein Produkt mit diesem Namen im Warenkorb lag.
        """
        vorher = len(self.produkte)
        # List Comprehension behält alle Produkte, deren Name nicht dem gesuchten entspricht.
        self.produkte = [p for p in self.produkte if p.name != produktname]
        return len(self.produkte) < vorher

    def anzeigen(self) -> str:
        """Gibt alle Produkte zeilenweise plus den Gesamtpreis als Text zurück."""
        if not self.produkte:
            return "Warenkorb ist leer.\nGesamtpreis: 0.00 EUR"

        zeilen = [str(produkt) for produkt in self.produkte]
        zeilen.append(f"Gesamtpreis: {self.gesamtpreis():.2f} EUR")
        return "\n".join(zeilen)

    def __str__(self) -> str:
        return self.anzeigen()


if __name__ == "__main__":
    kaffee = Produkt("Kaffee", 4.80)
    hafermilch = Produkt("Hafermilch", 1.95)
    banane = Produkt("Banane", 1.15)

    warenkorb = Warenkorb()
    warenkorb = warenkorb + kaffee + hafermilch + banane
    print("--- Warenkorb nach dem Hinzufügen ---")
    print(warenkorb.anzeigen())

    warenkorb.entfernen("Hafermilch")
    print("\n--- Warenkorb nach Entfernen von 'Hafermilch' ---")
    print(warenkorb.anzeigen())
