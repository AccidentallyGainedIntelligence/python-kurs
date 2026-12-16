"""Kapitel 13 · Theorie 2 (A) – Array-Attribute (shape, ndim, dtype, size, strides).

>>> info = inspiziere_array(np.array([[1, 2, 3], [4, 5, 6]], dtype=np.int64))
>>> (info["shape"], info["ndim"], info["size"], info["itemsize"], info["gesamt_bytes"])
((2, 3), 2, 6, 8, 48)
>>> info["strides"]
(24, 8)
"""

import numpy as np


def inspiziere_array(arr: np.ndarray) -> dict[str, object]:
    """Erstellt einen übersichtlichen Steckbrief zu Form und Speicher eines Arrays."""
    # Struktur- und Speicherattribute gebündelt auslesen
    return {
        "shape": arr.shape,
        "ndim": arr.ndim,
        "dtype": str(arr.dtype),
        "size": arr.size,
        "itemsize": arr.itemsize,
        "gesamt_bytes": arr.size * arr.itemsize,
        "strides": arr.strides,
    }


if __name__ == "__main__":
    matrix = np.array([[1, 2, 3], [4, 5, 6]], dtype=np.int64)
    # Steckbrief Zeile für Zeile ausgeben
    for schluessel, wert in inspiziere_array(matrix).items():
        print(f"  {schluessel}: {wert}")
