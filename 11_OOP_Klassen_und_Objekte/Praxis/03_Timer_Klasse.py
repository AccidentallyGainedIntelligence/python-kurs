"""Kapitel 11 – Aufgabe 6: Klasse ``Timer`` mit dem ``time``-Modul.

Aufgabenstellung:
Implementieren Sie eine Klasse ``Timer`` mit den Attributen Startzeit, Endzeit
und Dauer sowie den Methoden ``start()``, ``stop()`` und
``dauer_berechnen()``. Nutzen Sie das Standardmodul ``time`` und definieren Sie
``__str__`` für eine formatierte Sekundenausgabe (z. B. ``Dauer: 3.75 Sekunden``).

>>> timer = Timer()
>>> str(timer)
'Timer noch nicht gestoppt.'
>>> _ = timer.start(zeitstempel=200.0)
>>> timer.stop(zeitstempel=203.75)
3.75
>>> str(timer)
'Dauer: 3.75 Sekunden'
"""

# =============================================================================
# KERNTHEMA: STANDARDMODUL `time`, ZUSTANDSÜBERGÄNGE & TESTBARKEIT
# -----------------------------------------------------------------------------
# Praxisbezug:
# Zeitmessungen (z. B. für Datenbankabfragen, Schnittstellen-Aufrufe oder
# Stoppuhren) kapselt man in einer eigenen Klasse.
#
# Wichtig für professionelle Softwaretests (und Doctests):
# Echte Echtzeit (`time.time()`) liefert bei jedem Lauf minimal andere Werte.
# Über den optionalen Übergabeparameter `zeitstempel` lassen sich sowohl echte
# Messungen (Standard: `None` -> `time.time()`) als auch exakt wiederholbare
# automatische Tests durchführen, ohne im Test warten (`time.sleep`) zu müssen.
# =============================================================================

import time


class Timer:
    """Misst eine Zeitspanne über ``start()``, ``stop()`` und ``dauer_berechnen()``."""

    def __init__(self) -> None:
        # Anfangszustand: Noch keine Messung gestartet -> alle Werte sind None.
        self.startzeit: float | None = None
        self.endzeit: float | None = None
        self.dauer: float | None = None

    def start(self, zeitstempel: float | None = None) -> float:
        """Startet die Zeitmessung und setzt vorherige Ergebnisse zurück."""
        # Ohne Test-Zeitstempel wird die aktuelle Systemzeit über time.time() gelesen.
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
        # Kontrollstruktur: Explizit `is not None` prüfen (nicht `if self.dauer`),
        # damit auch eine echte Dauer von exakt 0.00 Sekunden korrekt ausgegeben wird!
        if self.dauer is not None:
            return f"Dauer: {self.dauer:.2f} Sekunden"
        return "Timer noch nicht gestoppt."


if __name__ == "__main__":
    # 1. Deterministische Demonstration (ohne Wartezeit):
    test_timer = Timer()
    test_timer.start(zeitstempel=2000.0)
    test_timer.stop(zeitstempel=2003.75)
    print("Deterministischer Test:", test_timer)

    # 2. Kurze echte Echtzeit-Messung mit dem time-Modul (0,2 Sekunden):
    live_timer = Timer()
    live_timer.start()
    time.sleep(0.2)
    live_timer.stop()
    print("Echte Kurz-Messung:    ", live_timer)
