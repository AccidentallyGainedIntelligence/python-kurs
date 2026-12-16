"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 04 · ÜBUNG 3
  Ein einzelnes Listenelement gezielt über seinen Index überschreiben
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Verstehen, dass Listen veränderbar (mutable) sind und sich einzelne
     Positionen direkt neu belegen lassen.
  2. Sicher beachten, dass das zweite Element einer Liste den Index 1 hat.

Stell dir vor, wir ändern in unserer Einkaufs-App den zweiten Eintrag von
"Joghurt" auf "Quark":

  Vorher:   ["Haferflocken", "Joghurt", "Bananen"]
               Index 0        Index 1     Index 2
                                 │
                  einkaufsliste[1] = "Quark"
                                 ▼
  Nachher:  ["Haferflocken", "Quark",   "Bananen"]

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  mutable    │ Veränderbar: Im Gegensatz zu Strings und Tupeln erlaubt eine
             │ Liste direkte Zuweisungen an einzelne Index-Positionen.

  Index 1    │ Das zweite Element einer Liste (weil das erste Element immer
             │ den Index 0 trägt).
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR TAUSCHEN DAS ZWEITE ELEMENT DER EINKAUFSLISTE AUS
# ──────────────────────────────────────────────────────────────────────────────
#  Wir geben erst den Ausgangszustand aus, ersetzen Index 1 direkt durch
#  "Quark" und prüfen anschließend die aktualisierte Liste.

einkaufsliste = ["Haferflocken", "Joghurt", "Bananen"]
print("Vorher:", einkaufsliste)

einkaufsliste[1] = "Quark"
print("Aktualisierte Einkaufsliste:", einkaufsliste)


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Direktes Überschreiben bei Listen:
#     liste[index] = neuer_wert ändert das Element direkt im bestehenden
#     Listenobjekt (in-place); bei Tupeln oder Strings ist das unzulässig.
#
# ══════════════════════════════════════════════════════════════════════════════
