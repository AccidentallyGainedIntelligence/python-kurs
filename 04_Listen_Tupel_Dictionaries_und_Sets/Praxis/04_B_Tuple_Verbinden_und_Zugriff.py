"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 04 · PRAXIS 4
  Tupel verbinden (+) und verschachtelte Elemente gezielt auslesen
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Zwei unveränderliche Tupel mit dem Plus-Operator (+) zu einem neuen
     Tupel kombinieren.
  2. In einem gemischten, verschachtelten Tupel mit doppelten Indizes ([1][1]
     und [2][1]) gezielt einzelne Unterwerte auslesen.

Stell dir vor, wir erhalten von einer Schnittstelle ein festes Datenpaket, in
dem ein Text, eine Liste und ein weiteres Tupel gemeinsam verpackt sind. Mit
zwei Index-Klammern steigen wir genau zum gesuchten Wert hinab:

  daten_tupel = (  "Apfel",     [12, 24, 36],     (7, 14, 21)  )
                   Index 0         Index 1          Index 2
                                    │                │
                              [1][1] -> 24     [2][1] -> 14

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  tuple      │ Unveränderliche (immutable) Sammlung in runden Klammern (...) —
             │ ideal für feste Werte wie Koordinaten oder Farb-Tripel (RGB).

  + (Tupel)  │ Verkettet zwei Tupel zu einem brandneuen Tupel; die beiden
             │ Ausgangs-Tupel bleiben dabei völlig unverändert.

  [i][j]     │ Verschachtelter Indexzugriff: Die erste Klammer wählt das
             │ äußere Element, die zweite Klammer das innere Element darin.
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR VERBINDEN ZWEI TUPEL ZU EINEM NEUEN TUPEL
# ──────────────────────────────────────────────────────────────────────────────
#  Da Tupel unveränderlich sind, erzeugt tupel_a + tupel_b ein neues Tupel
#  (10, 20, 30, 40), während tupel_a und tupel_b erhalten bleiben.

tupel_a = (10, 20)
tupel_b = (30, 40)

verbunden = tupel_a + tupel_b
print("Zusammengeführtes Tupel:", verbunden)


# ──────────────────────────────────────────────────────────────────────────────
#  2 · WIR LESEN VERSCHACHTELTE WERTE PER DOPPEL-INDEX AUS
# ──────────────────────────────────────────────────────────────────────────────
#  daten_tupel[1] liefert die innere Liste [12, 24, 36], und [1] darin den
#  Wert 24. Genauso liefert daten_tupel[2][1] aus dem inneren Tupel die 14.

daten_tupel = ("Apfel", [12, 24, 36], (7, 14, 21))

wert_24 = daten_tupel[1][1]
wert_14 = daten_tupel[2][1]

print("Wert 24:", wert_24)
print("Wert 14:", wert_14)


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Verkettung unveränderlicher Sequenzen:
#     t1 + t2 verändert weder t1 noch t2, sondern erstellt ein neues Tupel mit
#     den kombinierten Elementen.
#
#  2. Mehrstufige Indexierung:
#     Enthält ein Tupel weitere Sequenzen (Listen oder Tupel), greift man von
#     außen nach innen über verkettete Indizes wie daten[1][1] darauf zu.
#
# ══════════════════════════════════════════════════════════════════════════════
