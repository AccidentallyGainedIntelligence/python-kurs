"""Kapitel 13 · Aufgabe 2 (A) – Eindimensionales NumPy-Array per Slicing umkehren.

>>> umgekehrt = kehre_array_um(STANDARD_ARRAY)
>>> (int(umgekehrt[0]), int(umgekehrt[-1]), len(umgekehrt))
(33, 10, 24)
"""

import numpy as np

# Zahlenbereich von 10 bis einschließlich 33 (Stopp 34 ist exklusiv)
STANDARD_ARRAY = np.arange(10, 34)


def kehre_array_um(arr: np.ndarray) -> np.ndarray:
    """Gibt das übergebene Array in umgekehrter Reihenfolge zurück (``[::-1]``)."""
    # Negative Schrittweite -1 liefert eine speicherschonende View rückwärts
    return arr[::-1]


if __name__ == "__main__":
    print("Original:  ", STANDARD_ARRAY)
    print("Umgekehrt: ", kehre_array_um(STANDARD_ARRAY))
