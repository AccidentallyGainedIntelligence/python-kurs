"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 14 · PRAXIS AUFGABE 3
  Temperaturwächter mit Vorwarnung, Alarm-Selbsthaltung und Quittierung
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Das Zustandsdiagramm aus Szenario 3 als Klasse ``TemperaturWaechter``
     sauber und schwellenwertgenau programmieren.
  2. Das Sicherheitsprinzip der Selbsthaltung (Latching) verstehen: Ein Alarm
     darf niemals unbemerkt verschwinden, nur weil ein Messwert kurz sinkt.
  3. Die doppelte Bedingung bei ``quittieren()`` umsetzen: Abkühlung unter
     80 °C UND ausdrückliche Freigabe durch den Bediener.

AUFGABENSTELLUNG:
  Implementiere eine Klasse ``TemperaturWaechter`` mit drei Zuständen:
  - ``"NORMAL"`` bei Temperaturen unter 75 °C,
  - ``"WARNUNG"`` von 75 °C bis einschließlich 90 °C,
  - ``"ALARM"`` strikt über 90 °C.
  - Sobald ``"ALARM"`` aktiv ist, bleibt er durch Selbsthaltung bestehen –
    auch wenn neue Messwerte wieder tiefer liegen.
  - Erst wenn die aktuelle Temperatur unter 80 °C liegt UND ``quittieren()``
    aufgerufen wird, endet der Alarm (bei 75 bis unter 80 °C in ``"WARNUNG"``,
    unter 75 °C direkt in ``"NORMAL"``).

Stell dir vor, wir überwachen einen Serverraum. Kurzzeitige Hitzespitzen über
90 °C dürfen nicht still wieder verschwinden, bevor jemand nachgesehen hat.
Genau diese Sicherheitslogik bildet unser Zustandsautomat ab:

  ┌──────────┐  75..90 °C   ┌───────────┐
  │  NORMAL  │ ───────────▶ │  WARNUNG  │
  └────▲─────┘ ◀─────────── └─────┬─────┘
       │         < 75 °C          │ > 90 °C
       │                          ▼
       │  quittieren()       ┌─────────┐
       │  [T < 75 °C]        │  ALARM  │ ◀── bleibt aktiv bei jedem Messwert!
       └──────────────────── └─────────┘
                                  │ quittieren() [75 <= T < 80 °C]
                                  └────────────────────────────────▶ WARNUNG

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  Selbsthaltung    │ Sicherheitsverhalten, bei dem ein Alarmzustand aktiv
                   │ bleibt, selbst wenn die ursprüngliche Ursache (Temperatur
                   │ über 90 °C) bereits wieder abgeklungen ist.

  Hysterese        │ Bewusster Abstand zwischen Auslöseschwelle (> 90 °C) und
                   │ Freigabeschwelle (< 80 °C), damit ein schwankender Sensor
                   │ nicht ständig zwischen Alarm und Normal hin- und herspringt.

  Quittierung      │ Bewusste Bestätigung durch einen Operator, dass der Alarm
                   │ gesehen und die Ursache geprüft wurde.

  float            │ Fließkommazahl in Python (z. B. ``91.5``), passend für
                   │ präzise Sensormesswerte mit Nachkommastellen.

Automatische Beispieltests (Doctests):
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


# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR LEGEN ZUSTÄNDE UND SCHWELLENWERTE ALS KONSTANTEN AN
# ──────────────────────────────────────────────────────────────────────────────
#  Alle drei Grenzwerte (75 °C, 90 °C und 80 °C für die Quittierung) stehen
#  benannt am Klassenanfang. So vermeiden wir „magische Zahlen“ mitten im Code.

