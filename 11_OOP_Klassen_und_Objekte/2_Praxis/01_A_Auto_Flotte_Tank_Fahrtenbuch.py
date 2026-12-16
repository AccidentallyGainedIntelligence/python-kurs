"""Kapitel 11 · Aufgaben 1–4 (A) – Klassen Auto (Tank, Fahrtenbuch, >) und Flotte.

>>> vw = Auto("VW", "Silber", kilometerstand=15000, tankinhalt=0.0, verbrauch_pro_100km=6.5)
>>> skoda = Auto("Skoda", "Blau", kilometerstand=9500, tankinhalt=12.0, verbrauch_pro_100km=5.0)
>>> vw.fahren(100, mit_ausgabe=False)
False
>>> vw.tanken(25.0)
25.0
>>> vw.verbrauch_berechnen(100)
6.5
>>> vw.fahren(100, mit_ausgabe=False)
True
>>> (vw.kilometerstand, vw.tankinhalt)
(15100.0, 18.5)
>>> vw.zeige_fahrtenbuch(mit_ausgabe=False)
['100 km gefahren']
>>> vw > skoda
True
>>> str(vw)
'VW (Silber) – 15100.0 km, Tank: 18.50 L'
>>> flotte = Flotte()
>>> flotte.hinzufuegen(vw)
>>> flotte.hinzufuegen(skoda)
>>> flotte.gesamtkilometer()
24600.0
"""


class Auto:
    """Modelliert ein Fahrzeug mit Tankverwaltung, Verbrauch, Vergleich und Fahrtenbuch."""

    def __init__(
        self,
        marke: str,
        farbe: str,
        kilometerstand: float = 0.0,
        tankinhalt: float = 0.0,
        verbrauch_pro_100km: float = 6.0,
    ) -> None:
        self.marke: str = marke
        self.farbe: str = farbe
        self.kilometerstand: float = float(kilometerstand)
        self.tankinhalt: float = float(tankinhalt)
        self.verbrauch_pro_100km: float = float(verbrauch_pro_100km)
        # Jedes Auto erhält im Konstruktor seine eigene Fahrtenbuch-Liste
        self.fahrtenbuch: list[str] = []

    def tanken(self, liter: float) -> float:
        """Füllt den Tank um ``liter`` auf und liefert den neuen Tankinhalt zurück."""
        if liter <= 0:
            raise ValueError("Die Tankmenge muss größer als 0 Liter sein.")
        self.tankinhalt = round(self.tankinhalt + liter, 2)
        return self.tankinhalt

    def verbrauch_berechnen(self, km: float) -> float:
        """Berechnet den Kraftstoffverbrauch in Litern für die Strecke ``km``."""
        if km < 0:
            raise ValueError("Die Strecke darf nicht negativ sein.")
        return round((self.verbrauch_pro_100km / 100.0) * km, 2)

    def fahren(self, km: float, mit_ausgabe: bool = True) -> bool:
        """Fährt ``km`` Kilometer, falls genügend Kraftstoff im Tank ist."""
        if km <= 0:
            if mit_ausgabe:
                print("Fehler: Die gefahrene Strecke muss größer als 0 km sein.")
            return False

        # Tankstand und benötigten Verbrauch vor der Fahrt prüfen
        if self.tankinhalt <= 0:
            if mit_ausgabe:
                print(f"Fehler ({self.marke}): Tank ist leer! Bitte zuerst tanken.")
            return False

        benoetigter_sprit = self.verbrauch_berechnen(km)
        if benoetigter_sprit > self.tankinhalt:
            if mit_ausgabe:
                print(
                    f"Fehler ({self.marke}): Nicht genug Kraftstoff für {km} km "
                    f"(benötigt: {benoetigter_sprit:.2f} L, vorhanden: {self.tankinhalt:.2f} L)."
                )
            return False

        self.kilometerstand = round(self.kilometerstand + km, 2)
        self.tankinhalt = round(self.tankinhalt - benoetigter_sprit, 2)
        km_text = f"{int(km)}" if float(km).is_integer() else f"{km}"
        self.fahrtenbuch.append(f"{km_text} km gefahren")
        return True

    def zeige_fahrtenbuch(self, mit_ausgabe: bool = True) -> list[str]:
        """Gibt alle Einträge des Fahrtenbuchs aus und liefert eine Kopie der Liste."""
        if mit_ausgabe:
            if not self.fahrtenbuch:
                print(f"Fahrtenbuch ({self.marke}): noch keine Einträge.")
            else:
                print(f"Fahrtenbuch ({self.marke}):")
                for eintrag in self.fahrtenbuch:
                    print(f"  - {eintrag}")
        return list(self.fahrtenbuch)

    def anzeigen_info(self) -> str:
        """Liefert eine kompakte Statusbeschreibung dieses Fahrzeugs."""
        return (
            f"{self.marke} ({self.farbe}) – {self.kilometerstand} km, "
            f"Tank: {self.tankinhalt:.2f} L"
        )

    def __str__(self) -> str:
        return self.anzeigen_info()

    # Vergleichsoperator (>) anhand des Kilometerstands
    def __gt__(self, other: object) -> bool:
        """Vergleicht zwei ``Auto``-Objekte anhand ihres Kilometerstands (``>``)."""
        if not isinstance(other, Auto):
            return NotImplemented
        return self.kilometerstand > other.kilometerstand


class Flotte:
    """Verwaltet mehrere ``Auto``-Instanzen und berechnet gemeinsame Kennzahlen."""

    def __init__(self) -> None:
        self.fahrzeuge: list[Auto] = []

    def hinzufuegen(self, auto: Auto) -> None:
        """Nimmt ein ``Auto``-Objekt in die Flotte auf."""
        if not isinstance(auto, Auto):
            raise TypeError("In die Flotte dürfen nur Auto-Objekte aufgenommen werden.")
        self.fahrzeuge.append(auto)

    def gesamtkilometer(self) -> float:
        """Summiert die Kilometerstände aller Fahrzeuge in der Flotte."""
        return round(sum(fahrzeug.kilometerstand for fahrzeug in self.fahrzeuge), 2)

    def anzeigen(self) -> str:
        """Liefert eine mehrzeilige Übersicht über alle Fahrzeuge und die Gesamtkilometer."""
        zeilen = [str(fahrzeug) for fahrzeug in self.fahrzeuge]
        zeilen.append(f"Gesamtkilometer der Flotte: {self.gesamtkilometer()} km")
        return "\n".join(zeilen)


if __name__ == "__main__":
    vw = Auto("VW", "Silber", kilometerstand=15000, tankinhalt=0.0, verbrauch_pro_100km=6.5)
    skoda = Auto("Skoda", "Blau", kilometerstand=9500, tankinhalt=12.0, verbrauch_pro_100km=5.0)

    vw.fahren(100)
    vw.tanken(25.0)
    vw.fahren(100)
    vw.fahren(60)
    vw.zeige_fahrtenbuch()

    print(f"Hat der {vw.marke} mehr Kilometer als der {skoda.marke}?", vw > skoda)

    flotte = Flotte()
    flotte.hinzufuegen(vw)
    flotte.hinzufuegen(skoda)
    print("\n" + flotte.anzeigen())
