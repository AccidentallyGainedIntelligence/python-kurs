"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 13 · PRAXIS AUFGABE 5
  Eine reproduzierbare 4x12-Zufallsmatrix mit np.random.default_rng() bauen
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Mit dem modernen NumPy-Generator np.random.default_rng(seed) eine
     4x12-Matrix aus gleichverteilten Kommazahlen im Bereich [5.0, 10.0) bauen.
  2. Verstehen, wie ein fester Seed (Startwert) Zufallszahlen für Tests
     hundertprozentig reproduzierbar macht.
  3. Form (.shape), Grenzen (.min() / .max()) und Rundung (np.round()) prüfen.

Stell dir vor, wir simulieren 4 Filialen über 12 Monate mit zufälligen
Testwerten zwischen 5 und 10. Damit automatische Tests bei jedem Durchlauf
dieselben Zahlen prüfen können, übergeben wir dem Generator einen festen Seed:

               Monat 0   Monat 1   ...   Monat 11
             ┌─────────┬─────────┬─────┬─────────┐
  Zeile 0    │  5.xx   │  8.xx   │ ... │  9.xx   │   4 Zeilen x 12 Spalten
  ...        │   ...   │   ...   │ ... │   ...   │   = 48 float64-Werte
  Zeile 3    │  6.xx   │  7.xx   │ ... │  5.xx   │   alle im Bereich [5, 10)
             └─────────┴─────────┴─────┴─────────┘

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  default_rng()│ Moderner NumPy-Zufallsgenerator, der ein eigenes, isoliertes
               │ Generator-Objekt erzeugt (sauberer als globaler Zustand).

  seed         │ Fester Startwert (z. B. 77) für den Zufallsgenerator; derselbe
               │ Seed erzeugt auf jedem Rechner exakt dieselbe Zahlenfolge.

  rng.uniform()│ Liefert gleichverteilte Kommazahlen im halboffenen Intervall
               │ [untere_grenze, obere_grenze) – jeder Wert gleich wahrscheinlich.

  int | None   │ Typ-Hinweis: Der Parameter akzeptiert entweder eine Ganzzahl
               │ (int) oder gar keinen Startwert (None für frischen Zufall).

Automatische Beispieltests (Doctests):
>>> arr = erstelle_zufallsmatrix_4x12(seed=77)
>>> arr.shape
(4, 12)
>>> bool(arr.min() >= 5.0 and arr.max() <= 10.0)
True
>>> arr.dtype == np.float64
True
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR LADEN NUMPY
# ──────────────────────────────────────────────────────────────────────────────

import numpy as np


# ──────────────────────────────────────────────────────────────────────────────
#  2 · WIR ERZEUGEN DIE 4x12-ZUFALLSMATRIX MIT OPTIONALEM SEED
# ──────────────────────────────────────────────────────────────────────────────
#  Zuerst erstellen wir einen lokalen Zufallsgenerator. Danach füllt
#  rng.uniform(5.0, 10.0, size=(4, 12)) alle 48 Zellen in einem Schritt.

def erstelle_zufallsmatrix_4x12(seed: int | None = None) -> np.ndarray:
    """Erzeugt eine 4x12-Matrix gleichverteilter Float-Werte im Bereich [5.0, 10.0)."""
    rng = np.random.default_rng(seed)
    return rng.uniform(5.0, 10.0, size=(4, 12))


# ──────────────────────────────────────────────────────────────────────────────
#  3 · ECKDATEN UND GERUNDETE TABELLE IM TERMINAL ANZEIGEN
# ──────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    matrix = erstelle_zufallsmatrix_4x12(seed=77)
    print("Shape:", matrix.shape, "| Min:", round(float(matrix.min()), 3), "| Max:", round(float(matrix.max()), 3))
    print(np.round(matrix, 2))


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Lokaler Zufallsgenerator statt globalem Zustand:
#     np.random.default_rng(seed) ist der empfohlene NumPy-Standard, weil ein
#     lokales Generator-Objekt andere Programmteile nicht ungewollt beeinflusst.
#
#  2. Reproduzierbarkeit durch Seed:
#     Mit einem festen Seed (z. B. seed=77) sind Zufallsexperimente, Simulationen
#     und automatisierte Tests jederzeit identisch wiederholbar.
#
# ══════════════════════════════════════════════════════════════════════════════
