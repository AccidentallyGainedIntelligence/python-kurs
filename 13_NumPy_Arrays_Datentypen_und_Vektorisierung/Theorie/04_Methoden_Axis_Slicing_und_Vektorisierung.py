"""Kapitel 13 – Theorie 4: Rechnen auf Tabellen mit ``axis``, Methoden und Vektorisierung.

Wenn du eine 2D-Tabelle (Matrix) vor dir hast, zum Beispiel:
    Zeile 0:  [1, 2, 3]
    Zeile 1:  [4, 5, 6]

Dann bestimmst du mit dem Parameter ``axis`` (Achse), in welche Richtung NumPy rechnet:
- ``axis=0``: Rechnet von oben nach unten (über die Zeilen) -> ergibt eine Summe pro **Spalte** (``[5, 7, 9]``).
- ``axis=1``: Rechnet von links nach rechts (über die Spalten) -> ergibt eine Summe pro **Zeile** (``[6, 15]``).
- Ohne ``axis``: Rechnet einfach über alle Zellen der gesamten Tabelle zusammen.

Vektorisierung bedeutet: Statt selbst eine ``for``-Schleife zu schreiben, rechnest du
direkt auf dem ganzen Array auf einmal (z. B. ``arr * 2``). Das ist kürzer und viel schneller.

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

import numpy as np


def analysiere_matrix(zeilen: list[list[int]]) -> dict[str, object]:
    """Berechnet typische Tabellen-Kennzahlen (Summen je Spalte/Zeile, Minimum, Maximum, Schnitt)."""
    # Verschachtelte Python-Liste in eine 2D-NumPy-Tabelle umwandeln
    matrix = np.array(zeilen)

    return {
        # axis=0 addiert jede Spalte von oben nach unten: 1+4=5, 2+5=7, 3+6=9
        "spaltensummen": matrix.sum(axis=0).tolist(),
        # axis=1 addiert jede Zeile von links nach rechts: 1+2+3=6, 4+5+6=15
        "zeilensummen": matrix.sum(axis=1).tolist(),
        # Kleinster und größter Einzelwert in der gesamten Tabelle
        "min": int(matrix.min()),
        "max": int(matrix.max()),
        # Durchschnitt (arithmetisches Mittel) aller Werte: (1+2+3+4+5+6) / 6 = 3.5
        "mean": float(matrix.mean()),
        # .flatten() legt alle Zeilen flach hintereinander in eine einzige 1D-Liste
        "geglaettet": matrix.flatten().tolist(),
    }


def vektorisiert_verdoppeln(zahlen: list[int]) -> list[int]:
    """Multipliziert alle Zahlen gleichzeitig mit 2 — ganz ohne eigene ``for``-Schleife."""
    arr = np.array(zahlen)
    # NumPy wendet "* 2" automatisch auf jedes einzelne Element an (Vektorisierung)
    return (arr * 2).tolist()


if __name__ == "__main__":
    print("Tabellen-Analyse:", analysiere_matrix([[1, 2, 3], [4, 5, 6]]))
    print("Alle Werte verdoppelt:", vektorisiert_verdoppeln([1, 2, 3, 4]))
