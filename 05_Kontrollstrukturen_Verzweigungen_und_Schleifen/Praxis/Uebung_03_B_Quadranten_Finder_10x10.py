"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 05 · ÜBUNG 3
  Quadranten-Finder im 10×10-Koordinatensystem mit klaren Grenzregeln
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Koordinaten (x, y) zuerst auf ihren gültigen Wertebereich (0 bis 10)
     prüfen und Sonderfälle wie den Mittelpunkt (5, 5) sauber vorziehen.
  2. Mit klaren Ungleichungen (< 5 vs. >= 5) eine lückenlose Zuordnung in
     alle vier Quadranten programmieren.
  3. Die Funktion mit einer Liste aus Testpunkten systematisch überprüfen.

Stell dir vor, ein Benutzer tippt auf ein 10×10-Steuerfeld oder eine digitale
Karte. Unser Programm bekommt die Koordinaten (x, y) und muss eindeutig
entscheiden, welcher Bereich getroffen wurde – auch genau auf den Trennlinien!

So ist unser 10×10-Feld aufgeteilt (Wert 5 zählt nach oben bzw. rechts):

  y = 10 ┌──────────────┬──────────────┐
         │  Quadrant 1  │  Quadrant 2  │
         │ (Oben Links) │ (Oben Rechts)│
  y =  5 ├──────────────┼── (5,5)=Mitte┤
         │  Quadrant 3  │  Quadrant 4  │
         │(Unten Links) │(Unten Rechts)│
  y =  0 └──────────────┴──────────────┘
        x = 0          x = 5          x = 10

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  def        │ Definiert eine wiederverwendbare Funktion mit den Parametern
             │ x und y sowie dem Rückgabetyp str (Typ-Hinweis "-> str").

  0<=x<=10   │ Verketteter Vergleich in Python: Prüft in einem Ausdruck, ob x
             │ mindestens 0 und höchstens 10 ist.

  Early      │ Sofortiges Verlassen der Funktion per return, sobald ein Fall
  Return     │ eindeutig geklärt ist – spart verschachtelte else-Blöcke.

  :2d        │ Formatierung im f-String: Gibt eine Ganzzahl rechtsbündig auf
             │ mindestens 2 Zeichen Breite aus, damit alle Zeilen fluchten.
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR BAUEN DIE FUNKTION finde_quadrant(x, y)
# ──────────────────────────────────────────────────────────────────────────────
#  Die Reihenfolge der Prüfungen ist entscheidend:
#  1. Zuerst fangen wir Punkte außerhalb von 0..10 ab.
#  2. Danach prüfen wir den Sonderfall (5, 5) – stünde er erst später, würde
#     die Bedingung "x >= 5 and y >= 5" ihn fälschlich zu Quadrant 2 schicken.
#  3. Schließlich ordnen wir alle vier Quadranten lückenlos zu.

def finde_quadrant(x: int, y: int) -> str:
    if not (0 <= x <= 10 and 0 <= y <= 10):
        return "Außerhalb des 10x10-Feldes"

    if x == 5 and y == 5:
        return "Mitte"

    if x < 5 and y >= 5:
        return "Quadrant 1 (Oben Links)"

    if x >= 5 and y >= 5:
        return "Quadrant 2 (Oben Rechts)"

    if x < 5 and y < 5:
        return "Quadrant 3 (Unten Links)"

    return "Quadrant 4 (Unten Rechts)"


# ──────────────────────────────────────────────────────────────────────────────
#  2 · WIR PRÜFEN ZUERST EINEN EINZELFALL UND DANN ALLE GRENZWERTE
# ──────────────────────────────────────────────────────────────────────────────
#  Gute Tests prüfen nicht nur einfache Punkte mitten im Feld, sondern gerade
#  die heiklen Grenzwerte auf den Linien (x = 5 oder y = 5) und den Mittelpunkt.

x = 3
y = 8
print(f"Punkt ({x}, {y}) -> {finde_quadrant(x, y)}")

testpunkte = [
    (2, 8),   # Quadrant 1 (Oben Links)
    (8, 7),   # Quadrant 2 (Oben Rechts)
    (2, 3),   # Quadrant 3 (Unten Links)
    (8, 2),   # Quadrant 4 (Unten Rechts)
    (5, 5),   # Mitte
    (5, 3),   # Grenze x=5 -> rechts, y=3 -> unten -> Quadrant 4
    (3, 5),   # Grenze y=5 -> oben, x=3 -> links -> Quadrant 1
]
print("\nAlle Testfälle:")
for px, py in testpunkte:
    print(f"  ({px:2d}, {py:2d}) -> {finde_quadrant(px, py)}")


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Sonderfälle vor allgemeinen Fällen prüfen:
#     Spezifische Bedingungen wie der Mittelpunkt (x == 5 and y == 5) müssen
#     vor allgemeineren Bereichsprüfungen (x >= 5 and y >= 5) stehen.
#
#  2. Lückenlose Grenzdefinition:
#     Mit striktem "< 5" auf der einen und ">= 5" auf der anderen Seite ist
#     jeder Grenzwert eindeutig zugeordnet – ohne Lücke und ohne Überschneidung.
#
#  3. Grenzwertanalyse beim Testen:
#     Testfälle sollten stets normale Innenpunkte sowie explizite Rand- und
#     Grenzwerte (hier x = 5, y = 5, Mittelpunkt) abdecken.
#
# ══════════════════════════════════════════════════════════════════════════════
