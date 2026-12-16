"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 10 · PRAXISAUFGABE 5
  Stoppuhr mit `time.time()`, Zwischenzeiten und lesbarer `MM:SS.HH`-Ausgabe
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Mit `time.time()` Zeitdifferenzen in Sekunden berechnen und sauber über
     Start-, Stopp- und Reset-Zustände verwalten.
  2. Den optionalen Parameter `jetzt` als Test-Trick kennenlernen, mit dem wir
     Zeitmessungen im Doctest sofort prüfen können, ohne wirklich zu warten.
  3. Sekunden über Ganzzahldivision (`// 60`) und Modulo (`% 60`) in das
     klassische Stoppuhr-Format `MM:SS.HH` umwandeln.

Aufgabenstellung:
Entwickle eine einfache Stoppuhr mit Start-, Stopp- und Reset-Funktion auf Basis
von `time.time()` aus dem Standardmodul `time` (bedienbar über die Konsole
oder testbar per Zeitstempel).

So wechseln die Zustände unserer Stoppuhr:

  [Gestoppt: _startzeit = None] ──start()──▶ [Läuft: _startzeit = t0]
                ▲                                      │
                └────── stopp(): diff += (t1 - t0) ────┘

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  time.time()│ Liefert die aktuelle Systemzeit als Kommazahl in Sekunden seit
             │ dem 1. Januar 1970 (Unix-Zeitstempel).

  time.sleep │ Pausiert das Programm für eine angegebene Anzahl Sekunden (hier
             │ `0.05` Sekunden für den kurzen Selbsttest).

  class /    │ Eine Klasse bündelt Zustand (`_startzeit`, `_gespeicherte_...`)
  self       │ und passende Methoden (`start`, `stopp`, `reset`) in einem Objekt.

  // und %   │ `185.6 // 60` ergibt `3` volle Minuten; `185.6 % 60` ergibt die
             │ restlichen `5.6` Sekunden -> `"03:05.60"`.

Automatische Beispieltests (Doctests):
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


# ──────────────────────────────────────────────────────────────────────────────
#  1 · DIE STOPPUHR-KLASSE MIT START, STOPP, RESET UND ZWISCHENZEIT
# ──────────────────────────────────────────────────────────────────────────────
#  Weil `_gespeicherte_sekunden` die bereits gemessene Zeit festhält, können
#  wir die Uhr zwischendurch pausieren (`stopp()`) und später genau dort
#  weiterlaufen lassen (`start()`), bis `reset()` alles wieder auf `0.0` setzt.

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


# ──────────────────────────────────────────────────────────────────────────────
#  2 · FORMATIERUNG ALS `MM:SS.HH` UND KONSOLEN-STEUERUNG
# ──────────────────────────────────────────────────────────────────────────────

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


# ──────────────────────────────────────────────────────────────────────────────
#  3 · KURZER SELBSTTEST IM TERMINAL
# ──────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    demo = Stoppuhr()
    demo.start()
    time.sleep(0.05)
    gemessen = demo.stopp()
    print("Kurzer Selbsttest:", formatiere_dauer(gemessen))


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Zeitdifferenz statt absoluter Uhrzeit:
#     Eine Stoppuhr speichert den Start-Zeitstempel und berechnet bei Stopp
#     oder Abfrage die Differenz `aktuell - startzeit`.
#
#  2. Injizierbare Zeit (`jetzt=...`) für schnelle Tests:
#     Durch einen optionalen Zeitstempel-Parameter bleiben Zeitfunktionen ohne
#     langsame `time.sleep()`-Wartezeiten exakt und deterministisch testbar.
#
# ══════════════════════════════════════════════════════════════════════════════
