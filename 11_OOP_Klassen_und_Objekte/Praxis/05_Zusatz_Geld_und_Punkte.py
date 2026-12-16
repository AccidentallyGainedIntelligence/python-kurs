"""Kapitel 11 – Zusatzaufgaben: Klassen ``Geld`` und ``Punkte``.

Aufgabenstellung:
Zusatz 1:
Implementieren Sie eine Klasse ``Geld``, die einen Betrag (``float``) und ein
Währungskürzel (``str``) kapselt. Überladen Sie ``__add__`` und ``__sub__``
mit Währungsprüfung (``ValueError`` bei unterschiedlichen Währungen),
``__eq__`` für Betrags- und Währungsvergleich sowie ``__str__`` für eine
Ausgabe mit zwei Nachkommastellen (z. B. ``18.40 EUR``).

Zusatz 2:
Erstellen Sie eine Klasse ``Punkte`` für ganzzahlige Spielstände. Überladen
Sie ``__add__`` (liefert eine neue Instanz) und ``__iadd__`` (verändert das
Objekt direkt), die Vergleichsoperatoren ``__lt__``, ``__gt__`` und ``__eq__``
sowie ``__str__`` im Format ``Punkte: 850``.

>>> g1 = Geld(18.40, "EUR")
>>> g2 = Geld(6.60, "EUR")
>>> g3 = Geld(9.00, "CHF")
>>> str(g1)
'18.40 EUR'
>>> str(g1 + g2)
'25.00 EUR'
>>> str(g1 - g2)
'11.80 EUR'
>>> g1 == Geld(18.40, "EUR")
True
>>> g1 == g2
False
>>> try:
...     _ = g1 + g3
... except ValueError:
...     "ValueError bei Währungskonflikt"
'ValueError bei Währungskonflikt'
>>> p1 = Punkte(850)
>>> p2 = Punkte(250)
>>> str(p1)
'Punkte: 850'
>>> p3 = p1 + p2
>>> (str(p3), str(p1), p3 is not p1)
('Punkte: 1100', 'Punkte: 850', True)
>>> alte_id = id(p1)
>>> p1 += p2
>>> (str(p1), id(p1) == alte_id)
('Punkte: 1100', True)
>>> (p1 == p3, p2 < p1, p1 > p2)
(True, True, True)
"""

# =============================================================================
# KERNTHEMA: OPERATORÜBERLADUNG, AUSNAHMEBEHANDLUNG (`ValueError`) &
#            UNTERSCHIED ZWISCHEN `+` (`__add__`) UND `+=` (`__iadd__`)
# -----------------------------------------------------------------------------
# Praxisbezug:
# 1. `Geld`: In Buchhaltungs- oder Shop-Systemen dürfen 10 EUR und 5 USD niemals
#    blind zu 15 addiert werden. Ein expliziter `ValueError` verhindert stille
#    Rechenfehler.
# 2. `Punkte`: Zeigt prüfungsrelevant den Unterschied zwischen unveränderlicher
#    Addition (`+` -> liefert eine NEUE Instanz) und In-Place-Addition (`+=` ->
#    verändert `self` direkt und gibt `self` zurück).
# =============================================================================


