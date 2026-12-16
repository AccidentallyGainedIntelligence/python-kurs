"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 06 · VERTIEFUNG 9
  Quersummen-Filter von 10 bis 500: Langform vs. List Comprehension
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Die Quersumme einer beliebigen Zahl berechnen, indem wir sie über
     str(zahl) in Ziffern zerlegen und jede Ziffer mit int() addieren.
  2. Alle Treffer von 10 bis 500 einmal per klassischer Schleife und einmal
     als elegante List Comprehension mit sum() ermitteln.
  3. Beide Ergebnislisten automatisch auf exakte Gleichheit (==) prüfen und
     Anfang sowie Ende per Slicing inspizieren.

Stell dir vor, wir prüfen Prüfziffern bei Kontonummern oder Barcodes. Dabei
addieren wir alle einzelnen Ziffern einer Zahl zur sogenannten Quersumme und
testen per Modulo (% 7 == 0), ob sie ohne Rest durch 7 teilbar ist.

Am Beispiel der Zahl 257:

  257 ──▶ str(257) = "257" ──▶ int("2") + int("5") + int("7") = 14
                                                                 │
                                                       14 % 7 == 0 ──▶ Treffer!

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  Quersumme  │ Die Summe aller einzelnen Ziffern einer ganzen Zahl (z. B. hat
             │ 257 die Quersumme 2 + 5 + 7 = 14).

  sum(...)   │ Eingebaute Funktion, die alle Zahlen aus einer Folge oder einem
             │ Generatorausdruck direkt aufaddiert.

  [:15] /    │ Listen-Slicing: [:15] liefert die ersten 15 Elemente, [-10:]
  [-10:]     │ liefert die letzten 10 Elemente einer Liste für kurze Stichproben.
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · VARIANTE 1: KLASSISCHE LANGFORM MIT VERSCHACHTELTER for-SCHLEIFE
# ──────────────────────────────────────────────────────────────────────────────
#  Für jede Zahl von 10 bis 500 setzen wir quersumme auf 0, laufen über alle
#  Ziffern von str(zahl) und addieren sie. Geht quersumme % 7 == 0 auf, landet
#  die Zahl in ergebnis_lang.

ergebnis_lang = []
for zahl in range(10, 501):
    quersumme = 0
    for ziffer in str(zahl):
        quersumme += int(ziffer)

    if quersumme % 7 == 0:
        ergebnis_lang.append(zahl)


# ──────────────────────────────────────────────────────────────────────────────
#  2 · VARIANTE 2: KOMPAKTE LIST COMPREHENSION MIT sum()
# ──────────────────────────────────────────────────────────────────────────────
#  Dieselbe Logik lässt sich wunderbar kompakt schreiben: sum(...) übernimmt
#  die innere Ziffern-Schleife direkt innerhalb der if-Bedingung.

ergebnis_kurz = [
    zahl
    for zahl in range(10, 501)
    if sum(int(ziffer) for ziffer in str(zahl)) % 7 == 0
]


# ──────────────────────────────────────────────────────────────────────────────
#  3 · WIR VERGLEICHEN BEIDE VARIANTEN UND ZEIGEN STICHPROBEN
# ──────────────────────────────────────────────────────────────────────────────

print("Anzahl Treffer (Langform):", len(ergebnis_lang))
print("Anzahl Treffer (Kurzform):", len(ergebnis_kurz))
print("Beide Listen identisch?:", ergebnis_lang == ergebnis_kurz)
print("Erste 15 Treffer:", ergebnis_kurz[:15])
print("Letzte 10 Treffer:", ergebnis_kurz[-10:])


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Quersumme idiomatisch in Python:
#     sum(int(z) for z in str(zahl)) zerlegt eine nicht-negative Ganzzahl in
#     ihre Ziffern und summiert sie ohne manuelle Hilfsvariable.
#
#  2. Äquivalenzprüfung von Lösungen:
#     Der Vergleich "ergebnis_lang == ergebnis_kurz" prüft Element für Element
#     in identischer Reihenfolge, ob beide Implementierungen übereinstimmen.
#
#  3. Slicing für große Ergebnislisten:
#     Mit [:n] (Anfang) und [-n:] (Ende) lassen sich lange Listen kompakt
#     kontrollieren, ohne das Terminal zu überfluten.
#
# ══════════════════════════════════════════════════════════════════════════════
