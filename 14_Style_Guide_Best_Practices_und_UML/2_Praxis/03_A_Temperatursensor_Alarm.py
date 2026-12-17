"""Kapitel 14 · Praxis Aufgabe 3 (A) – Zustandsautomat für einen Temperatursensor mit Alarm.

Aufgabenstellung:
Setze Szenario 3 als Klasse ``TemperaturWaechter`` mit den Zuständen
``"NORMAL"`` (< 75 °C), ``"WARNUNG"`` (75 bis 90 °C) und ``"ALARM"`` (> 90 °C)
um. Der Alarm bleibt per Selbsthaltung aktiv, bis die Temperatur wieder unter
80 °C fällt UND ``quittieren()`` aufgerufen wird.

>>> sensor = TemperaturWaechter(start_temperatur_c=22.0)
>>> sensor.zustand
'NORMAL'
>>> sensor.messwert_verarbeiten(75.0)
'WARNUNG'
>>> sensor.messwert_verarbeiten(90.0)
'WARNUNG'
>>> sensor.messwert_verarbeiten(91.5)
'ALARM'
>>> sensor.messwert_verarbeiten(82.0)
'ALARM'
>>> sensor.quittieren()
'ALARM'
>>> sensor.messwert_verarbeiten(78.0)
'ALARM'
>>> sensor.quittieren()
'WARNUNG'
>>> sensor.messwert_verarbeiten(68.0)
'NORMAL'
"""


class TemperaturWaechter:
    """Überwacht Temperaturmesswerte mit Vorwarnung, Alarm und Selbsthaltung."""

    NORMAL = "NORMAL"
    WARNUNG = "WARNUNG"
    ALARM = "ALARM"

    WARNUNG_AB_C = 75.0
    ALARM_UEBER_C = 90.0
    QUITTIERUNG_UNTER_C = 80.0

    def __init__(self, start_temperatur_c: float = 22.0) -> None:
        """Initialisiert den Wächter und bewertet direkt die Starttemperatur."""
        self.aktuelle_temperatur_c: float = float(start_temperatur_c)
        self.zustand: str = self.NORMAL
        self.messwert_verarbeiten(start_temperatur_c)

    def messwert_verarbeiten(self, temperatur_c: float) -> str:
        """Verarbeitet einen neuen Temperaturwert in Grad Celsius."""
        self.aktuelle_temperatur_c = float(temperatur_c)

        # Selbsthaltung: Ein aktiver Alarm verschwindet nicht von selbst
        if self.zustand == self.ALARM:
            return self.zustand

        if self.aktuelle_temperatur_c > self.ALARM_UEBER_C:
            self.zustand = self.ALARM
        elif self.aktuelle_temperatur_c >= self.WARNUNG_AB_C:
            self.zustand = self.WARNUNG
        else:
            self.zustand = self.NORMAL
        return self.zustand

    def quittieren(self) -> str:
        """Hebt den Alarm auf, sobald die Temperatur unter 80 °C gefallen ist."""
        if self.zustand != self.ALARM:
            return self.zustand

        if self.aktuelle_temperatur_c < self.QUITTIERUNG_UNTER_C:
            if self.aktuelle_temperatur_c >= self.WARNUNG_AB_C:
                self.zustand = self.WARNUNG
            else:
                self.zustand = self.NORMAL
        return self.zustand


if __name__ == "__main__":
    waechter = TemperaturWaechter(start_temperatur_c=24.0)
    for wert in (60.0, 78.0, 94.0, 82.0, 72.0):
        print(f"Messwert {wert:5.1f} °C -> Zustand:", waechter.messwert_verarbeiten(wert))
    print("Quittierung bei 72.0 °C -> Zustand:", waechter.quittieren())