class Geld:
    """Repräsentiert einen Geldbetrag mit fester Währung und sicherer Arithmetik."""

    def __init__(self, menge: float, waehrung: str) -> None:
        self.menge: float = float(menge)
        self.waehrung: str = str(waehrung).strip().upper()

    def _pruefe_gleiche_waehrung(self, other: "Geld", operation: str) -> None:
        """Interne Hilfsmethode: wirft ``ValueError``, falls die Währungen abweichen."""
        if self.waehrung != other.waehrung:
            raise ValueError(
                f"Ungleiche Währungen bei {operation}: "
                f"'{self.waehrung}' und '{other.waehrung}' können nicht verrechnet werden."
            )

    def __add__(self, other: object) -> "Geld":
        """Addiert zwei ``Geld``-Objekte gleicher Währung zu einem neuen Objekt."""
        if not isinstance(other, Geld):
            return NotImplemented
        self._pruefe_gleiche_waehrung(other, "Addition")
        return Geld(round(self.menge + other.menge, 2), self.waehrung)

    def __sub__(self, other: object) -> "Geld":
        """Subtrahiert zwei ``Geld``-Objekte gleicher Währung zu einem neuen Objekt."""
        if not isinstance(other, Geld):
            return NotImplemented
        self._pruefe_gleiche_waehrung(other, "Subtraktion")
        return Geld(round(self.menge - other.menge, 2), self.waehrung)

    def __eq__(self, other: object) -> bool:
        """Gleichheit gilt nur bei identischem Betrag UND identischer Währung."""
        if not isinstance(other, Geld):
            return NotImplemented
        return self.menge == other.menge and self.waehrung == other.waehrung

    def __str__(self) -> str:
        """Lesbare Ausgabe mit zwei Nachkommastellen, z. B. ``18.40 EUR``."""
        return f"{self.menge:.2f} {self.waehrung}"


class Punkte:
    """Verwaltet einen Punktestand (``int``) mit ``+``, ``+=`` und Vergleichen."""

    def __init__(self, punktzahl: int) -> None:
        self.punktzahl: int = int(punktzahl)

    def __add__(self, other: object) -> "Punkte":
        """Erzeugt bei ``p1 + p2`` ein NEUES ``Punkte``-Objekt (``p1`` bleibt unverändert)."""
        if not isinstance(other, Punkte):
            return NotImplemented
        return Punkte(self.punktzahl + other.punktzahl)

    def __iadd__(self, other: object) -> "Punkte":
        """Verändert bei ``p1 += p2`` das bestehende Objekt direkt und gibt ``self`` zurück."""
        if not isinstance(other, Punkte):
            return NotImplemented
        self.punktzahl += other.punktzahl
        return self

    def __lt__(self, other: object) -> bool:
        """Kleiner-als-Vergleich (``<``) anhand der Punktzahl."""
        if not isinstance(other, Punkte):
            return NotImplemented
        return self.punktzahl < other.punktzahl

    def __gt__(self, other: object) -> bool:
        """Größer-als-Vergleich (``>``) anhand der Punktzahl."""
        if not isinstance(other, Punkte):
            return NotImplemented
        return self.punktzahl > other.punktzahl

    def __eq__(self, other: object) -> bool:
        """Gleichheitsvergleich (``==``) anhand der Punktzahl."""
        if not isinstance(other, Punkte):
            return NotImplemented
        return self.punktzahl == other.punktzahl

    def __str__(self) -> str:
        """Lesbare Ausgabe im Format ``Punkte: 850``."""
        return f"Punkte: {self.punktzahl}"


if __name__ == "__main__":
    print("=== Zusatz 1: Klasse Geld ===")
    betrag_1 = Geld(18.40, "EUR")
    betrag_2 = Geld(6.60, "EUR")
    franken = Geld(9.00, "CHF")

    print("Summe:     ", betrag_1 + betrag_2)
    print("Differenz: ", betrag_1 - betrag_2)
    print("Gleichheit:", betrag_1 == Geld(18.40, "EUR"))

    try:
        _ = betrag_1 + franken
    except ValueError as fehler:
        print("Erwarteter Fehler bei ungleicher Währung:", fehler)

    print("\n=== Zusatz 2: Klasse Punkte ===")
    spieler_a = Punkte(850)
    bonus = Punkte(250)

    neues_objekt = spieler_a + bonus
    print("spieler_a + bonus (neues Objekt):", neues_objekt, "| spieler_a unverändert:", spieler_a)

    spieler_a += bonus
    print("Nach spieler_a += bonus:         ", spieler_a)
    print("Vergleiche:", spieler_a == neues_objekt, bonus < spieler_a, spieler_a > bonus)
