"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 13 · PRAXIS AUFGABE 3
  Ein 2D-Array mit einem Nullrand umrahmen (Zero-Padding mit np.pad)
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Eine 2x3-Matrix aus Einsen rundherum mit einem Rand aus Nullen versehen,
     sodass sie sauber auf die Form (4, 5) wächst.
  2. Die Parameter pad_width, mode="constant" und constant_values von np.pad()
     sicher anwenden können.
  3. Verstehen, wofür Zero-Padding in Bildverarbeitung und neuronalen Netzen
     eingesetzt wird.

Stell dir vor, ein Bildfilter wandert über ein Raster aus Pixeln. Damit die
Randpixel genauso gut verarbeitet werden wie die Mitte, legen wir mit np.pad()
einen gleichmäßigen Rahmen aus Nullen um unsere Matrix:

  Kern (2x3)              Mit Nullrand (4x5)
  ┌───┬───┬───┐           ┌───┬───┬───┬───┬───┐
  │ 1 │ 1 │ 1 │    ───>   │ 0 │ 0 │ 0 │ 0 │ 0 │
  ├───┼───┼───┤           ├───┼───┼───┼───┼───┤
  │ 1 │ 1 │ 1 │           │ 0 │ 1 │ 1 │ 1 │ 0 │
  └───┴───┴───┘           ├───┼───┼───┼───┼───┤
                          │ 0 │ 1 │ 1 │ 1 │ 0 │
                          ├───┼───┼───┼───┼───┤
                          │ 0 │ 0 │ 0 │ 0 │ 0 │
                          └───┴───┴───┴───┴───┘

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  Zero-Padding │ Umrahmen einer Matrix mit Nullen, damit Randwerte bei Filtern
               │ sauber mitgerechnet werden können.

  np.pad()     │ NumPy-Funktion, die ein Array an allen Rändern vergrößert und
               │ ein neues Array mit gewachsener .shape zurückgibt.

  pad_width    │ Legt fest, wie viele Zeilen und Spalten auf jeder Seite
               │ angefügt werden (bei randbreite=1 wächst jede Achse um 2).

  mode         │ Bestimmt die Füllart des Randes – "constant" füllt den Rahmen
               │ überall mit genau dem Wert aus constant_values.

Automatische Beispieltests (Doctests):
>>> kern = np.ones((2, 3))
>>> mit_rand = fuege_nullrand_hinzu(kern)
>>> mit_rand.shape
(4, 5)
>>> mit_rand.tolist()
[[0.0, 0.0, 0.0, 0.0, 0.0], [0.0, 1.0, 1.0, 1.0, 0.0], [0.0, 1.0, 1.0, 1.0, 0.0], [0.0, 0.0, 0.0, 0.0, 0.0]]
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR LADEN NUMPY
# ──────────────────────────────────────────────────────────────────────────────

import numpy as np


# ──────────────────────────────────────────────────────────────────────────────
#  2 · WIR BAUEN UNSERE NULLRAND-FUNKTION MIT np.pad()
# ──────────────────────────────────────────────────────────────────────────────
#  Unsere Funktion nimmt eine beliebige Matrix entgegen und legt über np.pad()
#  einen konstanten Rand aus 0.0 rundherum.

def fuege_nullrand_hinzu(arr: np.ndarray, randbreite: int = 1) -> np.ndarray:
    """Umrahmt ein Array mithilfe von ``np.pad`` rundherum mit Nullen."""
    return np.pad(arr, pad_width=randbreite, mode="constant", constant_values=0.0)


# ──────────────────────────────────────────────────────────────────────────────
#  3 · LIVE-DEMO IM TERMINAL
# ──────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    ursprung = np.ones((2, 3))
    print("Ursprüngliches Array:\n", ursprung)
    print("\nMit Nullrand:\n", fuege_nullrand_hinzu(ursprung))


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Wachstum der Array-Form (.shape) beim Padding:
#     Bei pad_width=k wächst jede Achse auf beiden Seiten um k, also insgesamt
#     um 2 * k (eine 2x3-Matrix wird bei randbreite=1 zu einer 4x5-Matrix).
#
#  2. Zero-Padding mit np.pad():
#     Mit mode="constant" und constant_values=0.0 erzeugt np.pad() eine neue,
#     umrahmte Kopie, ohne das ursprüngliche Array zu verändern.
#
# ══════════════════════════════════════════════════════════════════════════════
