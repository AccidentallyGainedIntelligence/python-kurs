"""Kapitel 13 · Zusatzaufgaben 1–3 (A) – Spalten-Slicing, Spalten ersetzen & Mengendifferenz.

>>> extrahiere_dritte_spalte(np.array([[10, 20, 30], [40, 50, 60], [70, 80, 90]])).tolist()
[30, 60, 90]
>>> ersetze_zweite_spalte(np.array([[15, 28, 61], [74, 19, 33], [42, 85, 57]]), np.array([[99, 99, 99]])).tolist()
[[15, 99, 61], [74, 99, 33], [42, 99, 57]]
>>> entferne_elemente(np.array([10, 20, 30, 40, 50, 60]), np.array([30, 40, 50, 70, 80, 90])).tolist()
[10, 20, 60]
"""

import numpy as np


def extrahiere_dritte_spalte(arr: np.ndarray) -> np.ndarray:
    """Extrahiert per 2D-Slicing ``[:, 2]`` aus jeder Zeile die dritte Spalte (Index 2)."""
    # Alle Zeilen (:), aber nur Spalte mit Index 2
    return arr[:, 2]


def ersetze_zweite_spalte(sample_array: np.ndarray, new_column: np.ndarray) -> np.ndarray:
    """Löscht Spalte Index 1 mit ``np.delete`` und fügt ``new_column`` mit ``np.insert`` ein."""
    # Spalte 1 entlang axis=1 entfernen und neue Spalte an derselben Position einsetzen
    ohne_zweite = np.delete(sample_array, 1, axis=1)
    return np.insert(ohne_zweite, 1, new_column, axis=1)


def entferne_elemente(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    """Liefert die Mengendifferenz ``a \\ b`` mithilfe von ``np.setdiff1d``."""
    # Alle Werte aus a behalten, die nicht in b vorkommen
    return np.setdiff1d(a, b)


if __name__ == "__main__":
    bsp1 = np.array([[10, 20, 30], [40, 50, 60], [70, 80, 90]])
    print("Zusatz 1 (3. Spalte):", extrahiere_dritte_spalte(bsp1))

    sample_array = np.array([[15, 28, 61], [74, 19, 33], [42, 85, 57]])
    new_column = np.array([[99, 99, 99]])
    print("Zusatz 2 (2. Spalte ersetzt):\n", ersetze_zweite_spalte(sample_array, new_column))

    a = np.array([10, 20, 30, 40, 50, 60])
    b = np.array([30, 40, 50, 70, 80, 90])
    print("Zusatz 3 (a ohne b):", entferne_elemente(a, b))
