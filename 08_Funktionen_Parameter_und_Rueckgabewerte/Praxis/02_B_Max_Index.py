"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 08 · PRAXISAUFGABE 2
  Funktion `max_index`: Position des ersten Höchstwertes sicher finden
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Mit `enumerate()` gleichzeitig Index und Wert einer Liste durchlaufen.
  2. Verstehen, warum ein strikter Vergleich (`>`) bei Gleichstand exakt das
     erste Vorkommen behält.
  3. Den Randfall einer leeren Liste sauber mit `-1` abfangen.

Aufgabenstellung:
Entwickle eine Funktion `max_index`, die für eine übergebene Zahlenliste die
Position (den Index) des höchsten Wertes ermittelt. Kommt der Höchstwert
mehrfach vor, zählt ausschließlich das erste Vorkommen. Für eine leere Liste
wird `-1` zurückgegeben.

Stell dir vor, wir suchen in einer Woche den ersten Tag mit dem höchsten Umsatz:

  Index:    0     1     2     3     4
          ┌───┬────┬───┬────┬───┐
  Werte:  │ 5 │ 14 │ 7 │ 14 │ 1 │
          └───┴────┴───┴────┴───┘
                ▲         ▲
                │         └─ 14 > 14 ist False ──▶ bleibt bei Index 1!
                └─ erster Treffer: bester_index = 1

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  Index      │ Die nullbasierte Position eines Elements in einer Liste: Das
             │ erste Element hat Index `0`, das zweite Index `1` usw.

  enumerate  │ Eingebaute Funktion, die uns in einer `for`-Schleife zu jedem
             │ Element automatisch seine laufende Nummer (`index, wert`) liefert.

  Sentinel   │ Ein vereinbarter Sonderwert wie `-1`, der signalisiert, dass kein
  (-1)       │ gültiger Listenindex existiert (hier bei einer leeren Liste).
"""


# ──────────────────────────────────────────────────────────────────────────────
#  1 · DEN INDEX DES ERSTEN MAXIMUMS PER SCHLEIFE BESTIMMEN
# ──────────────────────────────────────────────────────────────────────────────
#  Zuerst fangen wir die leere Liste mit `if not zahlen: return -1` ab, damit
#  der Zugriff auf `zahlen[0]` niemals mit einem `IndexError` abstürzt.
#  Danach merken wir uns Startindex `0` und Startwert `zahlen[0]` – das klappt
#  sogar bei rein negativen Zahlenlisten zuverlässig!

def max_index(zahlen: list[float]) -> int:
    """Liefert den Index des ersten größten Elements oder -1 bei leerer Liste.

    >>> max_index([5, 14, 7, 14, 1])
    1
    >>> max_index([-12, -4, -9])
    1
    >>> max_index([])
    -1
    """
    if not zahlen:
        return -1

    bester_index = 0
    bester_wert = zahlen[0]
    for index, wert in enumerate(zahlen):
        # Strikter Vergleich `>` (nicht `>=`), damit bei Gleichstand der erste Index bleibt.
        if wert > bester_wert:
            bester_wert = wert
            bester_index = index
    return bester_index


# ──────────────────────────────────────────────────────────────────────────────
#  2 · LIVE-TEST MIT DOPPELTEM MAXIMUM UND LEERER LISTE
# ──────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    print("Index Maximum [5, 14, 7, 14, 1]:", max_index([5, 14, 7, 14, 1]))
    print("Index leere Liste []:", max_index([]))


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Initialisierung mit `zahlen[0]`:
#     Bei der Maximumsuche niemals mit `0` als Startwert beginnen, sonst
#     scheitern rein negative Listen wie `[-12, -4, -9]`.
#
#  2. Strikter Vergleich (`>` statt `>=`):
#     `>` aktualisiert den Index nur bei einem echt größeren Wert – so bleibt
#     bei mehreren gleichen Höchstwerten automatisch der erste Index erhalten.
#
#  3. Randfallprüfung vor Indexzugriff:
#     Vor dem Zugriff auf `zahlen[0]` immer prüfen, ob die Liste leer ist.
#
# ══════════════════════════════════════════════════════════════════════════════
