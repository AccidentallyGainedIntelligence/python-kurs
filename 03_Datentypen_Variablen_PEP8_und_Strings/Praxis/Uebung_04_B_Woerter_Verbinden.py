"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 03 · ÜBUNG 4
  Zwei Zeichenketten mit + und einem Leerzeichen verketten
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Verstehen, wie der Plus-Operator (+) zwei Zeichenketten lückenlos
     aneinanderhängt (Konkatenation).
  2. Wissen, warum wir für ein Leerzeichen zwischen zwei Wörtern ausdrücklich
     " " dazwischensetzen müssen.

Stell dir vor, ein Formular speichert Vor- und Nachname oder Grußwörter in
getrennten Feldern. Beim Zusammenbauen mit + fügt Python von sich aus kein
Leerzeichen ein — das setzen wir gezielt selbst:

  "Guten" + "Tag"        ──►  "GutenTag"   (zusammengeklebt!)
  "Guten" + " " + "Tag"  ──►  "Guten Tag"  (sauber getrennt!)

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  Konkate-   │ Fachbegriff für das Aneinanderhängen (Verketten) mehrerer
  nation     │ Zeichenketten mit dem Operator +.

  " "        │ Eine eigene Zeichenkette der Länge 1, die genau ein einzelnes
             │ Leerzeichen enthält.
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR VERBINDEN BEIDE WÖRTER ZU EINEM SAUBEREN GRUSS
# ──────────────────────────────────────────────────────────────────────────────
#  Erst kleben wir " " an "Guten" ("Guten "), danach hängen wir "Tag" an und
#  geben das fertige Ergebnis aus.

wort1 = "Guten"
wort2 = "Tag"

ergebnis = wort1 + " " + wort2
print(ergebnis)


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. String-Konkatenation mit +:
#     Der Operator + verbindet Zeichenketten direkt ohne automatisches
#     Trennzeichen; gewünschte Leer- oder Satzzeichen müssen explizit als
#     eigene Zeichenketten dazwischengefügt werden.
#
# ══════════════════════════════════════════════════════════════════════════════
