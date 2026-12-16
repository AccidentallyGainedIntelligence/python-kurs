"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 03 · ÜBUNG 3
  Eine Zeichenkette in einer Variable speichern und ausgeben
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Einen Namen als Zeichenkette (str) in einer Variable ablegen.
  2. Den Unterschied zwischen print(name) und print("name") glasklar verstehen.

Stell dir vor, eine App merkt sich den Benutzernamen nach dem Login. Damit wir
den gespeicherten Inhalt ausgeben — und nicht das Wort "name" selbst — lassen
wir bei print(name) die Anführungszeichen weg:

  print("name")   ──►  gibt wörtlich den Text:  name
  print(name)     ──►  liest die Variable aus:  Duc

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  Variable   │ Benannter Speicherplatz (hier name), der einen Wert für die
             │ spätere Wiederverwendung im Programm festhält.

  str        │ Zeichenkette (String) in Anführungszeichen — hier "Duc".
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR SPEICHERN DEN NAMEN UND GEBEN IHN AUS
# ──────────────────────────────────────────────────────────────────────────────
#  Zuerst weisen wir "Duc" der Variable name zu, danach liest print(name) den
#  gespeicherten Inhalt aus und schreibt ihn ins Terminal.

name = "Duc"
print(name)


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Bezeichner vs. Zeichenketten-Literal:
#     Ein Wort in Anführungszeichen ("name") ist ein String-Literal; dasselbe
#     Wort ohne Anführungszeichen (name) ist ein Variablen-Bezeichner, dessen
#     gespeicherter Wert ausgelesen wird.
#
# ══════════════════════════════════════════════════════════════════════════════
