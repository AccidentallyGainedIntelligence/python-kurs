"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 03 · ÜBUNG 1
  Ganzzahldivision (//), Rest (%) und Potenz (**) trainieren
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Ganzzahldivision (//) und Divisionsrest (%) am Zahlenpaar 23 und 5
     gemeinsam verstehen.
  2. Mit dem Potenz-Operator (**) schnell große Potenzen berechnen.

Stell dir vor, wir packen 23 Artikel in Kartons zu je 5 Stück. Mit genau zwei
Operatoren wissen wir sofort, wie viele Kartons voll werden und wie viele
Einzelstücke übrig bleiben:

  23 Artikel ÷ 5 pro Karton:
  ┌─────────────────────────┬─────────────────────────┐
  │ 23 // 5 = 4 volle Kartons │ 23 % 5 = 3 Reststücke   │
  └─────────────────────────┴─────────────────────────┘
  Gegenprobe: 4 * 5 + 3 = 23

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  //         │ Ganzzahldivision: Liefert nur die Anzahl voller Anteile ohne
             │ Nachkommastellen (23 // 5 ergibt 4).

  % (Modulo) │ Restwert-Operator: Liefert den Rest der Ganzzahldivision
             │ (23 % 5 ergibt 3).

  **         │ Potenz-Operator ("hoch"): Multipliziert a genau b-mal mit sich
             │ selbst (23 ** 5 = 6436343).
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR LEGEN a = 23 UND b = 5 FEST UND RECHNEN ALLE DREI OPERATOREN
# ──────────────────────────────────────────────────────────────────────────────
#  Beide Zahlen sind Ganzzahlen (int), deshalb bleiben auch alle drei
#  Ergebnisse sauber vom Typ int.

a = 23
b = 5

print("Ganzzahldivision (23 // 5):", a // b)
print("Rest (23 % 5):", a % b)
print("Potenz (23 ** 5):", a ** b)


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Zusammenhang von // und %:
#     Für zwei positive Ganzzahlen a und b gilt stets die Identität:
#     (a // b) * b + (a % b) == a.
#
#  2. Potenzierung (**):
#     In Python steht ** für Potenzieren (nicht ^, das ein bitweises XOR ist);
#     für Speichergrößen nutzt man es häufig bei Zweierpotenzen (2 ** 10 = 1024).
#
# ══════════════════════════════════════════════════════════════════════════════
