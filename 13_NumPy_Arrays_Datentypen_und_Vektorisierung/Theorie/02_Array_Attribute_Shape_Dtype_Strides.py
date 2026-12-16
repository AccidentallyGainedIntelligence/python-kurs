"""Kapitel 13 – Theorie 2: Wichtige Eigenschaften (Attribute) eines NumPy-Arrays.

Stell dir ein NumPy-Array (Typ ``ndarray``) wie eine feste Excel-Tabelle aus Zahlen vor,
die direkt am Stück im Arbeitsspeicher liegt. Jedes Array kennt seine eigenen Maße
und seinen Speicherbedarf — diese Infos rufst du einfach mit einem Punkt dahinter ab:

Beispiel-Tabelle (2 Zeilen, 3 Spalten):
    Zeile 0:  [1, 2, 3]
    Zeile 1:  [4, 5, 6]

Die wichtigsten Eigenschaften im Überblick:
- ``.shape`` (Form): Wie viele Zeilen und Spalten hat die Tabelle? Hier ``(2, 3)``.
- ``.ndim`` (Dimensionen): Wie viele Richtungen gibt es? Eine Liste hat 1, eine Tabelle hat 2.
- ``.dtype`` (Datentyp): Welche Art Zahl steckt in jeder Zelle? Z. B. ``int64`` (64-Bit-Ganzzahl).
- ``.size`` (Gesamtanzahl): Wie viele Zahlen sind insgesamt drin? Hier ``2 * 3 = 6`` Zahlen.
- ``.itemsize`` (Größe pro Zahl): Wie viele Bytes braucht genau EINE Zahl? Bei ``int64`` sind das 8 Bytes.
- ``.strides`` (Speicherschritte): Wie viele Bytes muss der Computer im Arbeitsspeicher springen,
  um zur nächsten Zeile (hier 3 Zahlen * 8 Bytes = 24 Bytes) oder zur nächsten Spalte (8 Bytes) zu gelangen?

Automatische Beispieltests (Doctests):
>>> info = inspiziere_array(np.array([[1, 2, 3], [4, 5, 6]], dtype=np.int64))
>>> (info["shape"], info["ndim"], info["size"], info["itemsize"], info["gesamt_bytes"])
((2, 3), 2, 6, 8, 48)
>>> info["strides"]
(24, 8)
"""

import numpy as np  # NumPy unter dem üblichen Kurznamen "np" laden


def inspiziere_array(arr: np.ndarray) -> dict[str, object]:
    """Liest alle wichtigen Eigenschaften eines NumPy-Arrays aus und gibt sie als Wörterbuch zurück.

    Übergabeparameter:
        arr: Ein beliebiges NumPy-Array (z. B. eine 1D-Liste oder eine 2D-Tabelle).

    Rückgabewert:
        Ein Python-Dictionary (Wörterbuch mit Name -> Wert), das Form, Größe
        und Speicherverbrauch des Arrays übersichtlich sammelt.
    """
    return {
        # Form der Tabelle als Tupel: (Anzahl Zeilen, Anzahl Spalten), z. B. (2, 3)
        "shape": arr.shape,

        # Anzahl der Dimensionen (1 = einfache Reihe, 2 = Tabelle, 3 = Würfel)
        "ndim": arr.ndim,

        # Datentyp der einzelnen Zellen als lesbarer Text, z. B. "int64"
        "dtype": str(arr.dtype),

        # Gesamtanzahl aller gespeicherten Zahlen (bei 2 Zeilen x 3 Spalten = 6)
        "size": arr.size,

        # Speicherplatz für genau EINE einzelne Zahl in Bytes (int64 = 8 Bytes)
        "itemsize": arr.itemsize,

        # Gesamter Speicherverbrauch aller Zahlen zusammen: Anzahl * Bytes pro Zahl (6 * 8 = 48 Bytes)
        "gesamt_bytes": arr.size * arr.itemsize,

        # Sprungweiten im Arbeitsspeicher in Bytes: (Sprung zur nächsten Zeile, Sprung zur nächsten Spalte)
        # Beispiel bei (2, 3) mit je 8 Bytes: nächste Zeile = 3 * 8 = 24 Bytes, nächste Spalte = 8 Bytes -> (24, 8)
        "strides": arr.strides,
    }


# Dieser Block läuft nur, wenn du diese Datei direkt startest (nicht beim Importieren in anderen Dateien).
if __name__ == "__main__":
    # Wir bauen eine kleine 2x3-Tabelle aus 64-Bit-Ganzzahlen (je 8 Bytes Speicher pro Zahl).
    matrix = np.array([[1, 2, 3], [4, 5, 6]], dtype=np.int64)

    # Alle gesammelten Eigenschaften zeilenweise und gut lesbar im Terminal ausgeben.
    for schluessel, wert in inspiziere_array(matrix).items():
        print(f"  {schluessel}: {wert}")
