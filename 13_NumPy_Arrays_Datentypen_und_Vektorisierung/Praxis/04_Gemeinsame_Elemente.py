"""Kapitel 13 – Aufgabe 4: Gemeinsame Elemente zweier NumPy-Arrays.

Aufgabenstellung:
Bestimmen Sie aus zwei gegebenen eindimensionalen NumPy-Arrays die gemeinsame
Schnittmenge als neues Array, in dem jeder doppelt vorkommende Wert genau
einmal und aufsteigend sortiert erscheint.

>>> finde_gemeinsame_elemente(ARRAY_1, ARRAY_2).tolist()
[5, 9, 11]
"""

# NumPy-Modul unter dem gaengigen Alias `np` importieren.
import numpy as np

# Zwei eindimensionale, homogene `ndarray`-Konstanten (`ndim == 1`,
# `shape == (10,)`, `dtype == int64`).
# Beide Arrays enthalten bewusst doppelte Werte (z. B. kommt die 9 mehrfach vor),
# um zu zeigen, dass die Schnittmenge jedes gemeinsame Element nur einmal liefert.
ARRAY_1 = np.array([3, 5, 7, 5, 8, 9, 3, 11, 12, 9])
ARRAY_2 = np.array([2, 5, 14, 9, 2, 11, 6, 9, 15, 4])


# -----------------------------------------------------------------------------
# Funktion fuer die Mengen-Schnittmenge zweier Arrays
# -----------------------------------------------------------------------------
# Fachbegriffe:
# - `finde_gemeinsame_elemente` ist eine Funktion mit zwei Uebergabeparametern
#   (`arr1`, `arr2`, jeweils `np.ndarray`) und einem `np.ndarray` als Rueckgabewert.
# - Im Doctest oben wird anschliessend `.tolist()` auf dem Rueckgabewert
#   aufgerufen: `.tolist()` ist eine Methode des `ndarray`-Objekts, die das
#   Array in eine regulaere Python-Liste umwandelt.
#
# Praxisbezug:
# Beim Datenabgleich im Unternehmen (z. B. welche Kundennummern sowohl in der
# Newsletter-Liste als auch in der Bestell-Datenbank stehen, oder welche
# Artikelnummern in zwei Lagerbestaenden gleichzeitig vorhanden sind) ermittelt
# man genau diese Schnittmenge.
def finde_gemeinsame_elemente(arr1: np.ndarray, arr2: np.ndarray) -> np.ndarray:
    """Liefert die sortierte Schnittmenge ohne Duplikate via ``np.intersect1d``."""
    # `np.intersect1d(arr1, arr2)` berechnet die mathematische Schnittmenge
    # zweier eindimensionaler Arrays:
    # 1. Es behaelt nur Werte, die in BEIDEN Arrays vorkommen.
    # 2. Es entfernt automatisch alle Duplikate (jeder Treffer erscheint einmal).
    # 3. Es gibt das Ergebnis aufsteigend sortiert als neues 1D-`ndarray` zurueck.
    # Warum `np.intersect1d` statt einer verschachtelten Schleife?
    # Weil NumPy intern sortiert und binare Vergleiche in C ausfuehrt — bei
    # Hunderttausenden Kunden-IDs spart das enorm viel Rechenzeit.
    return np.intersect1d(arr1, arr2)


# -----------------------------------------------------------------------------
# Hauptprogramm: Ausgabe der Eingangsdaten und ihrer Schnittmenge
# -----------------------------------------------------------------------------
if __name__ == "__main__":
    print("Array 1:    ", ARRAY_1)
    print("Array 2:    ", ARRAY_2)
    print("Gemeinsam:  ", finde_gemeinsame_elemente(ARRAY_1, ARRAY_2))
