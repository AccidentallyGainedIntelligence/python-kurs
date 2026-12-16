"""Kapitel 13 – Theorie 2: Attribute der Array-Datenklasse (``ndarray``).

Die wichtigsten Attribute eines ``ndarray``-Objekts:
- ``.shape``: Tupel mit der Groesse je Dimension, z. B. ``(2, 3)`` fuer 2 Zeilen, 3 Spalten.
- ``.ndim``: Anzahl der Dimensionen (Achsen).
- ``.dtype``: Datentyp der gespeicherten Elemente (z. B. ``int64``, ``float64``).
- ``.size``: Gesamtanzahl aller Elemente im Array.
- ``.itemsize``: Speicherbedarf eines einzelnen Elements in Bytes.
- ``.strides``: Schrittweiten in Bytes pro Dimension im Arbeitsspeicher.

>>> info = inspiziere_array(np.array([[1, 2, 3], [4, 5, 6]], dtype=np.int64))
>>> (info["shape"], info["ndim"], info["size"], info["itemsize"], info["gesamt_bytes"])
((2, 3), 2, 6, 8, 48)
>>> info["strides"]
(24, 8)
"""

import numpy as np


def inspiziere_array(arr: np.ndarray) -> dict[str, object]:
    """Liest die pruefungsrelevanten Attribute eines NumPy-Arrays aus."""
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
    for schluessel, wert in inspiziere_array(matrix).items():
        print(f"  {schluessel}: {wert}")
