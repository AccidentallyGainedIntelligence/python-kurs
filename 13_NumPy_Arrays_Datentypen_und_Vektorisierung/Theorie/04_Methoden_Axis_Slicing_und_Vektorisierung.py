"""Kapitel 13 – Theorie 4: Array-Methoden, ``axis``-Parameter, Slicing & Vektorisierung.

Merksatz zum ``axis``-Parameter bei 2D-Arrays:
- ``axis=0``: Rechnet **entlang der Zeilen** -> ein Ergebnis pro **Spalte**.
- ``axis=1``: Rechnet **entlang der Spalten** -> ein Ergebnis pro **Zeile**.
- Ohne ``axis``: Berechnet das Ergebnis ueber das gesamte Array.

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
    """Berechnet Kennzahlen mit ``axis=0``, ``axis=1``, ``min``, ``max``, ``mean``, ``flatten``."""
    matrix = np.array(zeilen)
    return {
        "spaltensummen": matrix.sum(axis=0).tolist(),
        "zeilensummen": matrix.sum(axis=1).tolist(),
        "min": int(matrix.min()),
        "max": int(matrix.max()),
        "mean": float(matrix.mean()),
        "geglaettet": matrix.flatten().tolist(),
    }


def vektorisiert_verdoppeln(zahlen: list[int]) -> list[int]:
    """Vektorisierte Multiplikation ohne explizite Python-``for``-Schleife."""
    arr = np.array(zahlen)
    return (arr * 2).tolist()


if __name__ == "__main__":
    print("Matrix-Analyse:", analysiere_matrix([[1, 2, 3], [4, 5, 6]]))
    print("Vektorisiert * 2:", vektorisiert_verdoppeln([1, 2, 3, 4]))
