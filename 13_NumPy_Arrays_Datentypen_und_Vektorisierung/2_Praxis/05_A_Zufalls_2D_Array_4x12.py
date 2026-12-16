"""Kapitel 13 · Aufgabe 5 (A) – 2D-Zufallsmatrix (4x12) im Intervall [5.0, 10.0).

>>> arr = erstelle_zufallsmatrix_4x12(seed=77)
>>> arr.shape
(4, 12)
>>> bool(arr.min() >= 5.0 and arr.max() <= 10.0)
True
>>> arr.dtype == np.float64
True
"""

import numpy as np


def erstelle_zufallsmatrix_4x12(seed: int | None = None) -> np.ndarray:
    """Erzeugt eine 4x12-Matrix gleichverteilter Float-Werte im Bereich [5.0, 10.0)."""
    # Lokaler Zufallsgenerator mit optionalem Seed für reproduzierbare Tests
    rng = np.random.default_rng(seed)
    return rng.uniform(5.0, 10.0, size=(4, 12))


if __name__ == "__main__":
    matrix = erstelle_zufallsmatrix_4x12(seed=77)
    print("Shape:", matrix.shape, "| Min:", round(float(matrix.min()), 3), "| Max:", round(float(matrix.max()), 3))
    # Alle 48 Einträge vektorisiert auf 2 Nachkommastellen gerundet anzeigen
    print(np.round(matrix, 2))
