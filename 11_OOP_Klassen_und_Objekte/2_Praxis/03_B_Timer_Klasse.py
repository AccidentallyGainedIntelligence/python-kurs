"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 11 · PRAXIS AUFGABE 6
  Eine Stoppuhr-Klasse (Timer) mit time-Modul und testbaren Zeitstempeln
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Eine Klasse Timer mit den Attributen startzeit, endzeit und dauer sowie
     den Methoden start(), stop() und dauer_berechnen() umsetzen.
  2. Verstehen, wie ein optionaler Parameter zeitstempel echte Messungen UND
     sofortige, wiederholbare Tests ohne Wartezeit ermöglicht.
  3. Den Unterschied zwischen "if self.dauer" und "if self.dauer is not None"
     bei einer Dauer von 0.00 Sekunden erkennen.

Stell dir vor, wir messen die Laufzeit einer Datenbankabfrage. Unser Timer
durchläuft dabei drei klare Zustände:

  ┌──────────────────┐   start()   ┌──────────────────┐   stop()   ┌──────────────────┐
  │ Bereit           │ ──────────> │ Läuft            │ ─────────> │ Gestoppt         │
  │ dauer = None     │             │ startzeit = ...  │            │ Dauer: 3.75 Sek. │
  └──────────────────┘             └──────────────────┘            └──────────────────┘

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  time.time()    │ Liefert den aktuellen Zeitstempel in Sekunden (Gleitkomma-
                 │ zahl seit dem 1. Januar 1970, der sogenannten Unix-Epoche).

  float | None   │ Typ-Hinweis: Das Attribut enthält entweder eine Kommazahl
                 │ oder None, solange noch kein Messwert vorliegt.

  is not None    │ Prüft gezielt, ob überhaupt ein Wert gesetzt wurde – wichtig,
                 │ weil "if self.dauer" bei 0.0 fälschlich False ergeben würde!

  RuntimeError   │ Passende Ausnahme für falsche Aufrufreihenfolge (z. B.
                 │ stop() aufrufen, bevor start() jemals gestartet wurde).

Automatische Beispieltests (Doctests):
>>> timer = Timer()
>>> str(timer)
'Timer noch nicht gestoppt.'
>>> _ = timer.start(zeitstempel=200.0)
>>> timer.stop(zeitstempel=203.75)
3.75
>>> str(timer)
'Dauer: 3.75 Sekunden'
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR LADEN DAS STANDARDMODUL "time"
# ──────────────────────────────────────────────────────────────────────────────

import time


# ──────────────────────────────────────────────────────────────────────────────
#  2 · WIR BAUEN DIE KLASSE "Timer" MIT KLAREN ZUSTANDSÜBERGÄNGEN
# ──────────────────────────────────────────────────────────────────────────────
#  Beim Erstellen sind alle Zeitfelder None. start() merkt sich den Startpunkt
#  und setzt alte Ergebnisse zurück; stop() sichert den Endpunkt und ruft
#  dauer_berechnen() auf.

class Timer:
    """Misst eine Zeitspanne über ``start()``, ``stop()`` und ``dauer_berechnen()``."""

    def __init__(self) -> None:
        self.startzeit: float | None = None
        self.endzeit: float | None = None
        self.dauer: float | None = None

    def start(self, zeitstempel: float | None = None) -> float:
        """Startet die Zeitmessung und setzt vorherige Ergebnisse zurück."""
        self.startzeit = time.time() if zeitstempel is None else float(zeitstempel)
        self.endzeit = None
        self.dauer = None
        return self.startzeit

    def stop(self, zeitstempel: float | None = None) -> float:
        """Beendet die Zeitmessung, berechnet die Dauer und gibt sie zurück."""
        if self.startzeit is None:
            raise RuntimeError("Der Timer muss zuerst mit start() gestartet werden.")

        self.endzeit = time.time() if zeitstempel is None else float(zeitstempel)
        return self.dauer_berechnen()

    def dauer_berechnen(self) -> float:
        """Berechnet die Differenz zwischen ``endzeit`` und ``startzeit`` in Sekunden."""
        if self.startzeit is None or self.endzeit is None:
            raise RuntimeError("Für die Berechnung müssen startzeit und endzeit gesetzt sein.")
        if self.endzeit < self.startzeit:
            raise ValueError("Die Endzeit darf nicht vor der Startzeit liegen.")

        self.dauer = round(self.endzeit - self.startzeit, 6)
        return self.dauer

    def __str__(self) -> str:
        """Formatierte Textausgabe im Stil ``Dauer: 3.75 Sekunden``."""
        if self.dauer is not None:
            return f"Dauer: {self.dauer:.2f} Sekunden"
        return "Timer noch nicht gestoppt."


# ──────────────────────────────────────────────────────────────────────────────
#  3 · DETERMINISTISCHER TEST UND ECHTE KURZ-MESSUNG IM TERMINAL
# ──────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    test_timer = Timer()
    test_timer.start(zeitstempel=2000.0)
    test_timer.stop(zeitstempel=2003.75)
    print("Deterministischer Test:", test_timer)

    live_timer = Timer()
    live_timer.start()
    time.sleep(0.2)
    live_timer.stop()
    print("Echte Kurz-Messung:    ", live_timer)


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Testbarkeit zeitabhängiger Klassen:
#     Ein optionaler Übergabeparameter (zeitstempel: float | None = None)
#     entkoppelt die Berechnungslogik von der Systemuhr und erlaubt schnelle,
#     deterministische Tests ohne time.sleep().
#
#  2. Explizite None-Prüfung:
#     Zahlenattribute mit möglichem Wert 0.0 immer mit "is not None" prüfen,
#     nicht mit "if self.dauer", da 0.0 im Wahrheitswert-Kontext False ist.
#
# ══════════════════════════════════════════════════════════════════════════════
