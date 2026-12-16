"""Kapitel 12 · Aufgabe 2 (A) – Charakter, Basisklasse Gegenstand sowie Gift und Trank.

>>> held = Charakter("Kael")
>>> held.status()
'Kael hat noch 100 Leben.'
>>> Gift("Nachtschatten", 35).verwenden(held)
'Nachtschatten fuegt Kael 35 Schaden zu.'
>>> held.leben
65
>>> Trank("Kraeutertrank", 20).verwenden(held)
'Kraeutertrank heilt Kael um 20 Leben.'
>>> held.leben
85
"""


class Charakter:
    """Repräsentiert eine Spielfigur mit Name und Lebenspunkten."""

    def __init__(self, name: str, leben: int = 100) -> None:
        self.name = name
        self.leben = leben

    def status(self) -> str:
        """Gibt den aktuellen Lebensstatus als Zeichenkette zurück."""
        return f"{self.name} hat noch {self.leben} Leben."


class Gegenstand:
    """Basisklasse für verwendbare Gegenstände."""

    def __init__(self, name: str) -> None:
        self.name = name

    def verwenden(self, charakter: Charakter) -> str:
        """Platzhalter-Methode für Unterklassen."""
        return f"{self.name} hat keine Wirkung auf {charakter.name}."


# Unterklassen erben name über super().__init__ und überschreiben verwenden()
class Gift(Gegenstand):
    """Unterklasse von ``Gegenstand``: reduziert Lebenspunkte (nicht unter 0)."""

    def __init__(self, name: str, schaden: int) -> None:
        super().__init__(name)
        self.schaden = schaden

    def verwenden(self, charakter: Charakter) -> str:
        # Lebenspunkte sauber bei 0 nach unten begrenzen
        charakter.leben = max(0, charakter.leben - self.schaden)
        return f"{self.name} fuegt {charakter.name} {self.schaden} Schaden zu."


class Trank(Gegenstand):
    """Unterklasse von ``Gegenstand``: erhöht die Lebenspunkte des Charakters."""

    def __init__(self, name: str, heilung: int) -> None:
        super().__init__(name)
        self.heilung = heilung

    def verwenden(self, charakter: Charakter) -> str:
        charakter.leben += self.heilung
        return f"{self.name} heilt {charakter.name} um {self.heilung} Leben."


if __name__ == "__main__":
    held = Charakter("Kael")
    print(held.status())
    print(Gift("Nachtschatten", 35).verwenden(held))
    print(held.status())
    print(Trank("Kraeutertrank", 20).verwenden(held))
    print(held.status())
