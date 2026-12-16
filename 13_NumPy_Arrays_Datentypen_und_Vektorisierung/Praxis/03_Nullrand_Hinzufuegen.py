"""Kapitel 13 – Aufgabe 3: Nullrand um ein 2D-Array hinzufuegen.

Aufgabenstellung:
Implementieren Sie eine Funktion, die ein vorhandenes zweidimensionales
NumPy-Array rundherum mit einem einheitlichen Rand aus Nullen umgibt
(Zero-Padding). Testen Sie dies an einer 2x3-Matrix aus Einsen, die dadurch
auf die Form 4x5 waechst.

>>> kern = np.ones((2, 3))
>>> mit_rand = fuege_nullrand_hinzu(kern)
>>> mit_rand.shape
(4, 5)
>>> mit_rand.tolist()
[[0.0, 0.0, 0.0, 0.0, 0.0], [0.0, 1.0, 1.0, 1.0, 0.0], [0.0, 1.0, 1.0, 1.0, 0.0], [0.0, 0.0, 0.0, 0.0, 0.0]]
"""

# NumPy-Modul unter dem Standard-Alias `np` importieren.
import numpy as np


# -----------------------------------------------------------------------------
# Funktion zum Umrahmen eines Arrays mit Nullen (Zero-Padding)
# -----------------------------------------------------------------------------
# Fachbegriffe:
# - Uebergabeparameter:
#   - `arr: np.ndarray`: das Eingabe-Array (hier 2D, also `ndim == 2`).
#   - `randbreite: int = 1`: optionaler Parameter mit Standardwert 1.
# - Rueckgabewert: ein neues `np.ndarray` mit vergroesserter Form (`.shape`).
#   Bei einem 2x3-Array und `randbreite=1` waechst jede Achse um 2
#   (1 links/oben + 1 rechts/unten) auf die neue Form `(4, 5)`.
#
# Praxisbezug:
# In der Bildverarbeitung und bei neuronalen Netzen (KI-Faltungsfiltern /
# Convolutional Neural Networks) wird dieses Verfahren "Zero-Padding" genannt.
# Ohne einen solchen Nullrand schrumpft ein Bild bei jedem Filterdurchlauf, und
# die Pixel am Bildrand wuerden deutlich seltener beruecksichtigt als Pixel in
# der Bildmitte.
def fuege_nullrand_hinzu(arr: np.ndarray, randbreite: int = 1) -> np.ndarray:
    """Umrahmt ein Array mithilfe von ``np.pad`` rundherum mit Nullen."""
    # `np.pad` ist eine NumPy-Funktion zum gezielten Vergroessern eines Arrays
    # entlang aller Achsen (`axis=0` fuer Zeilen, `axis=1` fuer Spalten):
    # - `pad_width=randbreite`: legt die Anzahl der neuen Elemente an jedem Rand
    #   fest (oben, unten, links, rechts jeweils `randbreite`).
    # - `mode="constant"`: fuellt den neuen Rand mit einem festen, unveraenderten
    #   Wert statt z. B. Randwerte zu spiegeln oder zu wiederholen.
    # - `constant_values=0.0`: bestimmt den konkreten Fuellwert (0.0 als Float,
    #   passend zum Standard-Datentyp `float64` von `np.ones`).
    return np.pad(arr, pad_width=randbreite, mode="constant", constant_values=0.0)


# -----------------------------------------------------------------------------
# Hauptprogramm: Erzeugen der 2x3-Matrix und Ausgabe mit Nullrand
# -----------------------------------------------------------------------------
if __name__ == "__main__":
    # `np.ones((2, 3))` erstellt ein 2D-Array (`ndim == 2`, `shape == (2, 3)`)
    # mit dem Standard-Datentyp `dtype == float64`, gefuellt mit `1.0`.
    ursprung = np.ones((2, 3))
    print("Urspruengliches Array:\n", ursprung)
    print("\nMit Nullrand:\n", fuege_nullrand_hinzu(ursprung))
