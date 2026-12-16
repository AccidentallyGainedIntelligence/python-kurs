"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 06 · VERTIEFUNG 8
  Zahlen mit Ausschlussregeln gezielt überspringen (or + continue)
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Zwei ganz unterschiedliche Ausschlussregeln (mathematische Teilbarkeit
     und Ziffernvorkommen im Text) mit "or" kombinieren.
  2. Mit continue unerwünschte Werte sofort überspringen, sodass der Rest der
     Schleife flach und übersichtlich bleibt.

Stell dir vor, wir filtern eine Liste von Auftrags- oder Seriennummern und
überspringen alle gesperrten Einträge. Hier kombinieren wir zwei Regeln für
die Zahlen 1 bis 60: Alle Vielfachen von 4 (z. B. 4, 8, 12) UND alle Zahlen,
in denen die Ziffer 7 vorkommt (z. B. 7, 17, 27, 57), werden ausgelassen.

So arbeitet die doppelte Filterregel:

  zahl = 12 ──▶ 12 % 4 == 0 (True)          ──▶ continue (überspringen)
  zahl = 17 ──▶ "7" in "17" (True)          ──▶ continue (überspringen)
  zahl = 18 ──▶ beide False                 ──▶ print(18)

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  or         │ Logisches ODER: Greift bereits dann, wenn mindestens eine der
             │ beiden Ausschlussbedingungen True liefert.

  str(zahl)  │ Wandelt eine Zahl kurz in Text um (z. B. 27 -> "27"), damit wir
             │ mit "7" in str(zahl) ganz bequem nach einer Ziffer suchen können.

  continue   │ Überspringt das print(zahl) für den laufenden Durchlauf und
             │ springt sofort zur nächsten Zahl in range(1, 61).
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR DURCHLAUFEN 1 BIS 60 UND ÜBERSPRINGEN ALLE AUSGESCHLOSSENEN WERTE
# ──────────────────────────────────────────────────────────────────────────────
#  Sobald eine Zahl entweder durch 4 teilbar ist ODER die Ziffer "7" enthält,
#  sorgt continue dafür, dass sie nicht ausgegeben wird. Alle übrigen Zahlen
#  erreichen das print(zahl).

print("Zahlen von 1 bis 60 (ohne Vielfache von 4 und ohne Ziffer 7):")
for zahl in range(1, 61):
    if zahl % 4 == 0 or "7" in str(zahl):
        continue
    print(zahl)


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Guard-Clause-Muster mit continue:
#     Ausschlussbedingungen gleich am Anfang der Schleife per continue
#     abzufangen, vermeidet unnötige tiefe else-Einrückungen.
#
#  2. Ziffernprüfung über Typumwandlung:
#     Die Kombination "ziffer" in str(zahl) prüft ohne aufwendige Modulo-
#     Zerlegung, ob eine bestimmte Ziffer an beliebiger Stelle einer Zahl steht.
#
# ══════════════════════════════════════════════════════════════════════════════
