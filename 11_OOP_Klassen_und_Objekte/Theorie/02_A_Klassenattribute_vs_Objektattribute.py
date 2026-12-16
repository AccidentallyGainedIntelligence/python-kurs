"""Kapitel 11 · Theorie 2 (A) – Klassenattribute vs. Instanzattribute und Methoden mit self.

>>> a1 = AutoMitFallstrick()
>>> a2 = AutoMitFallstrick()
>>> a1.passagiere.append("Tom")
>>> a2.passagiere
['Tom']
>>> s1 = AutoSauber("BMW")
>>> s2 = AutoSauber("Audi")
>>> s1.einsteigen("Lisa")
>>> s1.passagiere
['Lisa']
>>> s2.passagiere
[]
>>> AutoSauber.anzahl_raeder
4
"""


# Negativbeispiel: Veränderliche Liste als Klassenattribut wird geteilt
class AutoMitFallstrick:
    """Zeigt den Fehler einer veränderlichen Liste als Klassenattribut."""

    passagiere: list[str] = []


# Positivbeispiel: Gemeinsames Klassenattribut, individuelle Instanzattribute in __init__
class AutoSauber:
    """Trennt gemeinsame Klassenattribute sauber von eigenen Instanzattributen."""

    anzahl_raeder: int = 4

    def __init__(self, marke: str) -> None:
        self.marke: str = marke
        self.kilometerstand: int = 0
        self.passagiere: list[str] = []

    def fahren(self, strecke: int) -> None:
        """Erhöht den individuellen Kilometerstand dieser Instanz."""
        self.kilometerstand += strecke

    def einsteigen(self, name: str) -> None:
        """Fügt eine Person ausschließlich in die eigene Passagierliste ein."""
        self.passagiere.append(name)


if __name__ == "__main__":
    print("--- 1. Fallstrick: Veränderliches Klassenattribut ---")
    fehler_auto_1 = AutoMitFallstrick()
    fehler_auto_2 = AutoMitFallstrick()
    fehler_auto_1.passagiere.append("Tom")
    fehler_auto_1.passagiere.append("Lisa")
    print("fehler_auto_1.passagiere:", fehler_auto_1.passagiere)
    print("fehler_auto_2.passagiere:", fehler_auto_2.passagiere)

    print("\n--- 2. Saubere Lösung: Eigene Instanzattribute ---")
    bmw = AutoSauber("BMW")
    audi = AutoSauber("Audi")
    bmw.einsteigen("Anna")
    bmw.fahren(120)

    print(f"{bmw.marke}: {bmw.kilometerstand} km, Passagiere: {bmw.passagiere}, Räder: {bmw.anzahl_raeder}")
    print(f"{audi.marke}: {audi.kilometerstand} km, Passagiere: {audi.passagiere}, Räder: {audi.anzahl_raeder}")
