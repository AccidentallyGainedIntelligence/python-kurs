"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 04 · ÜBUNG 4
  Elemente mit .append() anfügen und mit .pop(0) wieder entnehmen
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Mit .append() einen neuen Eintrag ganz am Ende einer Liste einreihen.
  2. Mit .pop(0) den allerersten Eintrag aus der Liste entnehmen und den
     entfernten Wert in einer eigenen Variable auffangen.

Stell dir vor, wir verwalten eine Warteschlange (wie beim Drucker oder im
Support): Neue Einträge kommen hinten dazu (.append), fertige Einträge werden
vorn heruntergenommen (.pop(0)):

  Start:        ["Hamburg", "Köln"]
  .append(...)  ["Hamburg", "Köln", "Leipzig"]
  .pop(0)       ──► entfernt = "Hamburg"   |   Rest: ["Köln", "Leipzig"]

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  .append()  │ Listen-Methode, die genau ein neues Element ans Listenende
             │ anhängt (verändert die Liste direkt in-place).

  .pop(0)    │ Entfernt das Element an Index 0 (ganz vorn) und liefert es als
             │ Rückgabewert zurück, damit wir es weiterverwenden können.
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR HÄNGEN "Leipzig" AN UND ENTNEHMEN "Hamburg" VORN
# ──────────────────────────────────────────────────────────────────────────────
#  Achte darauf, wie wir den Rückgabewert von staedte.pop(0) direkt in der
#  Variable "entfernt" speichern, bevor wir beide Ergebnisse ausgeben.

staedte = ["Hamburg", "Köln"]
print("Startliste:", staedte)

staedte.append("Leipzig")
entfernt = staedte.pop(0)

print("Entfernte Stadt:", entfernt)
print("Veränderte Liste:", staedte)


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Warteschlangen-Prinzip (FIFO – First In, First Out):
#     Die Kombination aus liste.append(x) (hinten einfügen) und liste.pop(0)
#     (vorn entnehmen) bildet das Grundprinzip einer Warteschlange ab.
#
# ══════════════════════════════════════════════════════════════════════════════
