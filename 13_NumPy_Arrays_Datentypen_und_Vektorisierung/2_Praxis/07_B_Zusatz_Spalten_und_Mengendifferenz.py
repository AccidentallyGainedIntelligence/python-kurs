"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 13 · PRAXIS ZUSATZAUFGABEN 1 BIS 3
  Spalten herausschneiden, gezielt austauschen und Mengendifferenz berechnen
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Per 2D-Slicing arr[:, 2] eine einzelne Spalte aus allen Zeilen einer
     Matrix extrahieren.
  2. Mit np.delete(..., axis=1) und np.insert(..., axis=1) eine Spalte sauber
     entfernen und durch neue Werte ersetzen, ohne das Original zu verändern.
  3. Mit np.setdiff1d(a, b) alle Elemente aus a entfernen, die auch in b stehen.

Im Arbeitsalltag bereinigen wir ständig Tabellen: Wir greifen uns eine
Preisspalte heraus, korrigieren eine fehlerhafte Rabattspalte oder streichen
bereits erledigte Bestellnummern aus einer offenen Liste:

  1) Spalte 2 lesen:   ┌────┬────┬────┐       2) Mengendifferenz a ohne b:
     arr[:, 2]         │ 10 │ 20 │[30]│          a = [10, 20, 30, 40, 50, 60]
                       │ 40 │ 50 │[60]│          b = [30, 40, 50, 70, 80, 90]
                       │ 70 │ 80 │[90]│          ────────────────────────────
                       └────┴────┴────┘          Ergebnis: [10, 20, 60]

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  arr[:, 2]      │ 2D-Slicing: ":" vor dem Komma wählt alle Zeilen, "2" nach
                 │ dem Komma die dritte Spalte (nullbasierte Zählung 0, 1, 2).

  np.delete()    │ Erstellt eine neue Matrix ohne den angegebenen Zeilen- oder
                 │ Spaltenindex (axis=0 löscht Zeilen, axis=1 löscht Spalten).

  np.insert()    │ Fügt Werte an einer gewünschten Position ein und liefert
                 │ ebenfalls eine neue Kopie zurück (Original bleibt heil).

  np.setdiff1d() │ Berechnet die Mengendifferenz (a ohne b): liefert alle
                 │ eindeutigen Werte aus a, die nicht in b vorkommen, sortiert.

Automatische Beispieltests (Doctests):
>>> extrahiere_dritte_spalte(np.array([[10, 20, 30], [40, 50, 60], [70, 80, 90]])).tolist()
[30, 60, 90]
>>> ersetze_zweite_spalte(np.array([[15, 28, 61], [74, 19, 33], [42, 85, 57]]), np.array([[99, 99, 99]])).tolist()
[[15, 99, 61], [74, 99, 33], [42, 99, 57]]
>>> entferne_elemente(np.array([10, 20, 30, 40, 50, 60]), np.array([30, 40, 50, 70, 80, 90])).tolist()
[10, 20, 60]
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR LADEN NUMPY
# ──────────────────────────────────────────────────────────────────────────────

import numpy as np


# ──────────────────────────────────────────────────────────────────────────────
#  2 · ZUSATZ 1: DIE DRITTE SPALTE AUS JEDER ZEILE HERAUSLESEN
# ──────────────────────────────────────────────────────────────────────────────
#  Weil Python ab 0 zählt, hat die dritte Spalte den Index 2. Mit arr[:, 2]
#  holen wir uns aus jeder Zeile genau diesen dritten Wert.

def extrahiere_dritte_spalte(arr: np.ndarray) -> np.ndarray:
    """Extrahiert per 2D-Slicing ``[:, 2]`` aus jeder Zeile die dritte Spalte (Index 2)."""
    return arr[:, 2]


# ──────────────────────────────────────────────────────────────────────────────
#  3 · ZUSATZ 2: DIE ZWEITE SPALTE LÖSCHEN UND NEU EINSETZEN
# ──────────────────────────────────────────────────────────────────────────────
#  In zwei klaren Schritten entfernen wir zuerst Spalte Index 1 (axis=1) und
#  fügen an exakt derselben Stelle unsere neue Spalte wieder ein.

def ersetze_zweite_spalte(sample_array: np.ndarray, new_column: np.ndarray) -> np.ndarray:
    """Löscht Spalte Index 1 mit ``np.delete`` und fügt ``new_column`` mit ``np.insert`` ein."""
    ohne_zweite = np.delete(sample_array, 1, axis=1)
    return np.insert(ohne_zweite, 1, new_column, axis=1)


# ──────────────────────────────────────────────────────────────────────────────
#  4 · ZUSATZ 3: MENGENDIFFERENZ (ALLES AUS a, WAS NICHT IN b STEHT)
# ──────────────────────────────────────────────────────────────────────────────
#  Mit np.setdiff1d(a, b) streichen wir in einem Schritt alle Einträge aus a,
#  die ebenfalls in b auftauchen.

def entferne_elemente(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    """Liefert die Mengendifferenz ``a \\ b`` mithilfe von ``np.setdiff1d``."""
    return np.setdiff1d(a, b)


# ──────────────────────────────────────────────────────────────────────────────
#  5 · ALLE DREI ZUSATZAUFGABEN LIVE IM TERMINAL PRÜFEN
# ──────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    bsp1 = np.array([[10, 20, 30], [40, 50, 60], [70, 80, 90]])
    print("Zusatz 1 (3. Spalte):", extrahiere_dritte_spalte(bsp1))

    sample_array = np.array([[15, 28, 61], [74, 19, 33], [42, 85, 57]])
    new_column = np.array([[99, 99, 99]])
    print("Zusatz 2 (2. Spalte ersetzt):\n", ersetze_zweite_spalte(sample_array, new_column))

    a = np.array([10, 20, 30, 40, 50, 60])
    b = np.array([30, 40, 50, 70, 80, 90])
    print("Zusatz 3 (a ohne b):", entferne_elemente(a, b))


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Achsen-Slicing in 2D-Arrays:
#     arr[:, k] wählt alle Zeilen und Spalte k (nullbasiert) und liefert ein
#     eindimensionales Ergebnis-Array.
#
#  2. Strukturänderungen entlang einer Achse:
#     np.delete(..., axis=1) und np.insert(..., axis=1) arbeiten spaltenweise
#     und erzeugen jeweils eine neue Kopie, sodass das Original unverändert bleibt.
#
#  3. Mengenoperationen auf 1D-Arrays:
#     np.intersect1d(a, b) liefert die Schnittmenge (in beiden), np.setdiff1d(a, b)
#     die Mengendifferenz (in a, aber nicht in b) – beides sortiert und ohne Duplikate.
#
# ══════════════════════════════════════════════════════════════════════════════
