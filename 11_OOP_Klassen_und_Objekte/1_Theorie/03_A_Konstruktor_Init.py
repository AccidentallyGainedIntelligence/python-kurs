"""Kapitel 11 · Theorie 3 (A) – Der Konstruktor __init__ und Standard-Übergabeparameter.

>>> auto_neu = Auto("Ford", "Blau")
>>> (auto_neu.hersteller, auto_neu.farbe, auto_neu.kilometerstand)
('Ford', 'Blau', 0)
>>> auto_gebraucht = Auto("BMW", "Schwarz", kilometerstand=45000)
>>> auto_gebraucht.fahren(250)
45250
>>> unsicher = AutoOhneKonstruktor()
>>> try:
...     unsicher.fahren(10)
... except AttributeError:
...     "AttributeError abgefangen"
'AttributeError abgefangen'
"""


# Best Practice: Alle Pflichtattribute direkt im Konstruktor __init__ setzen
class Auto:
    """Saubere Klasse mit Konstruktor und Standard-Übergabeparameter."""

    def __init__(self, hersteller: str, farbe: str, kilometerstand: int = 0) -> None:
        self.hersteller: str = hersteller
        self.farbe: str = farbe
        self.kilometerstand: int = kilometerstand

    def fahren(self, strecke: int) -> int:
        """Erhöht den Kilometerstand um ``strecke`` und gibt den neuen Stand zurück."""
        self.kilometerstand += strecke
        return self.kilometerstand


# Gegenbeispiel: Späte Initialisierung per Zusatzmethode führt leicht zu AttributeError
class AutoOhneKonstruktor:
    """Negativbeispiel: Attribute entstehen erst nach manuellem Aufruf von ``starten``."""

    def starten(self, km: int = 0) -> None:
        """Setzt ``kilometerstand`` verspätet – riskant, falls der Aufruf vergessen wird."""
        self.kilometerstand: int = km

    def fahren(self, strecke: int) -> int:
        """Scheitert mit ``AttributeError``, wenn ``starten()`` vorher nicht lief."""
        self.kilometerstand += strecke
        return self.kilometerstand


if __name__ == "__main__":
    neuwagen = Auto("Ford", "Blau")
    gebrauchtwagen = Auto("BMW", "Schwarz", kilometerstand=45000)

    print(f"Neuwagen: {neuwagen.hersteller} ({neuwagen.farbe}), {neuwagen.kilometerstand} km")
    print(f"Gebraucht: {gebrauchtwagen.hersteller} ({gebrauchtwagen.farbe}), {gebrauchtwagen.kilometerstand} km")

    riskantes_auto = AutoOhneKonstruktor()
    try:
        riskantes_auto.fahren(50)
    except AttributeError as fehler:
        print("Erwarteter Fehler ohne Konstruktor:", fehler)
