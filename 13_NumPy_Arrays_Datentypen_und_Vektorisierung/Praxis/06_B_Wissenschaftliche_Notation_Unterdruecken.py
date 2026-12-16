"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 13 · PRAXIS AUFGABE 6
  Kleine Zahlen leserlich ausgeben: Wissenschaftliche Notation unterdrücken
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Mit np.random.seed(77) eine reproduzierbare 3x3-Matrix aus sehr kleinen
     Kommazahlen (Division durch 1000) erzeugen.
  2. Mit np.array2string(..., suppress_small=True) die wissenschaftliche
     Exponentialschreibweise (z. B. 9.19e-04) sauber unterdrücken.
  3. Verstehen, warum np.array2string() oft sauberer ist als das globale
     Umstellen über np.set_printoptions().

Stell dir vor, wir exportieren Zinssätze oder winzige Messabweichungen für
einen Geschäftsbericht. Für Menschen liest sich eine klare Dezimalzahl viel
angenehmer als eine Exponentialschreibweise:

  Standard-Ausgabe:   9.19109032e-04   (schwer auf einen Blick zu erfassen)
                            │
                            v  np.array2string(..., precision=6, suppress_small=True)
  Dezimal-Ausgabe:    0.000919         (sofort verständlich)

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  1e3            │ Kurzschreibweise für 1 mal 10 hoch 3, also genau 1000.0;
                 │ die Division "/ 1e3" verkleinert alle 9 Matrixwerte zugleich.

  array2string() │ Wandelt ein einzelnes NumPy-Array gezielt in einen schön
                 │ formatierten Text (str) um, ohne andere Ausgaben zu ändern.

  precision=6    │ Begrenzt die Darstellung auf 6 sichtbare Nachkommastellen.

  suppress_small │ Schaltet die wissenschaftliche "e-04"-Schreibweise für sehr
                 │ kleine Zahlen aus und erzwingt die normale Dezimalform.

Automatische Beispieltests (Doctests):
>>> text = formatiere_ohne_wissenschaftliche_notation()
>>> "e-" not in text.lower() and "0.000919" in text
True
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR LADEN NUMPY
# ──────────────────────────────────────────────────────────────────────────────

import numpy as np


# ──────────────────────────────────────────────────────────────────────────────
#  2 · KLEINE ZUFALLSWERTE ERZEUGEN UND LESERLICH FORMATIEREN
# ──────────────────────────────────────────────────────────────────────────────
#  Zuerst setzen wir den festen Startwert 77 und teilen die 3x3-Zufallsmatrix
#  vektorisiert durch 1000. Danach formatiert np.array2string() genau diesen
#  Rückgabewert als sauberen Dezimaltext.

def formatiere_ohne_wissenschaftliche_notation() -> str:
    """Erzeugt ``rand_arr`` mit ``seed=77`` und formatiert es ohne ``e-04``-Notation."""
    np.random.seed(77)
    rand_arr = np.random.random([3, 3]) / 1e3
    return np.array2string(rand_arr, precision=6, suppress_small=True)


# ──────────────────────────────────────────────────────────────────────────────
#  3 · FORMATIERTE 3x3-MATRIX IM TERMINAL AUSGEBEN
# ──────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    print(formatiere_ohne_wissenschaftliche_notation())


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Lokale vs. globale Ausgabeformatierung:
#     np.array2string(..., precision=6, suppress_small=True) formatiert gezielt
#     ein einzelnes Array als String, während np.set_printoptions(suppress=True)
#     die globale Druckeinstellung für alle weiteren Arrays im Programm ändert.
#
#  2. Reproduzierbare Skalierung:
#     Mit festem Seed und vektorisierter Division (/ 1e3) lassen sich kleine
#     Gleitkommazahlen gezielt und wiederholbar testen.
#
# ══════════════════════════════════════════════════════════════════════════════
