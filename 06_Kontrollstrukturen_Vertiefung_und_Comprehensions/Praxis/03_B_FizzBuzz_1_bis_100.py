"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 06 · PRAXIS 3
  Der Programmier-Klassiker FizzBuzz: Reihenfolge von Bedingungen meistern
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Teilbarkeit sauber mit dem Modulo-Operator (% 3 == 0 und % 5 == 0) prüfen.
  2. Verstehen, warum die kombinierte Bedingung (3 UND 5) in einer
     if/elif/else-Kette zwingend ganz oben stehen muss.

Stell dir vor, ein Online-Shop hat Rabattregeln: Eine Regel für Neukunden,
eine für Großbestellungen und eine Sonderregel, wenn BEIDES gleichzeitig
zutrifft. Prüfen wir die Einzelregel zuerst, wird die Kombi-Regel niemals
erreicht! Genau das trainiert der berühmte Programmier-Klassiker FizzBuzz.

So entscheidet unsere Kette am Beispiel der Zahl 15:

  zahl = 15
  ┌───────────────────────────────────┬──────────────────────────┐
  │ zahl % 3 == 0 and zahl % 5 == 0 ? │ True  ──▶ "FizzBuzz"!    │
  │ elif zahl % 3 == 0                │ wird übersprungen        │
  │ elif zahl % 5 == 0                │ wird übersprungen        │
  │ else                              │ wird übersprungen        │
  └───────────────────────────────────┴──────────────────────────┘

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  range(1,101)│ Erzeugt alle ganzen Zahlen von 1 bis einschließlich 100, weil
              │ der Endwert 101 bei range() exklusiv ist.

  % (Modulo)  │ Prüft die Teilbarkeit ohne Rest: "zahl % 3 == 0" bedeutet,
              │ dass zahl ein exaktes Vielfaches von 3 ist.

  Spezifität  │ Grundprinzip bei Verzweigungen: Engere, kombinierte Bedingungen
              │ (and) immer VOR allgemeineren Einzelbedingungen prüfen.
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR DURCHLAUFEN 1 BIS 100 UND PRÜFEN VON SPEZIELL NACH ALLGEMEIN
# ──────────────────────────────────────────────────────────────────────────────
#  Zuerst prüfen wir die Kombination (durch 3 UND 5 teilbar, also Vielfache von
#  15). Erst danach folgen die Einzelregeln für 3 ("Fizz") und 5 ("Buzz"), und
#  als Auffangzweig geben wir alle übrigen Zahlen unverändert aus.

for zahl in range(1, 101):
    if zahl % 3 == 0 and zahl % 5 == 0:
        print("FizzBuzz")
    elif zahl % 3 == 0:
        print("Fizz")
    elif zahl % 5 == 0:
        print("Buzz")
    else:
        print(zahl)


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Priorität kombinierter Bedingungen:
#     In einer if/elif/else-Struktur muss eine Und-Verknüpfung (A and B) stets
#     vor den Einzelprüfungen A und B stehen, sonst entsteht toter Code.
#
#  2. Teilbarkeitsprüfung mit Modulo:
#     Eine Ganzzahl n ist genau dann durch k teilbar, wenn n % k == 0 gilt.
#
# ══════════════════════════════════════════════════════════════════════════════
