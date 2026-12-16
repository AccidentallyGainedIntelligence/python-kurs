"""Kapitel 13 – Theorie 3: Datentypen in NumPy, automatische Anpassung und ``astype()``.

Weil ein NumPy-Array immer nur EINEN gemeinsamen Datentyp für alle Zellen erlaubt,
musst du drei wichtige Praxisregeln kennen:

1. Mischen von Ganzzahlen (``int``) und Kommazahlen (``float``):
   - Sobald auch nur eine Kommazahl dabei ist (z. B. ``[1, 2.5, 3]``), macht NumPy
     automatisch alle Werte zu Kommazahlen (``float64``), damit nichts verloren geht.

2. Bewusst umwandeln mit ``.astype(zieltyp)``:
   - Erzeugt immer eine **neue Kopie** im gewünschten Datentyp (das Original bleibt heil).
   - Achtung bei Kommazahl zu Ganzzahl: NumPy **schneidet Nachkommastellen hart ab**
     und rundet NICHT! Aus ``1.9`` wird also ``1`` (nicht ``2``).

3. Speicher sparen mit kleinen Datentypen (z. B. ``uint8``):
   - ``uint8`` speichert nur ganze Zahlen von ``0`` bis ``255`` (1 Byte pro Zahl, ideal für Pixel).
   - Passt eine Zahl nicht hinein, entsteht ein Überlauf (Wert springt falsch um).

Automatische Beispieltests (Doctests):
>>> konvertiere_zu_int([1.9, 2.2, 3.8])
([1, 2, 3], 'int64')
>>> erkenne_mischtyp([1, 2.5, 3])
'float64'
"""

import numpy as np


def konvertiere_zu_int(werte: list[float]) -> tuple[list[int], str]:
    """Wandelt Kommazahlen per ``astype(np.int64)`` in Ganzzahlen um (Nachkommastellen fallen weg)."""
    # Zuerst ein Array aus 64-Bit-Kommazahlen anlegen
    arr_float = np.array(werte, dtype=np.float64)

    # Umwandlung in 64-Bit-Ganzzahlen: 1.9 -> 1, 2.2 -> 2, 3.8 -> 3 (kein Runden!)
    arr_int = arr_float.astype(np.int64)

    # Rückgabe als normale Python-Liste plus Name des neuen Datentyps
    return arr_int.tolist(), str(arr_int.dtype)


def erkenne_mischtyp(werte: list[object]) -> str:
    """Zeigt, auf welchen gemeinsamen Datentyp NumPy gemischte Zahlen automatisch hochstuft."""
    return str(np.array(werte).dtype)


if __name__ == "__main__":
    print("Kommazahl zu Ganzzahl (abgeschnitten!):", konvertiere_zu_int([1.9, 2.2, 3.8]))
    print("Automatischer Mischtyp bei [1, 2.5, 3]:", erkenne_mischtyp([1, 2.5, 3]))
    # np.iinfo(...) zeigt den kleinsten und größten erlaubten Wert eines Ganzzahl-Typs
    print("Erlaubter Bereich von uint8:", np.iinfo(np.uint8).min, "bis", np.iinfo(np.uint8).max)
