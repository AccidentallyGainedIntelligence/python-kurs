"""Kapitel 13 – Aufgabe 2: NumPy-Array umkehren.

Aufgabenstellung:
Implementieren Sie eine Funktion, die die Reihenfolge der Elemente eines
eindimensionalen NumPy-Arrays vollstaendig umkehrt, sodass der letzte Eintrag
an erster Stelle steht. Demonstrieren Sie das Ergebnis an einem Zahlenbereich
von 10 bis einschliesslich 33.

>>> umgekehrt = kehre_array_um(STANDARD_ARRAY)
>>> (int(umgekehrt[0]), int(umgekehrt[-1]), len(umgekehrt))
(33, 10, 24)
"""

# Einbinden des NumPy-Moduls unter dem ueblichen Kurzalias `np`.
import numpy as np

# Konstante (in Python per Konvention komplett in GROSSBUCHSTABEN geschrieben):
# `np.arange(10, 34)` erzeugt ein eindimensionales, homogenes `ndarray`
# (`ndim == 1`, `shape == (24,)`, Standard-Datentyp `dtype == int64`).
# Wichtig: Der Startwert 10 ist eingeschlossen, der Endwert 34 ist ausgeschlossen
# (halboffenes Intervall [10, 34)). Das letzte Element ist daher 33.
STANDARD_ARRAY = np.arange(10, 34)


# -----------------------------------------------------------------------------
# Funktion zum Umkehren eines Arrays per Slicing
# -----------------------------------------------------------------------------
# Fachbegriffe:
# - `kehre_array_um` ist eine Funktion mit dem Uebergabeparameter `arr`
#   (Datentyp `np.ndarray`) und dem Rueckgabewert `np.ndarray`.
#
# Praxisbezug:
# Das Umkehren von Datenreihen braucht man haeufig bei Zeitreihen (z. B. wenn
# Messwerte oder Konto-Umsaetze chronologisch aufsteigend gespeichert sind,
# fuer eine Anzeige aber beginnend beim neuesten Eintrag benoetigt werden)
# oder beim Spiegeln von Bildzeilen.
def kehre_array_um(arr: np.ndarray) -> np.ndarray:
    """Gibt das uebergebene Array in umgekehrter Reihenfolge zurueck (``[::-1]``)."""
    # Slicing-Syntax in Python und NumPy: `arr[start:stop:schritt]`
    # - `start` leer: beginnt automatisch am Ende (wegen negativer Schrittweite).
    # - `stop` leer: laeuft bis zum ersten Element (Index 0) durch.
    # - `schritt = -1`: geht in Einerschritten rueckwaerts durch das Array.
    #
    # Besonderheit bei NumPy (wichtig fuer grosse Datenmengen):
    # Ein Slice erzeugt standardmaessig eine speicherschonende Ansicht (View)
    # auf dieselben Daten statt einer teuren Vollkopie. Die Operation ist daher
    # nahezu sofort fertig — unabhaengig von der Array-Groesse.
    return arr[::-1]


# -----------------------------------------------------------------------------
# Hauptprogramm: Direkter Vergleich von Original und umgekehrtem Array
# -----------------------------------------------------------------------------
if __name__ == "__main__":
    print("Original:  ", STANDARD_ARRAY)
    print("Umgekehrt: ", kehre_array_um(STANDARD_ARRAY))
