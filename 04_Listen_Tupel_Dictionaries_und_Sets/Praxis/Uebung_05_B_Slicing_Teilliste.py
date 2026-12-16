"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 04 · ÜBUNG 5
  Eine Teilliste gezielt per Slicing [1:4] ausschneiden
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Aus einer Liste gezielt einen zusammenhängenden Mittelbereich per
     Slicing [start:stop] herauslösen.
  2. Die entscheidende Regel "start inklusive, stop exklusive" sicher
     anwenden und wissen, dass die Originalliste unverändert bleibt.

Stell dir vor, ein Online-Shop zeigt immer nur einen Ausschnitt einer
Produktliste (Seitenblättern / Pagination). Mit [1:4] schneiden wir genau
die Indizes 1, 2 und 3 heraus:

  Index:    0     1     2     3     4     5
  Werte:  [ 5,   15,   25,   35,   45,   55 ]
                 ▲                 ▲
              start=1           stop=4 (exklusive!)
              └──► [15, 25, 35]

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  Slicing    │ Teilbereichs-Auswahl [start:stop]: Liefert eine neue Teilliste
             │ mit den Elementen von start bis einschließlich stop - 1.

  exklusive  │ Der angegebene Stopp-Index selbst gehört NICHT mehr zum
             │ Ergebnis — bei [1:4] wird also vor Index 4 (Wert 45) gestoppt.
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR SCHNEIDEN DIE MITTLEREN DREI ELEMENTE AUS
# ──────────────────────────────────────────────────────────────────────────────
#  zahlen[1:4] erzeugt die neue Teilliste [15, 25, 35], während die originale
#  Liste zahlen vollständig erhalten bleibt.

zahlen = [5, 15, 25, 35, 45, 55]

mittlere_drei = zahlen[1:4]

print("Gesamte Liste:", zahlen)
print("Mittlere drei Elemente [1:4]:", mittlere_drei)


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Slicing-Grenzen [start:stop]:
#     Die Anzahl der ausgeschnittenen Elemente beträgt bei Schrittweite 1
#     genau stop - start (hier 4 - 1 = 3 Elemente); die Ausgangsliste wird
#     dabei nicht verändert.
#
# ══════════════════════════════════════════════════════════════════════════════
