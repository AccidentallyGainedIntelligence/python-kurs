"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 05 · PRAXIS 1
  Vor- und Nachnamen aus zwei Listen über den Index kombinieren
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Zwei getrennte, gleich lange Listen positionsweise zusammenführen.
  2. Den eleganten Weg über eine for-Schleife mit range(len(...)) anwenden.
  3. Dieselbe Aufgabe im direkten Vergleich mit einer while-Schleife lösen.

Stell dir vor, wir bekommen aus einer Tabellenkalkulation zwei getrennte
Spalten: eine Liste mit Vornamen und eine zweite mit Nachnamen. Für ein
Namensschild oder eine Teilnehmerliste müssen wir die passenden Paare wieder
zusammenfügen.

So ordnet derselbe Index beide Listen sauber einander zu:

  Index:            0          1          2          3
                ┌──────────┬──────────┬──────────┬──────────┐
  vorname_liste │ "Hannah" │ "Jonas"  │ "Miriam" │ "Lukas"  │
                ├──────────┼──────────┼──────────┼──────────┤
  nachname_liste│ "Weber"  │ "Keller" │ "Hofmann"│ "Bauer"  │
                └──────────┴──────────┴──────────┴──────────┘

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  Index      │ Positionsnummer in einer Liste, beginnend bei 0. Mit demselben
             │ Index greifen wir in beiden Listen auf das zusammengehörige Paar.

  len()      │ Ermittelt die Anzahl der Elemente einer Liste – hier 4 Einträge.

  range()    │ Erzeugt mit range(4) die gültigen Indexwerte 0, 1, 2 und 3,
             │ sodass wir genau bis zum letzten Listeneintrag laufen.

  for/while  │ Zwei Schleifenarten: for zählt den Index automatisch hoch, bei
             │ while verwalten wir Zähler und Abbruchbedingung selbst.

  zaehler+=1 │ Kurzform für "zaehler = zaehler + 1": Erhöht die Zählvariable
             │ in jeder Runde um 1, damit die while-Schleife sicher endet.
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR LEGEN DIE BEIDEN ZUSAMMENGEHÖRIGEN LISTEN AN
# ──────────────────────────────────────────────────────────────────────────────
#  Beide Listen haben exakt 4 Elemente. Index 0 gehört zu Hannah Weber,
#  Index 1 zu Jonas Keller und so weiter.

vorname_liste = ["Hannah", "Jonas", "Miriam", "Lukas"]
nachname_liste = ["Weber", "Keller", "Hofmann", "Bauer"]


# ──────────────────────────────────────────────────────────────────────────────
#  2 · LÖSUNG 1: ELEGANTER DURCHLAUF MIT for UND range(len(...))
# ──────────────────────────────────────────────────────────────────────────────
#  len(vorname_liste) liefert 4, und range(4) erzeugt automatisch 0, 1, 2, 3.
#  In jeder Runde lesen wir mit [index] aus beiden Listen den passenden Wert
#  und fügen beide über einen f-String zu einem vollständigen Namen zusammen.

for index in range(len(vorname_liste)):
    print(f"{vorname_liste[index]} {nachname_liste[index]}")


# ──────────────────────────────────────────────────────────────────────────────
#  3 · LÖSUNG 2: DIESELBE AUFGABE ZUM VERGLEICH MIT while
# ──────────────────────────────────────────────────────────────────────────────
#  Damit wir den Unterschied direkt sehen, bauen wir denselben Ablauf einmal
#  mit while nach. Hier müssen wir drei Dinge selbst erledigen: Zähler bei 0
#  starten, die Grenze (< len(...)) prüfen und zaehler += 1 nicht vergessen.

zaehler = 0
while zaehler < len(vorname_liste):
    print(vorname_liste[zaehler], nachname_liste[zaehler])
    zaehler += 1

print()


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Parallele Listen über Indizes:
#     Wenn zwei gleich lange Listen logisch zusammengehörige Daten speichern,
#     ermöglicht derselbe Index in beiden Listen den paarweisen Zugriff.
#
#  2. for vs. while bei bekannter Anzahl:
#     Die for-Schleife mit range(len(...)) ist weniger fehleranfällig, weil sie
#     den Index automatisch hochzählt und eine vergessene Zählererhöhung
#     (Endlosschleife) ausschließt.
#
#  3. Gültiger Indexbereich:
#     Eine Liste der Länge n besitzt die Indizes 0 bis n - 1. Ein Zugriff auf
#     Index n führt zu einem IndexError.
#
# ══════════════════════════════════════════════════════════════════════════════
