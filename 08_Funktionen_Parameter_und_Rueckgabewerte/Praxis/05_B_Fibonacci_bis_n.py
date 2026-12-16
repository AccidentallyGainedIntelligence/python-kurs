"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 08 · PRAXISAUFGABE 5 (VARIANTE)
  Fibonacci-Folge bis `n` als reine Funktion ohne Konsolenausgabe
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Berechnung (`fibonacci_bis_n`) und Konsolenausgabe (`print` im Hauptblock)
     sauber voneinander trennen.
  2. Alle Fibonacci-Zahlen bis einschließlich `n` mit einer kompakten
     `while`-Schleife sammeln.

Aufgabenstellung:
Erstelle eine Funktion mit dem Parameter `n`, die alle Glieder der
Fibonacci-Folge bis einschließlich `n` als Liste zurückgibt. Ausgehend von
0 und 1 bildet jede weitere Zahl die Summe ihrer beiden Vorgänger.

Im Gegensatz zur Variante mit direktem `print()` liefert diese Funktion rein die
Daten – genau wie man es für Story-Point-Skalen oder Backoff-Wartezeiten braucht:

  Eingabe: n = 34  ──▶  fibonacci_bis_n(34)  ──▶  [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
                        (reine Berechnung)         (Ausgabe erst beim Aufrufer)

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  reine      │ Eine Funktion, die nur berechnet und zurückgibt – ohne eigenes
  Funktion   │ `print()` oder Seiteneffekte, dadurch besonders gut testbar.

  while      │ Schleife, die solange wiederholt, wie die Bedingung `a <= n`
             │ erfüllt ist.

  list[int]  │ Typ-Hinweis für eine Liste, die ausschließlich ganze Zahlen
             │ enthält.

Automatische Beispieltests (Doctests):
>>> fibonacci_bis_n(34)
[0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
>>> fibonacci_bis_n(0)
[0]
>>> fibonacci_bis_n(-3)
[]
"""


# ──────────────────────────────────────────────────────────────────────────────
#  1 · REINE BERECHNUNG DER FIBONACCI-LISTE BIS `n`
# ──────────────────────────────────────────────────────────────────────────────
#  Wir starten bei `a = 0` und `b = 1`. Solange `a <= n` gilt, hängen wir `a`
#  an `folge` an und schieben beide Variablen gleichzeitig weiter.

def fibonacci_bis_n(n: int) -> list[int]:
    """Berechnet alle Fibonacci-Zahlen <= n und gibt sie als Liste zurueck."""
    if n < 0:
        return []

    folge: list[int] = []
    a, b = 0, 1
    while a <= n:
        folge.append(a)
        a, b = b, a + b
    return folge


# ──────────────────────────────────────────────────────────────────────────────
#  2 · AUSGABE ERST IM HAUPTPROGRAMM
# ──────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    werte = fibonacci_bis_n(60)
    print("Fibonacci-Zahlen bis 60:", werte)


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Trennung von Logik und Ausgabe:
#     Eine Funktion, die nur per `return` liefert, lässt sich direkt in andere
#     Berechnungen, Tests oder Oberflächen einbinden.
#
#  2. Randfälle konsequent abdecken:
#     Mit `if n < 0: return []` sind negative Obergrenzen sofort sicher
#     abgefangen, bevor die Schleife überhaupt beginnt.
#
# ══════════════════════════════════════════════════════════════════════════════
