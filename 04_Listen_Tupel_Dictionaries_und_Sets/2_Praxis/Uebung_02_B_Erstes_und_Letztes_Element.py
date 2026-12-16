"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 04 · ÜBUNG 2
  Erstes und letztes Listenelement per Index [0] und [-1] auslesen
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Über den positiven Index [0] das allererste Element einer Liste abrufen.
  2. Über den negativen Index [-1] das allerletzte Element abrufen — ganz
     unabhängig davon, wie lang die Liste ist.

Stell dir vor, wir öffnen eine Musik-Playlist oder einen Kontoauszug: [0]
holt immer den ersten Eintrag, [-1] immer den allerletzten:

  Werte:          │ 14 │ 28 │ 37 │ 64 │ 88 │
  Index (vorn):   │  0 │  1 │  2 │  3 │  4 │
  Index (hinten): │ -5 │ -4 │ -3 │ -2 │ -1 │

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  Index [0]  │ Da Python immer bei 0 zu zählen beginnt, liegt das erste
             │ Element jeder nicht-leeren Liste stets an Position 0.

  Index [-1] │ Negative Indizes zählen vom Ende rückwärts: [-1] liefert immer
             │ das letzte Element, ohne dass wir len() kennen müssen.
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR LESEN ANFANG UND ENDE DER ZAHLENLISTE AUS
# ──────────────────────────────────────────────────────────────────────────────
#  Zuerst zeigen wir die ganze Liste und greifen dann über [0] auf 14 sowie
#  über [-1] auf 88 zu.

zahlen = [14, 28, 37, 64, 88]

print("Liste:", zahlen)
print("Erstes Element [0]:", zahlen[0])
print("Letztes Element [-1]:", zahlen[-1])


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Positive und negative Indizierung:
#     Eine Liste mit n Elementen besitzt die gültigen positiven Indizes 0 bis
#     n - 1 sowie die negativen Indizes -n bis -1; ein Zugriff außerhalb dieses
#     Bereichs löst einen IndexError aus.
#
# ══════════════════════════════════════════════════════════════════════════════
