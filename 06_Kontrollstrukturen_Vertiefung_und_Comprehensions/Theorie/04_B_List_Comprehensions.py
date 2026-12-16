"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 06 · THEORIE 4
  Neue Listen kompakt erzeugen mit List Comprehensions
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Verstehen, wie eine klassische for-Schleife mit .append() in eine einzige,
     gut lesbare List Comprehension umgeschrieben wird.
  2. Mit einem angehängten if-Filter gezielt nur passende Elemente verarbeiten.

Stell dir vor, wir haben eine Preisliste und wollen alle Werte verdoppeln oder
nur bestimmte Einträge herausfiltern. Statt erst eine leere Liste anzulegen und
Element für Element per .append() anzuhängen, baut eine List Comprehension die
fertige Liste direkt in einem Ausdruck auf.

Der Aufbau einer List Comprehension im Überblick:

  [  zahl ** 2     for zahl in zahlen     if zahl % 2 == 0  ]
     ─────────     ──────────────────     ────────────────
     1. Was soll   2. Woher kommen        3. Optionaler Filter:
        rein?         die Elemente?          nur wenn wahr!

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  List       │ Kompakte Python-Syntax in eckigen Klammern, um aus einer
  Compreh.   │ vorhandenen Sequenz direkt eine neue, veränderte Liste zu bauen.

  ** 2       │ Potenz-Operator: Berechnet das Quadrat einer Zahl (z. B. 4 ** 2
             │ ergibt 16).

  if-Filter  │ Optionale Bedingung am Ende der Comprehension: Nur Elemente, bei
             │ denen die Bedingung True ist, landen in der neuen Liste.
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR VERGLEICHEN LANGFORM UND LIST COMPREHENSION DIREKT NEBENEINANDER
# ──────────────────────────────────────────────────────────────────────────────
#  Beide Varianten erzeugen exakt dasselbe Ergebnis [2, 4, 6, 8, 10, 12].
#  Die List Comprehension spart die leere Startliste und den .append()-Aufruf.

zahlen = [1, 2, 3, 4, 5, 6]

doppelt_lang = []
for zahl in zahlen:
    doppelt_lang.append(zahl * 2)

doppelt_kurz = [zahl * 2 for zahl in zahlen]

print("Verdoppelt (Langform):", doppelt_lang)
print("Verdoppelt (Kurzform):", doppelt_kurz)


# ──────────────────────────────────────────────────────────────────────────────
#  2 · JETZT KOMBINIEREN WIR UMWANDLUNG UND FILTER IN EINER ZEILE
# ──────────────────────────────────────────────────────────────────────────────
#  Hier nehmen wir aus "zahlen" nur die geraden Werte (2, 4, 6) und quadrieren
#  sie direkt zu [4, 16, 36]. Ungerade Zahlen fallen durch den if-Filter raus.

gerade_quadrate = [zahl ** 2 for zahl in zahlen if zahl % 2 == 0]
print("Quadrate gerader Zahlen:", gerade_quadrate)


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Grundsyntax der List Comprehension:
#     [ausdruck for element in sequenz] erzeugt stets eine neue Liste, ohne
#     die Ursprungsliste zu verändern.
#
#  2. Filtern mit angehängtem if:
#     [ausdruck for element in sequenz if bedingung] wertet den Ausdruck nur
#     für jene Elemente aus, die den Filter bestehen.
#
#  3. Lesbarkeit vor Kompaktheit:
#     Für einfache Transformationen und Filter sind Comprehensions ideal; bei
#     komplexer, mehrstufiger Logik bleibt eine klassische for-Schleife klarer.
#
# ══════════════════════════════════════════════════════════════════════════════
