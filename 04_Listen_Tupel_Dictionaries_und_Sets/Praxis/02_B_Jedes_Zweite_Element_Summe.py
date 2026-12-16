"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 04 · PRAXIS 2
  Jedes zweite Listenelement per Slicing [::2] auswählen und summieren
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Mit Slicing und Schrittweite 2 ([::2]) jedes zweite Element aus einer
     Zahlenliste extrahieren.
  2. Die gefilterte Teilliste mit der eingebauten Funktion sum() aufsummieren.

Stell dir vor, ein Sensor liefert 20 Messwerte im Sekundentakt und wir wollen
zur Auswertung nur jeden zweiten Messwert übernehmen und aufaddieren:

  Index:    0    1    2    3    4    5   ...
  Werte:  [ 14,  63,  28,  91,  35,  12, ... ]
            ▲         ▲         ▲
            └─────────┴─────────┴──► input_liste[::2] -> [14, 28, 35, ...]

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  [::2]      │ Slicing ohne start/stop und mit step = 2: Beginnt bei Index 0,
             │ läuft bis zum Ende und springt immer um 2 Positionen weiter.

  sum()      │ Eingebaute Funktion, die alle numerischen Werte einer Liste
             │ oder Sequenz direkt zu einer Gesamtsumme addiert.
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR LEGEN DIE AUSGANGSLISTE AN UND WÄHLEN JEDES ZWEITE ELEMENT
# ──────────────────────────────────────────────────────────────────────────────
#  Mit input_liste[::2] erzeugt Python eine brandneue Liste aus den Indizes
#  0, 2, 4, ..., 18 — die Originalliste bleibt unverändert.

input_liste = [
    14, 63, 28, 91, 35, 12, 47, 84, 52, 19,
    66, 8, 31, 75, 44, 27, 59, 82, 16, 70,
]

neue_liste = input_liste[::2]


# ──────────────────────────────────────────────────────────────────────────────
#  2 · WIR BERECHNEN DIE GESAMTSUMME MIT sum()
# ──────────────────────────────────────────────────────────────────────────────
#  sum(neue_liste) addiert alle zehn ausgewählten Werte in einem einzigen Schritt.

gesamtsumme = sum(neue_liste)

print("Jedes zweite Element:", neue_liste)
print("Summe der neuen Liste:", gesamtsumme)


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Slicing mit Schrittweite (Step):
#     liste[::2] wählt beginnend bei Index 0 jedes zweite Element (alle geraden
#     Indizes) aus und erzeugt eine neue Liste.
#
#  2. Aggregation mit sum():
#     Die eingebaute Funktion sum(sequenz) summiert alle enthaltenen Zahlen
#     effizient ohne manuelle for-Schleife.
#
# ══════════════════════════════════════════════════════════════════════════════
