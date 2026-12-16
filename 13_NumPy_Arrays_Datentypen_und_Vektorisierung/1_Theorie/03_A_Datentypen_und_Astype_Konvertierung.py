"""Kapitel 13 · Theorie 3 (A) – Datentypen, Upcasting und Konvertierung mit astype().

>>> konvertiere_zu_int([1.9, 2.2, 3.8])
([1, 2, 3], 'int64')
>>> erkenne_mischtyp([1, 2.5, 3])
'float64'
"""

import numpy as np


def konvertiere_zu_int(werte: list[float]) -> tuple[list[int], str]:
    """Wandelt Kommazahlen per astype(np.int64) in Ganzzahlen um (ohne Runden)."""
    arr_float = np.array(werte, dtype=np.float64)
    # astype() erzeugt eine neue Kopie und schneidet Nachkommastellen ab
    arr_int = arr_float.astype(np.int64)
    return arr_int.tolist(), str(arr_int.dtype)


def erkenne_mischtyp(werte: list[object]) -> str:
    """Gibt zurück, welchen gemeinsamen Datentyp NumPy automatisch wählt."""
    # Homogenes Array: gemischte Typen werden auf gemeinsamen Zieltyp hochgestuft
    return str(np.array(werte).dtype)


if __name__ == "__main__":
    print("Kommazahl zu Ganzzahl (abgeschnitten!):", konvertiere_zu_int([1.9, 2.2, 3.8]))
    print("Automatischer Mischtyp bei [1, 2.5, 3]:", erkenne_mischtyp([1, 2.5, 3]))
    print("Erlaubter Bereich von uint8:", np.iinfo(np.uint8).min, "bis", np.iinfo(np.uint8).max)
