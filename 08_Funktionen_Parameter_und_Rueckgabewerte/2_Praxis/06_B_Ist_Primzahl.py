"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 08 · PRAXISAUFGABE 6 (VARIANTE)
  Primzahl-Prüfung mit `while`-Schleife und Wahrheitswert (`bool`)
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Verstehen, welche Zahlen überhaupt Primzahlen sein können (`zahl >= 2`).
  2. Erkennen, warum wir Teiler nur bis zur Quadratwurzel (`teiler * teiler <= zahl`)
     prüfen müssen – komplett ohne Fließkomma-Rechnung.
  3. Frühen Abbruch (`return False`) beim ersten gefundenen Teiler anwenden.

Aufgabenstellung:
Implementiere eine Funktion, die fuer eine ganze Zahl bestimmt, ob es sich um
eine Primzahl handelt, und das Ergebnis als Wahrheitswert (`bool`) liefert.

Warum reicht die Prüfung bis zur Quadratwurzel? Wenn `zahl = a * b` gilt, kann
nicht gleichzeitig `a` und `b` größer als die Wurzel sein:

  Beispiel 36:  2 * 18, 3 * 12, 4 * 9, 6 * 6   ◄── ab 6 wiederholen sich Paare!
  Daher genügt: while teiler * teiler <= zahl

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  Primzahl   │ Eine ganze Zahl größer als 1, die ausschließlich durch 1 und
             │ sich selbst ohne Rest teilbar ist (z. B. 2, 3, 5, 7, 19).

  Modulo (%) │ Liefert den ganzzahligen Divisionsrest: `zahl % teiler == 0`
             │ bedeutet, dass `teiler` die Zahl ohne Rest teilt.

  bool       │ Wahrheitswert (`True` oder `False`) – ideal für Prüf-Funktionen,
             │ deren Name mit `ist_...` beginnt.

Automatische Beispieltests (Doctests):
>>> ist_primzahl(2)
True
>>> ist_primzahl(19)
True
>>> ist_primzahl(1)
False
>>> ist_primzahl(21)
False
>>> ist_primzahl(-5)
False
"""


# ──────────────────────────────────────────────────────────────────────────────
#  1 · PRIMZAHL-PRÜFUNG OHNE FLIESSKOMMA-WURZEL
# ──────────────────────────────────────────────────────────────────────────────
#  Alle Zahlen unter 2 (0, 1 und negative Zahlen) sind per Definition keine
#  Primzahlen. Danach testen wir ab `teiler = 2`, solange `teiler * teiler <= zahl`
#  gilt. Finden wir einen Teiler mit Rest 0, brechen wir sofort mit `False` ab.

def ist_primzahl(zahl: int) -> bool:
    """Prueft, ob `zahl` eine Primzahl ist (nur durch 1 und sich selbst teilbar)."""
    if zahl < 2:
        return False

    # Es reicht, Teiler bis zur Quadratwurzel von `zahl` zu pruefen
    teiler = 2
    while teiler * teiler <= zahl:
        if zahl % teiler == 0:
            return False
        teiler += 1

    return True


# ──────────────────────────────────────────────────────────────────────────────
#  2 · LIVE-TEST MIT TYPISCHEN GRENZFÄLLEN
# ──────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    for testzahl in (0, 1, 2, 5, 9, 19, 21, 23):
        print(f"{testzahl:2d} -> Primzahl? {ist_primzahl(testzahl)}")


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Definition einer Primzahl:
#     0, 1 und negative Zahlen sind keine Primzahlen; 2 ist die kleinste und
#     einzige gerade Primzahl.
#
#  2. Laufzeit-Optimierung bis zur Wurzel:
#     Die Bedingung `teiler * teiler <= zahl` prüft exakt bis zur Quadratwurzel
#     mit reiner Ganzzahl-Arithmetik – schneller und ohne Rundungsfehler.
#
# ══════════════════════════════════════════════════════════════════════════════
