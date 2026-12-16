"""Kapitel 13 – Aufgabe 6: Wissenschaftliche Notation unterdruecken.

Aufgabenstellung:
Erzeugen Sie eine reproduzierbare 3x3-Zufallsmatrix sehr kleiner
Gleitkommazahlen (Skalierung durch Division durch 1000 mit ``seed=77``) und
formatieren Sie die Ausgabe so, dass die wissenschaftliche
Exponentialschreibweise (z. B. ``e-04``) unterdrueckt und stattdessen eine
gut lesbare Dezimaldarstellung ausgegeben wird.

>>> text = formatiere_ohne_wissenschaftliche_notation()
>>> "e-" not in text.lower() and "0.000919" in text
True
"""

# NumPy-Modul unter dem gaengigen Alias `np` importieren.
import numpy as np


# -----------------------------------------------------------------------------
# Funktion zum leserlichen Formatieren sehr kleiner Gleitkommazahlen
# -----------------------------------------------------------------------------
# Fachbegriffe:
# - `formatiere_ohne_wissenschaftliche_notation` ist eine Funktion ohne
#   Uebergabeparameter, deren Rueckgabewert eine Zeichenkette (`str`) ist.
# - Das intern erzeugte `rand_arr` ist ein 2D-`ndarray` (`ndim == 2`,
#   `shape == (3, 3)`, `dtype == float64`).
#
# Praxisbezug:
# Bei Finanzberichten (z. B. Zinssaetze oder Waehrungsbruchteile), Messprotokollen
# oder Kundenexporten wirkt die wissenschaftliche Exponentialschreibweise wie
# `9.19109032e-04` fuer Fachabteilungen verwirrend. Mit `suppress_small=True`
# werden sehr kleine Werte stattdessen als klare Dezimalzahl (`0.000919`)
# dargestellt.
def formatiere_ohne_wissenschaftliche_notation() -> str:
    """Erzeugt ``rand_arr`` mit ``seed=77`` und formatiert es ohne ``e-04``-Notation."""
    # Reproduzierbare Erzeugung sehr kleiner Gleitkommazahlen:
    # - `np.random.seed(77)` setzt den Zufalls-Startwert auf 77, sodass bei
    #   jedem Aufruf exakt dieselben 9 Zufallszahlen entstehen.
    # - `np.random.random([3, 3])` erzeugt eine 3x3-Matrix aus Werten in [0.0, 1.0).
    # - `/ 1e3` (Division durch 1000) verkleinert alle 9 Elemente vektorisiert
    #   gleichzeitig, sodass sehr kleine Werte um 0.0005 entstehen — genau die
    #   Groessenordnung, bei der NumPy standardmaessig in `e-04` umschaltet.
    np.random.seed(77)
    rand_arr = np.random.random([3, 3]) / 1e3

    # `np.array2string(...)` wandelt das NumPy-Array gezielt fuer diesen einen
    # Aufruf in eine formatierte Zeichenkette (`str`) um — ohne globale
    # Einstellungen (`np.set_printoptions`) fuer den Rest des Programms zu aendern:
    # - `precision=6`: zeigt bis zu 6 Nachkommastellen an.
    # - `suppress_small=True`: unterdrueckt die wissenschaftliche Notation
    #   (wie `5.434049e-04`) und erzwingt die normale Dezimaldarstellung.
    return np.array2string(rand_arr, precision=6, suppress_small=True)


# -----------------------------------------------------------------------------
# Hauptprogramm: Formatierte 3x3-Matrix auf der Konsole ausgeben
# -----------------------------------------------------------------------------
if __name__ == "__main__":
    print(formatiere_ohne_wissenschaftliche_notation())
