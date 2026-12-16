"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 04 · PRAXIS 5
  Echo-Ausgabe: Benutzereingabe dreimal mit Leerzeichen wiederholen
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Einen beliebigen Text über input() vom Benutzer einlesen.
  2. Den Text mit Leerzeichen getrennt dreimal wiederholen und das überflüssige
     Schluss-Leerzeichen sauber mit .strip() abschneiden.

Stell dir vor, wir tippen "Hallo" ein und möchten exakt "Hallo Hallo Hallo"
ohne hängendes Leerzeichen am Zeilenende erhalten:

  "Hallo" + " "      ──►  "Hallo "
  ("Hallo ") * 3     ──►  "Hallo Hallo Hallo "
  (...).strip()      ──►  "Hallo Hallo Hallo"

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  input()    │ Liest Text von der Tastatur als Zeichenkette (str) ein.

  * 3        │ Wiederholt die Zeichenkette in den Klammern genau dreimal.

  .strip()   │ Entfernt Leerzeichen am Anfang und Ende — hier speziell das
             │ eine überschüssige Leerzeichen hinter dem dritten Wort.
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR LESEN DAS WORT EIN UND GEBEN ES ALS DREIFACH-ECHO AUS
# ──────────────────────────────────────────────────────────────────────────────
#  Die inneren Klammern sorgen dafür, dass erst ein Leerzeichen angehängt und
#  dann alles zusammen dreimal wiederholt wird, bevor .strip() das Ende glättet.

text = input("Welches Wort soll als Echo wiederholt werden? ")

print(((text + " ") * 3).strip())


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Auswertungsreihenfolge mit Klammern:
#     In ((text + " ") * 3).strip() wird zuerst verkettet, dann vervielfacht
#     und abschließend die Methode .strip() auf das Zwischenergebnis angewendet.
#
# ══════════════════════════════════════════════════════════════════════════════
