"""Kapitel 13 · Aufgabe 4 (A) – Gemeinsame Elemente zweier Arrays mit np.intersect1d().

>>> finde_gemeinsame_elemente(ARRAY_1, ARRAY_2).tolist()
[5, 9, 11]
"""

import numpy as np

# Zwei Beispiel-Arrays mit bewussten Duplikaten
ARRAY_1 = np.array([3, 5, 7, 5, 8, 9, 3, 11, 12, 9])
ARRAY_2 = np.array([2, 5, 14, 9, 2, 11, 6, 9, 15, 4])


def finde_gemeinsame_elemente(arr1: np.ndarray, arr2: np.ndarray) -> np.ndarray:
    """Liefert die sortierte Schnittmenge ohne Duplikate via ``np.intersect1d``."""
    # Schnittmenge berechnen, Duplikate entfernen und aufsteigend sortieren
    return np.intersect1d(arr1, arr2)


if __name__ == "__main__":
    print("Array 1:    ", ARRAY_1)
    print("Array 2:    ", ARRAY_2)
    print("Gemeinsam:  ", finde_gemeinsame_elemente(ARRAY_1, ARRAY_2))
