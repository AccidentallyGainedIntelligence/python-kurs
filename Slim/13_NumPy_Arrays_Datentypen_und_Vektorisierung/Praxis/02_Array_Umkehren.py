"""Kapitel 13 – Aufgabe 2: NumPy-Array umkehren. (Slim)

>>> umgekehrt = kehre_array_um(STANDARD_ARRAY)
>>> (int(umgekehrt[0]), int(umgekehrt[-1]), len(umgekehrt))
(33, 10, 24)
"""


import numpy as np

STANDARD_ARRAY = np.arange(10, 34)


def kehre_array_um(arr: np.ndarray) -> np.ndarray:
    """Gibt das uebergebene Array in umgekehrter Reihenfolge zurueck (``[::-1]``)."""
    return arr[::-1]


if __name__ == "__main__":
    print("Original:  ", STANDARD_ARRAY)
    print("Umgekehrt: ", kehre_array_um(STANDARD_ARRAY))
