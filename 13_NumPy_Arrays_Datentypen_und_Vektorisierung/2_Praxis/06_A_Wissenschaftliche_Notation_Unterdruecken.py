"""Kapitel 13 · Aufgabe 6 (A) – Wissenschaftliche Notation (e-04) gezielt unterdrücken.

>>> text = formatiere_ohne_wissenschaftliche_notation()
>>> "e-" not in text.lower() and "0.000919" in text
True
"""

import numpy as np


def formatiere_ohne_wissenschaftliche_notation() -> str:
    """Erzeugt ``rand_arr`` mit ``seed=77`` und formatiert es ohne ``e-04``-Notation."""
    # Reproduzierbare 3x3-Matrix sehr kleiner Gleitkommazahlen erstellen
    np.random.seed(77)
    rand_arr = np.random.random([3, 3]) / 1e3
    # Nur diese Ausgabe als Dezimalzahl formatieren, ohne globale Optionen zu ändern
    return np.array2string(rand_arr, precision=6, suppress_small=True)


if __name__ == "__main__":
    print(formatiere_ohne_wissenschaftliche_notation())
