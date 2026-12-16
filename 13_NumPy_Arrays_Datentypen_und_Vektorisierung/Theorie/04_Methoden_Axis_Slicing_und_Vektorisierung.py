"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 13 · THEORIE 4
  Auf Tabellen rechnen: axis=0 gegen axis=1 und schnelles Vektorisieren
══════════════════════════════════════════════════════════════════════════════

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

Merksatz:
  • axis=0  rechnet von OBEN nach UNTEN   (Ergebnis pro Spalte)
  • axis=1  rechnet von LINKS nach RECHTS (Ergebnis pro Zeile)
  • ohne    rechnet über die GANZE Tabelle zusammen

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
#  1 · WIR HOLEN UNS NUMPY INS PROGRAMM
# ──────────────────────────────────────────────────────────────────────────────

import numpy as np


# ──────────────────────────────────────────────────────────────────────────────
#  2 · WIR WERTEN EINE 2D-TABELLE AUF EINEN SCHLAG AUS
# ──────────────────────────────────────────────────────────────────────────────
#  Statt mühsam eigene Schleifen über Zeilen und Spalten zu schreiben, nutzen
#  wir die eingebauten NumPy-Methoden .sum(), .min(), .max(), .mean() und .flatten().

def analysiere_matrix(zeilen: list[list[int]]) -> dict[str, object]:
    """Berechnet Spaltensummen, Zeilensummen, Min, Max, Schnitt und flache Liste."""

    # Zuerst wandeln wir die verschachtelte Python-Liste in eine NumPy-Tabelle um:
    matrix = np.array(zeilen)

    # Jetzt lassen wir NumPy alle sechs Kennzahlen direkt berechnen:
    return {
        # axis=0 addiert jede Spalte von oben nach unten: 1+4=5, 2+5=7, 3+6=9
        "spaltensummen": matrix.sum(axis=0).tolist(),

        # axis=1 addiert jede Zeile von links nach rechts: 1+2+3=6, 4+5+6=15
        "zeilensummen": matrix.sum(axis=1).tolist(),

        # Kleinster und größter Einzelwert in der gesamten Tabelle
        "min": int(matrix.min()),
        "max": int(matrix.max()),

        # Durchschnitt (arithmetisches Mittel) aller 6 Zellen: 21 / 6 = 3.5
        "mean": float(matrix.mean()),

        # .flatten() legt alle Zeilen flach hintereinander: [1, 2, 3, 4, 5, 6]
        "geglaettet": matrix.flatten().tolist(),
    }


# ──────────────────────────────────────────────────────────────────────────────
#  3 · VEKTORISIERUNG: ALLE ZAHLEN GLEICHZEITIG VERDOPPELN
# ──────────────────────────────────────────────────────────────────────────────
#  In normalem Python müssten wir eine for-Schleife schreiben, um jede Zahl
#  einzeln mal 2 zu nehmen. In NumPy rechnen wir einfach direkt "arr * 2":
#
#    ┌───┬───┬───┬───┐           ┌───┬───┬───┬───┐
#    │ 1 │ 2 │ 3 │ 4 │   x 2  =  │ 2 │ 4 │ 6 │ 8 │   (alles auf einen Schlag!)
#    └───┴───┴───┴───┘           └───┴───┴───┴───┘

def vektorisiert_verdoppeln(zahlen: list[int]) -> list[int]:
    """Multipliziert alle Werte gleichzeitig mit 2 — ganz ohne for-Schleife."""

    arr = np.array(zahlen)
    return (arr * 2).tolist()


# ──────────────────────────────────────────────────────────────────────────────
#  4 · JETZT PROBIEREN WIR ALLES LIVE IM TERMINAL AUS
# ──────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    print("Tabellen-Analyse:", analysiere_matrix([[1, 2, 3], [4, 5, 6]]))
    print("Alle Werte verdoppelt:", vektorisiert_verdoppeln([1, 2, 3, 4]))


# ══════════════════════════════════════════════════════════════════════════════
#  GLOSSAR & ABKÜRZUNGEN IN DIESER DATEI (einmalig zum Nachschlagen)
# ══════════════════════════════════════════════════════════════════════════════
#
#  Rechnen auf Arrays
#    axis=0         │ Richtung von oben nach unten (ein Ergebnis pro Spalte).
#    axis=1         │ Richtung von links nach rechts (ein Ergebnis pro Zeile).
#    .mean()        │ Berechnet den Durchschnitt (arithmetisches Mittel).
#    .flatten()     │ Macht aus einer 2D-Tabelle eine flache 1D-Reihe.
#    Vektorisierung │ Rechnen auf dem ganzen Array gleichzeitig (ohne for-Schleife).
#
#  Python-Grundwörter
#    list[list[int]]│ Verschachtelte Liste: eine Liste aus Zeilen voller Ganzzahlen.
#    int() / float()│ Wandelt NumPy-Zahlen sauber in normale Python-Zahlen um.
#    __main__       │ Interner Name für die Datei, die wir gerade direkt starten.
#
# ══════════════════════════════════════════════════════════════════════════════
