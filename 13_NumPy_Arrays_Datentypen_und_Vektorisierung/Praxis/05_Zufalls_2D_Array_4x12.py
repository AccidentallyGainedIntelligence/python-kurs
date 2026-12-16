"""Kapitel 13 – Aufgabe 5: 2D-Zufallsarray (4x12) zwischen 5 und 10.

Aufgabenstellung:
Erzeugen Sie ein zweidimensionales NumPy-Array mit 4 Zeilen und 12 Spalten,
dessen Eintraege gleichverteilte Gleitkommazahlen im Intervall [5.0, 10.0)
sind. Nutzen Sie einen optionalen ``seed``-Parameter fuer reproduzierbare Tests.

>>> arr = erstelle_zufallsmatrix_4x12(seed=77)
>>> arr.shape
(4, 12)
>>> bool(arr.min() >= 5.0 and arr.max() <= 10.0)
True
>>> arr.dtype == np.float64
True
"""

# NumPy-Modul unter dem ueblichen Alias `np` einbinden.
import numpy as np


# -----------------------------------------------------------------------------
# Funktion zum Erzeugen einer 2D-Zufallsmatrix (4 Zeilen x 12 Spalten)
# -----------------------------------------------------------------------------
# Fachbegriffe:
# - `erstelle_zufallsmatrix_4x12` ist eine Funktion mit dem optionalen
#   Uebergabeparameter `seed: int | None = None` (entweder eine Ganzzahl als
#   Startwert fuer den Zufallsgenerator oder `None` fuer echte Zufallsstartwerte).
# - Rueckgabewert ist ein zweidimensionales, homogenes `np.ndarray` mit:
#   - Dimension: `ndim == 2` (Zeilen und Spalten, also eine Matrix)
#   - Form: `shape == (4, 12)` (4 Zeilen entlang `axis=0`, 12 Spalten entlang `axis=1`)
#   - Datentyp: `dtype == float64` (64-Bit-Gleitkommazahlen).
#
# Praxisbezug:
# Synthetische Zufallsdaten werden in der Softwareentwicklung fuer Lasttests,
# Simulationen (z. B. Temperatur- oder Umsatzprognosen) und automatisierte
# Unit-Tests benoetigt. Mit einem festen `seed` (Startwert, z. B. `seed=77`)
# entstehen bei jedem Programmlauf exakt dieselben Zahlen — das macht Fehler
# und Tests 100 % reproduzierbar.
def erstelle_zufallsmatrix_4x12(seed: int | None = None) -> np.ndarray:
    """Erzeugt eine 4x12-Matrix gleichverteilter Float-Werte im Bereich [5.0, 10.0)."""
    # `np.random.default_rng(seed)` erstellt ein modernes Generator-Objekt
    # (Instanz der Klasse `Generator`). Dies ist der aktuelle NumPy-Standard
    # und loest die aeltere globale Funktion `np.random.seed(...)` ab, weil
    # lokale Generatoren sich in groesseren Programmen nicht gegenseitig stoeren.
    rng = np.random.default_rng(seed)

    # `rng.uniform(...)` ist eine Methode des Generator-Objekts `rng`:
    # - `5.0`: untere Grenze (eingeschlossen)
    # - `10.0`: obere Grenze (ausgeschlossen, also halboffenes Intervall [5.0, 10.0))
    # - `size=(4, 12)`: legt die gewuenschte Form (`.shape`) fest: 4 Zeilen, 12 Spalten.
    # "uniform" bedeutet Gleichverteilung: jeder Wert im Bereich ist gleich wahrscheinlich.
    return rng.uniform(5.0, 10.0, size=(4, 12))


# -----------------------------------------------------------------------------
# Hauptprogramm: Matrix erzeugen, Eckdaten pruefen und gerundet ausgeben
# -----------------------------------------------------------------------------
if __name__ == "__main__":
    # Aufruf mit festem `seed=77`, damit die Ausgabe bei jedem Start nachvollziehbar bleibt.
    matrix = erstelle_zufallsmatrix_4x12(seed=77)

    # `.shape` ist ein Attribut des `ndarray`-Objekts (ohne Klammern).
    # `.min()` und `.max()` sind Methoden des `ndarray`-Objekts (mit Klammern).
    # `float(...)` wandelt den NumPy-Skalar vor dem Runden in ein Python-`float` um.
    print("Shape:", matrix.shape, "| Min:", round(float(matrix.min()), 3), "| Max:", round(float(matrix.max()), 3))

    # `np.round(matrix, 2)` ist eine vektorisierte NumPy-Funktion, die alle
    # 48 Eintraege gleichzeitig auf 2 Nachkommastellen fuer die Anzeige rundet.
    print(np.round(matrix, 2))