class TemperaturWaechter:
    """Überwacht Temperaturmesswerte mit Vorwarnung, Alarm und Selbsthaltung."""

    NORMAL = "NORMAL"
    WARNUNG = "WARNUNG"
    ALARM = "ALARM"

    WARNUNG_AB_C = 75.0
    ALARM_UEBER_C = 90.0
    QUITTIERUNG_UNTER_C = 80.0

    # ──────────────────────────────────────────────────────────────────────────
    #  2 · KONSTRUKTOR: STARTTEMPERATUR DIREKT AUSWERTEN
    # ──────────────────────────────────────────────────────────────────────────
    #  Wir rufen sofort ``messwert_verarbeiten()`` auf. Sollte der Sensor schon
    #  bei 95 °C eingeschaltet werden, landet das Objekt ohne Umweg im ALARM.

    def __init__(self, start_temperatur_c: float = 22.0) -> None:
        """Initialisiert den Wächter und bewertet direkt die Starttemperatur."""
        self.aktuelle_temperatur_c: float = float(start_temperatur_c)
        self.zustand: str = self.NORMAL
        self.messwert_verarbeiten(start_temperatur_c)

    # ──────────────────────────────────────────────────────────────────────────
    #  3 · MESSWERTE VERARBEITEN (MIT SELBSTHALTUNG IM ALARMZUSTAND)
    # ──────────────────────────────────────────────────────────────────────────
    #  Die neue Temperatur merken wir uns immer. Steht der Automat jedoch schon
    #  auf ``ALARM``, verlassen wir die Methode sofort – erst eine erfolgreiche
    #  Quittierung darf den Alarm beenden.

    def messwert_verarbeiten(self, temperatur_c: float) -> str:
        """Verarbeitet einen neuen Temperaturwert in Grad Celsius."""
        self.aktuelle_temperatur_c = float(temperatur_c)

        if self.zustand == self.ALARM:
            return self.zustand

        if self.aktuelle_temperatur_c > self.ALARM_UEBER_C:
            self.zustand = self.ALARM
        elif self.aktuelle_temperatur_c >= self.WARNUNG_AB_C:
            self.zustand = self.WARNUNG
        else:
            self.zustand = self.NORMAL

        return self.zustand

    # ──────────────────────────────────────────────────────────────────────────
    #  4 · ALARM QUITTIEREN (NUR NACH ABKÜHLUNG UNTER 80 °C)
    # ──────────────────────────────────────────────────────────────────────────
    #  Hier greift die Hysterese: Solange noch 80 °C oder mehr gemessen werden,
    #  weist der Wächter die Quittierung ab und bleibt sicher in ``ALARM``.
    #  Unter 80 °C wechselt er sauber in ``WARNUNG`` (75..79,9 °C) oder
    #  ``NORMAL`` (unter 75 °C).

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


# ──────────────────────────────────────────────────────────────────────────────
#  5 · LIVE-SIMULATION IM TERMINAL
# ──────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    waechter = TemperaturWaechter(start_temperatur_c=24.0)
    for wert in (60.0, 78.0, 94.0, 82.0, 72.0):
        print(f"Messwert {wert:5.1f} °C -> Zustand:", waechter.messwert_verarbeiten(wert))
    print("Quittierung bei 72.0 °C -> Zustand:", waechter.quittieren())


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Exakte Grenzwerte prüfen (``>`` vs. ``>=``):
#     Bei „Alarm über 90 °C“ gehört exakt 90,0 °C noch zu ``WARNUNG``; erst
#     Werte strikt größer als 90,0 °C lösen ``ALARM`` aus.
#
#  2. Selbsthaltung im Zustandsautomaten:
#     Wenn ein Alarmzustand durch normale Messwerte nicht verlassen werden
#     darf, bildet eine explizite Zustandsprüfung am Methodenbeginn diese
#     Sicherheitsregel zuverlässig ab.
#
#  3. Keine magischen Zahlen im Code (Clean Code / PEP 8):
#     Benannte Konstanten wie ``WARNUNG_AB_C`` und ``QUITTIERUNG_UNTER_C``
#     machen Grenzwerte auf den ersten Blick verständlich und leicht wartbar.
#
# ══════════════════════════════════════════════════════════════════════════════
