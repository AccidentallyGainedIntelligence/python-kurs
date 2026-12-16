"""Kapitel 11 · Zusatzaufgaben 1–2 (A) – Klassen Geld (Währungsprüfung) und Punkte (+ vs. +=).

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

    # + erzeugt eine neue Instanz, += verändert self direkt (In-Place)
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
