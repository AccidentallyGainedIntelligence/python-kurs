"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 13 · PRAXIS AUFGABE 4
  Gemeinsame Elemente zweier Arrays finden (Schnittmenge mit np.intersect1d)
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Aus zwei eindimensionalen NumPy-Arrays alle Werte herausfinden, die in
     beiden Arrays vorkommen.
  2. Mit np.intersect1d() automatisch Duplikate entfernen und das Ergebnis
     aufsteigend sortiert erhalten.
  3. Verstehen, warum diese Mengenoperation im Datenabgleich verschachtelte
     Schleifen ersetzt.

Stell dir vor, wir gleichen zwei Kundennummern-Listen ab: Welche Kunden stehen
sowohl im Newsletter-Export als auch in der Bestell-Datenbank? Genau das löst
die Schnittmenge:

  ARRAY_1:  [ 3,  5,  7,  5,  8,  9,  3, 11, 12,  9 ]
  ARRAY_2:  [ 2,  5, 14,  9,  2, 11,  6,  9, 15,  4 ]
                     │            │       │
                     v            v       v
  Schnittmenge:    ┌────┬────┬────┐
                   │  5 │  9 │ 11 │   (sortiert & ohne Duplikate)
                   └────┴────┴────┘

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  Schnittmenge │ Alle Werte, die sowohl im ersten als auch im zweiten Array
               │ vorkommen – jeder gemeinsame Treffer erscheint genau einmal.

  np.intersect1d│ NumPy-Funktion für 1D-Schnittmengen: findet Treffer in
               │ C-Tempo, streicht Duplikate und sortiert direkt aufsteigend.

  .tolist()    │ Wandelt das Ergebnis-Array bei Bedarf wieder in eine normale
               │ Python-Liste um (z. B. für einfache Vergleiche im Doctest).

Automatische Beispieltests (Doctests):
>>> finde_gemeinsame_elemente(ARRAY_1, ARRAY_2).tolist()
[5, 9, 11]
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR LADEN NUMPY UND LEGEN BEIDE BEISPIEL-ARRAYS AN
# ──────────────────────────────────────────────────────────────────────────────
#  Beide Arrays enthalten absichtlich doppelte Zahlen (wie die 9), damit wir
#  direkt sehen, dass unsere Schnittmenge Duplikate zuverlässig entfernt.

import numpy as np

ARRAY_1 = np.array([3, 5, 7, 5, 8, 9, 3, 11, 12, 9])
ARRAY_2 = np.array([2, 5, 14, 9, 2, 11, 6, 9, 15, 4])


# ──────────────────────────────────────────────────────────────────────────────
#  2 · SCHNITTMENGE MIT np.intersect1d() BERECHNEN
# ──────────────────────────────────────────────────────────────────────────────
#  Statt zwei verschachtelte Schleifen von Hand zu bauen, erledigt
#  np.intersect1d() Abgleich, Entduplizierung und Sortierung in einem Schritt.

def finde_gemeinsame_elemente(arr1: np.ndarray, arr2: np.ndarray) -> np.ndarray:
    """Liefert die sortierte Schnittmenge ohne Duplikate via ``np.intersect1d``."""
    return np.intersect1d(arr1, arr2)


# ──────────────────────────────────────────────────────────────────────────────
#  3 · LIVE-AUSGABE IM TERMINAL
# ──────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    print("Array 1:    ", ARRAY_1)
    print("Array 2:    ", ARRAY_2)
    print("Gemeinsam:  ", finde_gemeinsame_elemente(ARRAY_1, ARRAY_2))


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Eigenschaften von np.intersect1d(arr1, arr2):
#     Die Funktion liefert immer ein eindimensionales, aufsteigend sortiertes
#     NumPy-Array ohne Duplikate mit allen Werten, die in beiden Eingaben
#     vorkommen.
#
#  2. Effizienz gegenüber verschachtelten Schleifen:
#     Intern sortiert und vergleicht NumPy in kompiliertem C-Code, was bei
#     großen ID-Listen drastisch schneller ist als paarweise Python-Schleifen.
#
# ══════════════════════════════════════════════════════════════════════════════
