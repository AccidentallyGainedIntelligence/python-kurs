"""Kapitel 13 · Aufgabe 3 (A) – Nullrand (Zero-Padding) um ein 2D-Array hinzufügen.

>>> kern = np.ones((2, 3))
>>> mit_rand = fuege_nullrand_hinzu(kern)
>>> mit_rand.shape
(4, 5)
>>> mit_rand.tolist()
[[0.0, 0.0, 0.0, 0.0, 0.0], [0.0, 1.0, 1.0, 1.0, 0.0], [0.0, 1.0, 1.0, 1.0, 0.0], [0.0, 0.0, 0.0, 0.0, 0.0]]
"""

import numpy as np


def fuege_nullrand_hinzu(arr: np.ndarray, randbreite: int = 1) -> np.ndarray:
    """Umrahmt ein Array mithilfe von ``np.pad`` rundherum mit Nullen."""
    # Konstanter Rand aus 0.0 entlang aller Achsen (oben, unten, links, rechts)
    return np.pad(arr, pad_width=randbreite, mode="constant", constant_values=0.0)


if __name__ == "__main__":
    ursprung = np.ones((2, 3))
    print("Ursprüngliches Array:\n", ursprung)
    print("\nMit Nullrand:\n", fuege_nullrand_hinzu(ursprung))
