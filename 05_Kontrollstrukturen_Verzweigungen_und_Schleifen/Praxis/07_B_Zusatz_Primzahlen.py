"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 05 · VERTIEFUNG 7
  Primzahlen bis zu einer Obergrenze finden und Laufzeit optimieren
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Verstehen, wie verschachtelte for-Schleifen und eine boolesche
     Flag-Variable (ist_prim) Primzahlen erkennen.
  2. Die wichtigste Laufzeitoptimierung anwenden: Teiler nur bis zur
     Quadratwurzel prüfen und beim ersten Fund sofort per break abbrechen.
  3. Den Unterschied zwischen optimierter Suche und einfacher Vollsuchen-
     Alternative direkt nebeneinander vergleichen.

Stell dir vor, wir suchen alle Primzahlen bis 10.000. Wenn wir bei jeder Zahl
wirklich alle möglichen Teiler ausprobieren, verschwenden wir enorm viel
Rechenzeit. Dabei reicht ein kluger mathematischer Trick: Hat eine Zahl einen
Teiler oberhalb ihrer Quadratwurzel, gibt es immer auch einen kleineren Partner.

Am Beispiel 36 (Quadratwurzel = 6):

  Teiler-Paare von 36:   2 × 18   |   3 × 12   |   4 × 9   |   6 × 6
                         ▲            ▲            ▲           ▲
                         Alle Partner links sind <= 6! Über 6 müssen wir
                         gar nicht erst weitersuchen.

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  Primzahl   │ Eine ganze Zahl >= 2, die ausschließlich durch 1 und sich selbst
             │ ohne Rest teilbar ist (z. B. 2, 3, 5, 7, 11, 13).

  zahl**0.5  │ Potenz-Operator in Python: Hoch 0.5 berechnet die Quadratwurzel
             │ (z. B. 36 ** 0.5 ergibt 6.0).

  Flag       │ Die Variable ist_prim startet bei True und kippt auf False,
             │ sobald die innere Schleife auch nur einen echten Teiler findet.

  .append()  │ Listen-Methode, die eine gefundene Primzahl sauber am Ende der
             │ Ergebnisliste anhängt.

  break      │ Beendet die innere Teiler-Schleife sofort beim ersten gefundenen
             │ Teiler, weil die Zahl dann bereits sicher keine Primzahl ist.
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR LESEN DIE GEWÜNSCHTE OBERGRENZE EIN
# ──────────────────────────────────────────────────────────────────────────────

grenze = int(input("Bis zu welcher Zahl sollen Primzahlen gesucht werden? "))


# ──────────────────────────────────────────────────────────────────────────────
#  2 · LÖSUNG 1: OPTIMIERTE PRÜFUNG BIS ZUR QUADRATWURZEL + break
# ──────────────────────────────────────────────────────────────────────────────
#  Die äußere Schleife geht alle Kandidaten von 2 bis einschließlich grenze
#  durch. Für jede Zahl starten wir optimistisch mit ist_prim = True. Die
#  innere Schleife testet nur Teiler bis int(zahl ** 0.5) + 1 und stoppt per
#  break, sobald zahl % teiler == 0 aufgeht.

primzahlen = []

for zahl in range(2, grenze + 1):
    ist_prim = True

    for teiler in range(2, int(zahl ** 0.5) + 1):
        if zahl % teiler == 0:
            ist_prim = False
            break

    if ist_prim:
        primzahlen.append(zahl)

print(f"Primzahlen bis {grenze}:", primzahlen)


# ──────────────────────────────────────────────────────────────────────────────
#  3 · LÖSUNG 2 (ALTERNATIVE): ALLE TEILER BIS zahl - 1 PRÜFEN
# ──────────────────────────────────────────────────────────────────────────────
#  Zum direkten Vergleich zeigt diese Variante den ganz schlichten Ansatz ohne
#  Wurzel-Grenze und ohne break. Sie ist leicht zu lesen, benötigt bei großen
#  Obergrenzen aber spürbar mehr Schleifendurchläufe.

print(f"\nAlternative – Primzahlen bis {grenze}:")
for zahl in range(2, grenze + 1):
    ist_prim = True
    for i in range(2, int(zahl)):
        if zahl % i == 0:
            ist_prim = False
    if ist_prim:
        print(zahl)


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Verschachtelte Schleifen:
#     Die äußere Schleife durchläuft alle Kandidaten; die innere Schleife
#     prüft für genau einen Kandidaten alle potenziellen Teiler.
#
#  2. Wurzel-Grenze und vorzeitiger Abbruch:
#     Die Beschränkung auf Teiler bis int(zahl ** 0.5) + 1 in Kombination mit
#     break reduziert die Laufzeit drastisch bei exakt gleichem Ergebnis.
#
#  3. Rücksetzen der Flag-Variable:
#     ist_prim = True muss innerhalb der äußeren Schleife für jede neue Zahl
#     frisch gesetzt werden, sonst blockiert ein früheres False alle Nachfolger.
#
# ══════════════════════════════════════════════════════════════════════════════
