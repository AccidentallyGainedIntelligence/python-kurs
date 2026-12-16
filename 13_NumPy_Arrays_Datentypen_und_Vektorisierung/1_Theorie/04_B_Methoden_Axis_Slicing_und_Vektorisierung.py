"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 13 · THEORIE 4
  Auf Tabellen rechnen: axis=0 gegen axis=1 und schnelles Vektorisieren
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Sicher unterscheiden, wann axis=0 (Spalten-Ergebnis) und wann axis=1
     (Zeilen-Ergebnis) bei 2D-Tabellen eingesetzt wird.
  2. Typische Auswertungs-Methoden (.sum, .min, .max, .mean, .flatten)
     direkt auf einer Matrix anwenden können.
  3. Verstehen, was Vektorisierung bedeutet und warum sie Python-Schleifen
     bei Massenberechnungen ersetzt.

Stell dir eine kleine Umsatz-Tabelle mit 2 Filialen (Zeilen) und 3 Monaten
(Spalten) vor. Mit dem Parameter "axis" (Achse) sagen wir NumPy, in welche
Richtung es zusammenrechnen soll:

                     Spalte 0   Spalte 1   Spalte 2
                   ┌──────────┬──────────┬──────────┐
  Zeile 0          │    1     │    2     │    3     │  ── axis=1 ──> Summe 6
                   ├──────────┼──────────┼──────────┤
  Zeile 1          │    4     │    5     │    6     │  ── axis=1 ──> Summe 15
                   └──────────┴──────────┴──────────┘
                        │          │          │
                     axis=0     axis=0     axis=0
                        v          v          v
                        5          7          9       (eine Summe pro Spalte)

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  axis=0         │ Gibt die Rechenrichtung von OBEN nach UNTEN vor (über alle
                 │ Zeilen hinweg) – das Ergebnis ist genau ein Wert pro Spalte.

  axis=1         │ Gibt die Rechenrichtung von LINKS nach RECHTS vor (über alle
                 │ Spalten hinweg) – das Ergebnis ist genau ein Wert pro Zeile.

  .mean()        │ Berechnet auf Knopfdruck den Durchschnitt (arithmetisches
                 │ Mittel) aller Zahlen, ohne dass wir selbst teilen müssen.

  .flatten()     │ Legt alle Zeilen einer 2D-Tabelle flach hintereinander in
                 │ eine einzige 1D-Reihe – praktisch zum Durchsuchen oder Export.

  Vektorisierung │ Bedeutet, dass wir direkt auf dem gesamten Array gleichzeitig
                 │ rechnen (z. B. arr * 2), statt selbst eine Schleife zu bauen.

  list[list[int]]│ Eine verschachtelte Liste: außen die Tabelle, darin jede
                 │ einzelne Zeile als eigene Liste aus Ganzzahlen.

  int() / float()│ Wandelt spezielle NumPy-Zahlen sauber in klassische Python-
                 │ Zahlen um, damit sie überall problemlos weiterverarbeitet werden.

  __main__       │ Pythons interner Name für die Datei, die wir gerade selbst
                 │ über Play gestartet haben (nicht nur importiert).

Automatische Beispieltests (Doctests):
>>> daten = analysiere_matrix([[1, 2, 3], [4, 5, 6]])
>>> daten["spaltensummen"]
[5, 7, 9]
>>> daten["zeilensummen"]
[6, 15]
>>> (daten["min"], daten["max"], daten["mean"], daten["geglaettet"])
(1, 6, 3.5, [1, 2, 3, 4, 5, 6])
>>> vektorisiert_verdoppeln([1, 2, 3, 4])
[2, 4, 6, 8]
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR STARTEN UND HOLEN UNS NUMPY INS PROGRAMM
# ──────────────────────────────────────────────────────────────────────────────

import numpy as np


# ──────────────────────────────────────────────────────────────────────────────
#  2 · WIR WERTEN EINE GANZE TABELLE AUF EINEN SCHLAG AUS
# ──────────────────────────────────────────────────────────────────────────────
#  Statt mühsam eigene Schleifen über jede einzelne Zeile und Spalte zu
#  schreiben, nutzen wir jetzt die eingebauten Rechen-Methoden von NumPy.

def analysiere_matrix(zeilen: list[list[int]]) -> dict[str, object]:
    """Berechnet Spaltensummen, Zeilensummen, Min, Max, Schnitt und flache Liste."""

    # Zuerst wandeln wir die übergebene Zeilen-Liste in eine NumPy-Tabelle um:
    matrix = np.array(zeilen)

    # Und schon lassen wir NumPy alle sechs Kennzahlen auf einmal berechnen
    # und ordentlich als Wörterbuch zurückgeben:
    return {
        "spaltensummen": matrix.sum(axis=0).tolist(),  # Von oben nach unten: [5, 7, 9]
        "zeilensummen": matrix.sum(axis=1).tolist(),   # Von links nach rechts: [6, 15]
        "min": int(matrix.min()),                      # Kleinster Einzelwert: 1
        "max": int(matrix.max()),                      # Größter Einzelwert: 6
        "mean": float(matrix.mean()),                  # Durchschnitt aller Werte: 3.5
        "geglaettet": matrix.flatten().tolist(),       # Flach in eine Reihe: [1..6]
    }


# ──────────────────────────────────────────────────────────────────────────────
#  3 · ZUM SCHLUSS: VEKTORISIERUNG STATT SCHLEIFEN-TIPPEREI
# ──────────────────────────────────────────────────────────────────────────────
#  In normalem Python müssten wir eine for-Schleife schreiben, um jede Zahl
#  einzeln mal 2 zu nehmen. In NumPy multiplizieren wir einfach das ganze
#  Array auf einmal — das nennt man Vektorisierung:
#
#    ┌───┬───┬───┬───┐           ┌───┬───┬───┬───┐
#    │ 1 │ 2 │ 3 │ 4 │   x 2  =  │ 2 │ 4 │ 6 │ 8 │   (alles auf einen Schlag!)
#    └───┴───┴───┴───┘           └───┴───┴───┴───┘

def vektorisiert_verdoppeln(zahlen: list[int]) -> list[int]:
    """Multipliziert alle Werte gleichzeitig mit 2 — ganz ohne for-Schleife."""

    arr = np.array(zahlen)
    return (arr * 2).tolist()


# ──────────────────────────────────────────────────────────────────────────────
#  4 · JETZT PROBIEREN WIR BEIDE FUNKTIONEN LIVE IM TERMINAL AUS
# ──────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    print("Tabellen-Analyse:", analysiere_matrix([[1, 2, 3], [4, 5, 6]]))
    print("Alle Werte verdoppelt:", vektorisiert_verdoppeln([1, 2, 3, 4]))


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Achsenrichtung bei 2D-Arrays (axis-Parameter):
#     axis=0 aggregiert entlang der Zeilen und liefert ein Ergebnis pro Spalte;
#     axis=1 aggregiert entlang der Spalten und liefert ein Ergebnis pro Zeile;
#     ohne axis-Angabe wird ein einzelner Gesamtwert über alle Elemente berechnet.
#
#  2. Standard-Aggregationsmethoden und Glättung:
#     .sum(), .min(), .max() und .mean() berechnen Kennzahlen direkt auf dem
#     Array; .flatten() erzeugt eine eindimensionale Kopie aller Elemente.
#
#  3. Vektorisierung statt expliziter for-Schleife:
#     Elementweise Rechenoperationen wie arr * 2 werden intern in optimiertem
#     C-Code ausgeführt – das ist kürzer, lesbarer und deutlich performanter.
#
# ══════════════════════════════════════════════════════════════════════════════
