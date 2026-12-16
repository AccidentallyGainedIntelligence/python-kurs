"""Kapitel 12 · Theorie 4 (A) – Polymorphie: Methodenüberschreibung (Override) & Default-Overload.

>>> [f.geraeusch() for f in (Auto(), Fahrrad())]
['Auto: Motor startet', 'Fahrrad: Klingel laeutet']
>>> addiere_flexibel(3, 4)
7
>>> addiere_flexibel(3, 4, 5)
12
"""


class Fahrzeug:
    """Basisklasse mit gemeinsamer Schnittstelle ``geraeusch()``."""

    def geraeusch(self) -> str:
        return "Allgemeines Fahrzeuggeraeusch"


# Beide Unterklassen überschreiben (Override) dieselbe Methode geraeusch()
class Auto(Fahrzeug):
    """Überschreibt (Override) die Methode ``geraeusch()``."""

    def geraeusch(self) -> str:
        return "Auto: Motor startet"


class Fahrrad(Fahrzeug):
    """Überschreibt (Override) dieselbe Methode mit anderem Verhalten."""

    def geraeusch(self) -> str:
        return "Fahrrad: Klingel laeutet"


# Überladungs-ähnliches Verhalten in Python über Standard-Übergabeparameter
def addiere_flexibel(a: int, b: int, c: int = 0) -> int:
    """Überladungs-ähnliches Verhalten in Python per Default-Parameter."""
    return a + b + c


if __name__ == "__main__":
    for fahrzeug in (Auto(), Fahrrad()):
        print(fahrzeug.geraeusch())
    print("addiere_flexibel(3, 4):", addiere_flexibel(3, 4))
    print("addiere_flexibel(3, 4, 5):", addiere_flexibel(3, 4, 5))
