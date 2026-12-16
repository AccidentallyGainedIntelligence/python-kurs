"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 04 · ÜBUNG 1
  Eine Liste anlegen und ihre Elementanzahl mit len() bestimmen
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Eine Liste aus mehreren Zeichenketten in eckigen Klammern [...] anlegen.
  2. Sowohl die komplette Liste als auch die Anzahl ihrer Einträge mit len()
     ausgeben.

Stell dir vor, ein Online-Shop zeigt am Warenkorb-Symbol "4 Artikel" an.
Genau dafür legt man die Einträge in einer Liste ab und fragt len() ab:

  farben = ["Violett", "Türkis", "Orange", "Grau"]
            └─────────────── 4 Elemente ──────────┘  ──►  len(farben) == 4

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  list [...] │ Geordnete Sammlung mehrerer Werte in eckigen Klammern, mit
             │ Kommas getrennt.

  len()      │ Eingebaute Funktion ("length"): Zählt, wie viele Elemente sich
             │ aktuell in einer Liste (oder Zeichen in einem String) befinden.
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR LEGEN DIE FARBENLISTE AN UND BESTIMMEN IHRE LÄNGE
# ──────────────────────────────────────────────────────────────────────────────
#  Alle vier Farben sind Strings in Anführungszeichen. Mit len(farben) zählt
#  Python die Einträge automatisch durch und liefert die Ganzzahl 4.

farben = ["Violett", "Türkis", "Orange", "Grau"]

print("Farbenliste:", farben)
print("Anzahl der Elemente:", len(farben))


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Listen-Länge mit len():
#     len(liste) gibt stets eine nicht-negative Ganzzahl (int) zurück, die der
#     Anzahl der Elemente auf oberster Ebene der Liste entspricht.
#
# ══════════════════════════════════════════════════════════════════════════════
