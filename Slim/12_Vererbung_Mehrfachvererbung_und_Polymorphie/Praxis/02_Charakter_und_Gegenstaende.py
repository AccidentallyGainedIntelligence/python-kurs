"""Kapitel 12 – Aufgabe 2: ``Charakter``, ``Gegenstand``, ``Gift`` und ``Trank``. (Slim)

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
    """Repraesentiert eine Spielfigur mit Name und Lebenspunkten."""

    def __init__(self, name: str, leben: int = 100) -> None:
        self.name = name
        self.leben = leben

    def status(self) -> str:
        """Gibt den aktuellen Lebensstatus als Zeichenkette zurueck."""
        return f"{self.name} hat noch {self.leben} Leben."


class Gegenstand:
    """Basisklasse fuer verwendbare Gegenstaende."""

    def __init__(self, name: str) -> None:
        self.name = name

    def verwenden(self, charakter: Charakter) -> str:
        """Platzhalter-Methode fuer Unterklassen."""
        return f"{self.name} hat keine Wirkung auf {charakter.name}."


class Gift(Gegenstand):
    """Unterklasse von ``Gegenstand``: reduziert Lebenspunkte (nicht unter 0)."""

    def __init__(self, name: str, schaden: int) -> None:
        super().__init__(name)
        self.schaden = schaden

    def verwenden(self, charakter: Charakter) -> str:
        charakter.leben = max(0, charakter.leben - self.schaden)
        return f"{self.name} fuegt {charakter.name} {self.schaden} Schaden zu."


class Trank(Gegenstand):
    """Unterklasse von ``Gegenstand``: erhoeht die Lebenspunkte des Charakters."""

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
