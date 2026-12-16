"""Kapitel 12 · Aufgabe 4 (A) – Basisklasse Kreatur, vier Unterklassen und rundenbasierter Kampf.

>>> drache = Drache("Pyra")
>>> goblin = Goblin("Grok")
>>> gewinner = simuliere_kampf(drache, goblin, mit_ausgabe=False)
>>> gewinner.name
'Pyra'
>>> goblin.ist_lebendig()
False
"""


class Kreatur:
    """Basisklasse für alle kämpfenden Kreaturen."""

    def __init__(self, name: str, leben: int, angriff: int, verteidigung: int) -> None:
        self.name = name
        self.leben = leben
        self.angriff = angriff
        self.verteidigung = verteidigung

    def ist_lebendig(self) -> bool:
        """Prüft, ob die Kreatur noch mehr als 0 Lebenspunkte besitzt."""
        return self.leben > 0

    def angreifen(self, ziel: "Kreatur") -> int:
        """Berechnet den effektiven Schaden (mindestens 1) und zieht ihn ab."""
        # Mindestens 1 Schaden verhindert Endlosschleifen bei hoher Verteidigung
        schaden = max(1, self.angriff - ziel.verteidigung)
        ziel.leben = max(0, ziel.leben - schaden)
        return schaden


# Vier spezialisierte Unterklassen mit eigenen Startwerten via super().__init__()
class Drache(Kreatur):
    """Sehr hohe Lebenspunkte und starker Angriff."""

    def __init__(self, name: str = "Drache") -> None:
        super().__init__(name, leben=170, angriff=30, verteidigung=11)


class Goblin(Kreatur):
    """Geringere Lebenspunkte, aber wendiger Schnellangriff."""

    def __init__(self, name: str = "Goblin") -> None:
        super().__init__(name, leben=65, angriff=15, verteidigung=4)


class Elf(Kreatur):
    """Ausgewogene Werte mit solider Verteidigung."""

    def __init__(self, name: str = "Elf") -> None:
        super().__init__(name, leben=100, angriff=21, verteidigung=8)


class Zauberer(Kreatur):
    """Hoher Angriff bei niedriger Verteidigung."""

    def __init__(self, name: str = "Zauberer") -> None:
        super().__init__(name, leben=85, angriff=27, verteidigung=5)


def simuliere_kampf(k1: Kreatur, k2: Kreatur, mit_ausgabe: bool = True) -> Kreatur:
    """Lässt zwei Kreaturen abwechselnd kämpfen, bis eine 0 Leben erreicht."""
    runde = 1
    angreifer, verteidiger = k1, k2

    # Abwechselnde Runden, solange beide Kreaturen noch leben
    while k1.ist_lebendig() and k2.ist_lebendig():
        schaden = angreifer.angreifen(verteidiger)
        if mit_ausgabe:
            print(
                f"Runde {runde}: {angreifer.name} trifft {verteidiger.name} "
                f"fuer {schaden} Schaden (Restleben: {verteidiger.leben})."
            )
        angreifer, verteidiger = verteidiger, angreifer
        runde += 1

    sieger = k1 if k1.ist_lebendig() else k2
    if mit_ausgabe:
        print(f"Sieger: {sieger.name} mit {sieger.leben} verbleibenden Lebenspunkten.")
    return sieger


if __name__ == "__main__":
    simuliere_kampf(Elf("Sylva"), Zauberer("Orin"))
