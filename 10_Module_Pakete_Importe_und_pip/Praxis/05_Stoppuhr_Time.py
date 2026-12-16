"""Kapitel 10 – Praxisaufgabe 5: Stoppuhr mit ``time.time()``.

Aufgabenstellung:
Entwickle eine einfache Stoppuhr mit Start-, Stopp- und Reset-Funktion auf Basis
von ``time.time()`` aus dem Standardmodul ``time`` (bedienbar über die Konsole
oder testbar per Zeitstempel).

>>> uhr = Stoppuhr()
>>> uhr.start(jetzt=200.0)
>>> round(uhr.aktuelle_sekunden(jetzt=204.25), 2)
4.25
>>> round(uhr.stopp(jetzt=206.5), 2)
6.5
>>> uhr.reset()
>>> uhr.aktuelle_sekunden(jetzt=215.0)
0.0
>>> formatiere_dauer(185.6)
'03:05.60'
"""

import time


class Stoppuhr:
    """Einfache, praezise Stoppuhr auf Basis von ``time.time()``.

    Der optionale Parameter ``jetzt`` erlaubt es, feste Zeitstempel fuer
    schnelle, zuverlaessige Doctests ohne echtes Warten zu uebergeben.
    """

    def __init__(self) -> None:
        self._startzeit: float | None = None
        self._gespeicherte_sekunden: float = 0.0

    def start(self, jetzt: float | None = None) -> None:
        """Startet oder setzt die Zeitmessung fort."""
        if self._startzeit is None:
            self._startzeit = time.time() if jetzt is None else jetzt

    def stopp(self, jetzt: float | None = None) -> float:
        """Haelt die Stoppuhr an und gibt die gesamte gemessene Zeit zurueck."""
        if self._startzeit is not None:
            aktuell = time.time() if jetzt is None else jetzt
            self._gespeicherte_sekunden += max(0.0, aktuell - self._startzeit)
            self._startzeit = None
        return self._gespeicherte_sekunden

    def reset(self) -> None:
        """Setzt die Stoppuhr vollstaendig auf 0.0 Sekunden zurueck."""
        self._startzeit = None
        self._gespeicherte_sekunden = 0.0

    def aktuelle_sekunden(self, jetzt: float | None = None) -> float:
        """Gibt die aktuell aufgelaufene Zeit in Sekunden zurueck."""
        if self._startzeit is None:
            return self._gespeicherte_sekunden
        aktuell = time.time() if jetzt is None else jetzt
        return self._gespeicherte_sekunden + max(0.0, aktuell - self._startzeit)


def formatiere_dauer(sekunden: float) -> str:
    """Formatiert Sekunden lesbar als ``MM:SS.HH``."""
    minuten = int(sekunden // 60)
    rest = sekunden % 60
    return f"{minuten:02d}:{rest:05.2f}"


def starte_cli_stoppuhr() -> None:
    """Interaktive Kommandozeilen-Steuerung (start, stopp, zeit, reset, ende)."""
    uhr = Stoppuhr()
    print("Stoppuhr bereit. Befehle: start, stopp, zeit, reset, ende")
    while True:
        befehl = input("> ").strip().lower()
        if befehl == "start":
            uhr.start()
            print("Stoppuhr gestartet.")
        elif befehl == "stopp":
            dauer = uhr.stopp()
            print("Gestoppt bei:", formatiere_dauer(dauer))
        elif befehl == "zeit":
            print("Aktuelle Zeit:", formatiere_dauer(uhr.aktuelle_sekunden()))
        elif befehl == "reset":
            uhr.reset()
            print("Stoppuhr zurueckgesetzt (00:00.00).")
        elif befehl in ("ende", "quit", "q"):
            break
        else:
            print("Unbekannter Befehl. Nutze: start, stopp, zeit, reset, ende")


if __name__ == "__main__":
    demo = Stoppuhr()
    demo.start()
    time.sleep(0.05)
    gemessen = demo.stopp()
    print("Kurzer Selbsttest:", formatiere_dauer(gemessen))
