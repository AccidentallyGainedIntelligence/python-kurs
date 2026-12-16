"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 09 · PRAXISAUFGABE 3
  Alle geraden Zahlen einer Liste filtern und sauber aufsummieren
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Mit dem Modulo-Operator (`zahl % 2 == 0`) gerade von ungeraden Zahlen
     trennen.
  2. Mit einer lokalen Summenvariable (`gesamtsumme`) arbeiten – komplett ohne
     globale Zustandsänderung.

Aufgabenstellung:
Entwickle eine Funktion `summiere_gerade_zahlen`, die alle Elemente einer
übergebenen Zahlenliste prüft und die Summe sämtlicher gerader Zahlen liefert.
Beispielwerte: `mehr_zahlen = [11, 84, 42, 37, 65, 28, 91, 54, 120, 19, 76, 63]`

So sortiert unsere Schleife jede Zahl in Sekundenbruchteilen:

  [3, 4, 7, 8, 9, 10]
      │     │      │
      ▼     ▼      ▼
      4  +  8  +  10  =  22    (ungerade Zahlen 3, 7, 9 werden übersprungen)

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  % (Modulo) │ Liefert den Rest der Ganzzahldivision. Bei `zahl % 2 == 0` geht
             │ die Division durch 2 glatt auf – die Zahl ist also gerade.

  lokale     │ `gesamtsumme` existiert ausschließlich innerhalb der Funktion
  Variable   │ und startet bei jedem neuen Funktionsaufruf sauber bei `0`.

Automatische Beispieltests (Doctests):
>>> summiere_gerade_zahlen([3, 4, 7, 8, 9, 10])
22
>>> summiere_gerade_zahlen(mehr_zahlen)
404
"""

mehr_zahlen = [11, 84, 42, 37, 65, 28, 91, 54, 120, 19, 76, 63]


# ──────────────────────────────────────────────────────────────────────────────
#  1 · GERADE ZAHLEN FILTERN UND AUFSUMMIEREN
# ──────────────────────────────────────────────────────────────────────────────
#  Weil `gesamtsumme` eine lokale Variable ist, können wir die Funktion beliebig
#  oft aufrufen – frühere Ergebnisse beeinflussen spätere Aufrufe niemals.

def summiere_gerade_zahlen(liste: list[int]) -> int:
    """Durchläuft `liste` und addiert ausschließlich alle geraden Zahlen."""
    gesamtsumme = 0
    for zahl in liste:
        if zahl % 2 == 0:
            gesamtsumme += zahl
    return gesamtsumme


# ──────────────────────────────────────────────────────────────────────────────
#  2 · LIVE-TEST IM TERMINAL
# ──────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    import doctest

    doctest.testmod(verbose=False)
    print("=== Aufgabe 3: summiere_gerade_zahlen ===")
    print("Summe der geraden Zahlen in mehr_zahlen:", summiere_gerade_zahlen(mehr_zahlen))


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Paritätsprüfung mit Modulo:
#     `zahl % 2 == 0` prüft auf gerade Zahlen, `zahl % 2 != 0` auf ungerade.
#
#  2. Lokaler Akkumulator statt globaler Summe:
#     Eine lokal initialisierte Summenvariable (`gesamtsumme = 0`) macht die
#     Funktion frei von Seiteneffekten und jederzeit wiederverwendbar.
#
# ══════════════════════════════════════════════════════════════════════════════
