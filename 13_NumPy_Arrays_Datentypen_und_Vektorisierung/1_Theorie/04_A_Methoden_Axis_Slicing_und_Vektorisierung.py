"""Kapitel 13 · Theorie 4 (A) – Aggregationsmethoden, axis-Parameter und Vektorisierung.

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
    """Berechnet Spaltensummen, Zeilensummen, Min, Max, Schnitt und flache Liste."""
    matrix = np.array(zeilen)
    # axis=0 fasst pro Spalte zusammen, axis=1 pro Zeile
    return {
        "spaltensummen": matrix.sum(axis=0).tolist(),
        "zeilensummen": matrix.sum(axis=1).tolist(),
        "min": int(matrix.min()),
        "max": int(matrix.max()),
        "mean": float(matrix.mean()),
        "geglaettet": matrix.flatten().tolist(),
    }


def vektorisiert_verdoppeln(zahlen: list[int]) -> list[int]:
    """Multipliziert alle Werte gleichzeitig mit 2 — ganz ohne for-Schleife."""
    # Elementweise Operation direkt auf dem gesamten Array
    arr = np.array(zahlen)
    return (arr * 2).tolist()


if __name__ == "__main__":
    print("Tabellen-Analyse:", analysiere_matrix([[1, 2, 3], [4, 5, 6]]))
    print("Alle Werte verdoppelt:", vektorisiert_verdoppeln([1, 2, 3, 4]))
