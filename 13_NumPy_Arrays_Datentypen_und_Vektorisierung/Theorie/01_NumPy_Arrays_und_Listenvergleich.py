"""Kapitel 13 – Theorie 1: Was ist ein NumPy-Array und warum reicht eine Python-Liste oft nicht?

In der Datenanalyse arbeitest du oft mit tausenden Messwerten, Preisen oder Tabellenzeilen.
Hier liegt der entscheidende Unterschied zwischen einer normalen Python-Liste und einem NumPy-Array:

1. Normale Python-Liste (z. B. ``[10, "Hallo", 3.5]``):
   - Darf verschiedene Datentypen wild mischen.
   - Deshalb muss Python für jeden einzelnen Eintrag extra Verwaltungsinfos speichern.
   - Bei Millionen Zahlen wird das langsam und braucht viel Arbeitsspeicher.

2. NumPy-Array (Fachbegriff: ``numpy.ndarray``):
   - Speichert nur **einen einzigen Datentyp** (z. B. nur Ganzzahlen oder nur Kommazahlen).
   - Alle Werte liegen direkt ohne Umwege hintereinander im Arbeitsspeicher.
   - Dadurch rechnet NumPy auf großen Datenmengen oft 10- bis 100-mal schneller als normale Listen.

Automatische Beispieltests (Doctests):
>>> erstelle_basis_arrays()["nullen_shape"]
(2, 3)
>>> erstelle_basis_arrays()["bereich"]
[0, 2, 4, 6, 8]
>>> erstelle_basis_arrays()["dimensionen"]
{'1d': 1, '2d': 2, '3d': 3}
"""

import numpy as np  # NumPy wird in fast jedem Python-Projekt als "np" abgekürzt


def erstelle_basis_arrays() -> dict[str, object]:
    """Zeigt die vier häufigsten Wege, ein neues NumPy-Array anzulegen."""
    # 1D-Array (eine einfache Zahlenreihe, wie eine einzelne Spalte in einer Tabelle)
    arr_1d = np.array([10, 20, 30])

    # 2D-Array voller Nullen: (2, 3) bedeutet 2 Zeilen und 3 Spalten (typische Start-Tabelle)
    arr_2d = np.zeros((2, 3))

    # 3D-Array voller Einsen: 2 Schichten mit je 2 Zeilen und 2 Spalten (z. B. für Bilddaten)
    arr_3d = np.ones((2, 2, 2))

    # Zahlenreihe mit fester Schrittweite: von 0 bis unter 10 in 2er-Schritten -> [0, 2, 4, 6, 8]
    bereich = np.arange(0, 10, 2)

    return {
        # .shape liefert die Form der Tabelle als Tupel (Zeilen, Spalten)
        "nullen_shape": arr_2d.shape,
        # .tolist() wandelt ein NumPy-Array bei Bedarf wieder in eine normale Python-Liste um
        "bereich": bereich.tolist(),
        # .ndim zählt die Dimensionen (1 = Reihe, 2 = Tabelle, 3 = Würfel)
        "dimensionen": {"1d": arr_1d.ndim, "2d": arr_2d.ndim, "3d": arr_3d.ndim},
    }


if __name__ == "__main__":
    print("Basis-Arrays:", erstelle_basis_arrays())
    # np.linspace(0, 1, 5) verteilt genau 5 gleichmäßige Punkte von 0.0 bis einschließlich 1.0
    print("np.linspace(0, 1, 5):", np.linspace(0, 1, 5))
