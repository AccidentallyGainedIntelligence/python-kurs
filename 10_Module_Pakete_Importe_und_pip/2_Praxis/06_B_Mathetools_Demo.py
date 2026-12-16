"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 10 · PRAXISAUFGABE 6
  Eigenes lokales Modul `mathetools.py` sauber importieren und nutzen
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Unser selbst geschriebenes Modul `mathetools.py` per `import mathetools`
     einbinden und alle sechs Geometrie-Funktionen aufrufen.
  2. Verstehen, wie `sys.path.insert(0, _ORDNER)` dafür sorgt, dass der Import
     auch bei Aufrufen aus einem anderen Arbeitsverzeichnis zuverlässig klappt.

Aufgabenstellung:
Lege ein eigenes lokales Modul `mathetools.py` mit Funktionen für Fläche und
Umfang von Kreis, Rechteck und Dreieck an. Importiere dieses Modul im
Hauptprogramm (`00_B_Alle_Aufgaben.py`) und teste alle Berechnungen an
konkreten Beispielmaßen.

So arbeiten Hauptskript und eigenes Modul zusammen:

  06_B_Mathetools_Demo.py  ──import mathetools──▶  mathetools.py
        │                                             ├── kreis_flaeche / kreis_umfang
        │                                             ├── rechteck_flaeche / rechteck_umfang
        └─ ruft Funktionen mit Beispielmaßen auf      └── dreieck_flaeche / dreieck_umfang

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  import     │ Lädt unser lokales Modul `mathetools.py` und stellt dessen
  mathetools │ Funktionen unter dem Namensraum `mathetools.<name>` bereit.

  sys.path   │ Suchpfad-Liste von Python – wir fügen den Ordner dieser Datei
             │ hinzu, damit `mathetools.py` auch bei `python3 -m doctest`
             │ aus fremden Verzeichnissen gefunden wird.

Automatische Beispieltests (Doctests):
>>> daten = berechne_beispiele()
>>> round(daten["kreis_flaeche"], 2)
78.54
>>> daten["rechteck_umfang"]
28.0
>>> daten["dreieck_flaeche"]
30.0
"""

import os
import sys


# ──────────────────────────────────────────────────────────────────────────────
#  1 · SUCHPFAD ABSICHERN UND `mathetools.py` IMPORTIEREN
# ──────────────────────────────────────────────────────────────────────────────
#  Sicherstellen, dass `mathetools.py` im selben Ordner auch bei Aufruf aus
#  einem anderen Arbeitsverzeichnis (z. B. `python3 -m doctest ...`) sauber
#  gefunden wird.

_ORDNER = os.path.dirname(os.path.abspath(__file__))
if _ORDNER not in sys.path:
    sys.path.insert(0, _ORDNER)

import mathetools


# ──────────────────────────────────────────────────────────────────────────────
#  2 · ALLE SECHS GEOMETRIE-FUNKTIONEN AN BEISPIELMASSEN TESTEN
# ──────────────────────────────────────────────────────────────────────────────
#  Wir bündeln die sechs Ergebnisse für Kreis (r=5), Rechteck (6x8) und
#  rechtwinkliges Dreieck (5, 12, 13) übersichtlich in einem Dictionary.

def berechne_beispiele() -> dict[str, float]:
    """Nutzt alle sechs Funktionen aus ``mathetools`` fuer konkrete Beispielmasse."""
    return {
        "kreis_flaeche": mathetools.kreis_flaeche(5),
        "kreis_umfang": mathetools.kreis_umfang(5),
        "rechteck_flaeche": mathetools.rechteck_flaeche(6, 8),
        "rechteck_umfang": mathetools.rechteck_umfang(6, 8),
        "dreieck_flaeche": mathetools.dreieck_flaeche(5, 12, 13),
        "dreieck_umfang": mathetools.dreieck_umfang(5, 12, 13),
    }


# ──────────────────────────────────────────────────────────────────────────────
#  3 · LIVE-AUSGABE IM TERMINAL
# ──────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    werte = berechne_beispiele()
    print("=== Demo mathetools.py ===")
    print(f"Kreis (r=5):         Flaeche = {werte['kreis_flaeche']:.2f}, Umfang = {werte['kreis_umfang']:.2f}")
    print(f"Rechteck (6x8):      Flaeche = {werte['rechteck_flaeche']:.2f}, Umfang = {werte['rechteck_umfang']:.2f}")
    print(f"Dreieck (5, 12, 13): Flaeche = {werte['dreieck_flaeche']:.2f}, Umfang = {werte['dreieck_umfang']:.2f}")


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Klare Aufgabenteilung durch eigene Module:
#     Mathematische Formeln liegen zentral in `mathetools.py` und lassen sich
#     in beliebig vielen Skripten per `import mathetools` wiederverwenden.
#
#  2. Dateiname = Modulname:
#     Für `import mathetools` muss die Datei exakt `mathetools.py` heißen
#     (ohne führende Ziffern oder Leerzeichen).
#
# ══════════════════════════════════════════════════════════════════════════════
