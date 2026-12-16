"""Kapitel 11 – Aufgaben 1 bis 4: Klassen ``Auto`` und ``Flotte``.

Aufgabenstellung:
1. Implementieren Sie eine Klasse ``Auto`` mit den Attributen Marke, Farbe und
   Kilometerstand sowie den Methoden ``fahren(km)`` und ``anzeigen_info()``
   (ergänzt durch ``__str__()``). Ergänzen Sie anschließend eine Klasse
   ``Flotte``, die mehrere Fahrzeuge verwaltet und deren Gesamtkilometer
   berechnet.
2. Ermöglichen Sie den Größenvergleich zweier Fahrzeuge über den ``>``-Operator
   anhand ihres Kilometerstands mithilfe der Dunder-Methode ``__gt__``.
3. Erweitern Sie ``Auto`` um einen Tankinhalt sowie die Methoden
   ``tanken(liter)`` und ``verbrauch_berechnen(km)``. Bei jeder Fahrt sinkt der
   Tankinhalt entsprechend; bei leerem oder unzureichendem Tank erscheint eine
   Fehlermeldung.
4. Ergänzen Sie jedes Fahrzeug um eine eigene Fahrtenbuch-Liste, die jede
   absolvierte Fahrt (z. B. ``100 km gefahren``) protokolliert und über eine
   Ausgabemethode vollständig anzeigt.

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

# =============================================================================
# KERNTHEMA: KLASSEN, INSTANZATTRIBUTE, KONSTRUKTOR, OPERATORÜBERLADUNG &
#            OBJEKTKOMPOSITION (FLOTTE VERWALTET AUTO-OBJEKTE)
# -----------------------------------------------------------------------------
# Praxisbezug:
# In Fuhrpark- oder Carsharing-Systemen wird jedes Fahrzeug als eigenes Objekt
# mit Zustand (Kilometerstand, Tankinhalt, Fahrtenbuch) und Verhalten (tanken,
# fahren) modelliert. Eine übergeordnete Verwaltungs-Klasse (hier: Flotte)
# bündelt beliebig viele Fahrzeug-Instanzen und berechnet Kennzahlen wie die
# Gesamtkilometer aller Fahrzeuge.
# =============================================================================


class Auto:
    """Modelliert ein Fahrzeug mit Tankverwaltung, Verbrauch, Vergleich und Fahrtenbuch."""

    # Konstruktor:
    # Legt alle Instanzattribute direkt bei der Objekterstellung an.
    # Wichtig: `self.fahrtenbuch = []` steht IM Konstruktor (Instanzattribut)
    # und NICHT auf Klassenebene, damit jedes Auto sein eigenes Fahrtenbuch hat!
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
        self.fahrtenbuch: list[str] = []

    def tanken(self, liter: float) -> float:
        """Füllt den Tank um ``liter`` auf und liefert den neuen Tankinhalt zurück."""
        # Kontrollstruktur: Ungültige (nicht positive) Tankmengen abweisen.
        if liter <= 0:
            raise ValueError("Die Tankmenge muss größer als 0 Liter sein.")
        self.tankinhalt = round(self.tankinhalt + liter, 2)
        return self.tankinhalt

    def verbrauch_berechnen(self, km: float) -> float:
        """Berechnet den Kraftstoffverbrauch in Litern für die Strecke ``km``."""
        if km < 0:
            raise ValueError("Die Strecke darf nicht negativ sein.")
        # Dreisatz: (Verbrauch pro 100 km / 100) * gefahrene Kilometer.
        return round((self.verbrauch_pro_100km / 100.0) * km, 2)

    def fahren(self, km: float, mit_ausgabe: bool = True) -> bool:
        """Fährt ``km`` Kilometer, falls genügend Kraftstoff im Tank ist.

        Rückgabewert:
        - ``True``, wenn die Fahrt durchgeführt wurde.
        - ``False``, wenn der Tank leer ist oder der Kraftstoff nicht reicht.
        """
        if km <= 0:
            if mit_ausgabe:
                print("Fehler: Die gefahrene Strecke muss größer als 0 km sein.")
            return False

        # Prüfung 1: Ist der Tank komplett leer?
        if self.tankinhalt <= 0:
            if mit_ausgabe:
                print(f"Fehler ({self.marke}): Tank ist leer! Bitte zuerst tanken.")
            return False

        # Prüfung 2: Reicht der aktuelle Tankinhalt für die geplante Strecke?
        benoetigter_sprit = self.verbrauch_berechnen(km)
        if benoetigter_sprit > self.tankinhalt:
            if mit_ausgabe:
                print(
                    f"Fehler ({self.marke}): Nicht genug Kraftstoff für {km} km "
                    f"(benötigt: {benoetigter_sprit:.2f} L, vorhanden: {self.tankinhalt:.2f} L)."
                )
            return False

        # Zustand des Objekts aktualisieren:
        self.kilometerstand = round(self.kilometerstand + km, 2)
        self.tankinhalt = round(self.tankinhalt - benoetigter_sprit, 2)

        # Einheitliche Darstellung ohne ".0" bei ganzen Kilometern im Fahrtenbuch:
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
        # Kopie zurückgeben, damit externe Aufrufer die interne Liste nicht versehentlich ändern.
        return list(self.fahrtenbuch)

    def anzeigen_info(self) -> str:
        """Liefert eine kompakte Statusbeschreibung dieses Fahrzeugs."""
        return (
            f"{self.marke} ({self.farbe}) – {self.kilometerstand} km, "
            f"Tank: {self.tankinhalt:.2f} L"
        )

    # Dunder-Methode für lesbare Ausgabe bei print(auto) und str(auto):
    def __str__(self) -> str:
        return self.anzeigen_info()

    # Dunder-Methode für den >-Operator (Aufgabe 2):
    def __gt__(self, other: object) -> bool:
        """Vergleicht zwei ``Auto``-Objekte anhand ihres Kilometerstands (``>``)."""
        if not isinstance(other, Auto):
            return NotImplemented
        return self.kilometerstand > other.kilometerstand


class Flotte:
    """Verwaltet mehrere ``Auto``-Instanzen und berechnet gemeinsame Kennzahlen."""

    def __init__(self) -> None:
        # Jede Flotte besitzt eine eigene Liste von Auto-Objekten (Komposition).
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

    # Fahrt mit leerem Tank -> Fehlermeldung:
    vw.fahren(100)

    # Tanken und anschließend fahren:
    vw.tanken(25.0)
    vw.fahren(100)
    vw.fahren(60)
    vw.zeige_fahrtenbuch()

    # Vergleich mit dem >-Operator (__gt__):
    print(f"Hat der {vw.marke} mehr Kilometer als der {skoda.marke}?", vw > skoda)

    # Flotte zusammenstellen und Gesamtkilometer ausgeben:
    flotte = Flotte()
    flotte.hinzufuegen(vw)
    flotte.hinzufuegen(skoda)
    print("\n" + flotte.anzeigen())
