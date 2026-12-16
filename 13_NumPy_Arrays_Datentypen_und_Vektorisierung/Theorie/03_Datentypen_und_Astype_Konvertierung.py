"""Kapitel 13 – Theorie 3: Datentypen, Standardkonvertierung und ``astype()``.

Wichtige Regeln beim Datentypwechsel:
1. Beim Mischen von ``int`` und ``float`` waehlt NumPy automatisch den
   allgemeineren Typ (``float64``), damit keine Nachkommastellen verloren gehen.
2. Mit ``astype(zieltyp)`` wird immer eine **neue Kopie** des Arrays im
   Zieltyp erzeugt; bei ``float`` nach ``int`` werden Nachkommastellen
   abgeschnitten (nicht gerundet!).
3. Feste Bitbreiten (z. B. ``uint8``: 0 bis 255) sparen Speicher, koennen
   aber bei Werten ausserhalb des Wertebereichs zu Ueberlaeufen fuehren.

>>> konvertiere_zu_int([1.9, 2.2, 3.8])
([1, 2, 3], 'int64')
>>> erkenne_mischtyp([1, 2.5, 3])
'float64'
"""

import numpy as np


def konvertiere_zu_int(werte: list[float]) -> tuple[list[int], str]:
    """Wandelt ein Float-Array per ``astype(np.int64)`` in Ganzzahlen um."""
    arr_float = np.array(werte, dtype=np.float64)
    arr_int = arr_float.astype(np.int64)
    return arr_int.tolist(), str(arr_int.dtype)


def erkenne_mischtyp(werte: list[object]) -> str:
    """Zeigt, welchen gemeinsamen Standarddatentyp NumPy automatisch waehlt."""
    return str(np.array(werte).dtype)


if __name__ == "__main__":
    print("Float -> Int (abgeschnitten!):", konvertiere_zu_int([1.9, 2.2, 3.8]))
    print("Mischtyp [1, 2.5, 3]:", erkenne_mischtyp([1, 2.5, 3]))
    print("Wertebereich uint8:", np.iinfo(np.uint8).min, "bis", np.iinfo(np.uint8).max)
