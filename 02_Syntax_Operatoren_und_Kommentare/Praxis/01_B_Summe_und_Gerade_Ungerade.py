"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 02 · PRAXIS 1
  Summe von 1 bis n und Prüfung auf gerade oder ungerade
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Die Summe aller natürlichen Zahlen von 1 bis n blitzschnell ohne Schleife
     über die Gaußsche Summenformel berechnen.
  2. Verstehen, warum wir dabei // (Ganzzahldivision) statt / verwenden.
  3. Über den Modulo-Operator (% 2) sofort erkennen, ob eine Zahl gerade oder
     ungerade ist.

Stell dir vor, wir berechnen in einem Spiel die gesamten Erfahrungspunkte bis
Level n oder prüfen in einer Tabelle, welche Zeilen abwechselnd eingefärbt
werden sollen. Zwei kleine Operatoren erledigen beide Aufgaben in einer Zeile:

  Gaußsche Summenformel für n = 7:
  ┌──────────────────────────┐       ┌────────────────┐
  │ 1 + 2 + 3 + 4 + 5 + 6 + 7 │  ==  │ (7 * 8) // 2   │  ==  28
  └──────────────────────────┘       └────────────────┘

  Paritätsprüfung mit % 2:
  7 % 2  ──►  Rest 1  ──►  ungerade    |    8 % 2  ──►  Rest 0  ──►  gerade

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  int        │ Kurz für "Integer" (Ganzzahl) — ganze Zahl ohne Nachkommastellen.
             │ Hier speichern wir den Zielwert n = 7 als int.

  //         │ Ganzzahldivision: Liefert eine saubere Ganzzahl (28) statt einer
             │ Gleitkommazahl (28.0 wie beim einfachen /).

  % (Modulo) │ Berechnet den Divisionsrest. Bei "% 2" ist das Ergebnis immer
             │ entweder 0 (gerade Zahl) oder 1 (ungerade Zahl).

  f-String   │ Formatierte Zeichenkette mit f vor den Anführungszeichen: Werte
             │ in {geschweiften Klammern} werden direkt in den Text eingesetzt.
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR LEGEN UNSERE STARTZAHL n FEST
# ──────────────────────────────────────────────────────────────────────────────
#  Mit dem Zuweisungsoperator (=) speichern wir den Wert 7 unter dem Namen n.

n = 7


# ──────────────────────────────────────────────────────────────────────────────
#  2 · WIR BERECHNEN DIE SUMME VON 1 BIS n MIT DER GAUSSSCHEN FORMEL
# ──────────────────────────────────────────────────────────────────────────────
#  Zuerst rechnet Python die innere Klammer (n + 1) = 8 aus, multipliziert dann
#  7 * 8 = 56 und teilt per Ganzzahldivision // 2 auf die Ganzzahl 28.
#  Danach setzen wir beide Werte über einen f-String direkt in unsere Ausgabe.

summe = (n * (n + 1)) // 2

print(f"Summe von 1 bis {n}: {summe}")


# ──────────────────────────────────────────────────────────────────────────────
#  3 · WIR PRÜFEN MIT MODULO (% 2), OB n GERADE ODER UNGERADE IST
# ──────────────────────────────────────────────────────────────────────────────
#  Teilen wir 7 durch 2, passt die 2 genau dreimal hinein und es bleibt Rest 1.
#  Bei geraden Zahlen (z. B. 8) bliebe Rest 0. Durch das Komma in print(..., ...)
#  setzt Python automatisch ein Leerzeichen zwischen Text und Ergebnis.

print(f"Gerade (0) oder ungerade (1) für n={n}:", n % 2)


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Gaußsche Summenformel mit Ganzzahldivision:
#     Die Summe der ersten n natürlichen Zahlen lautet (n * (n + 1)) // 2.
#     Der Operator // stellt sicher, dass das Ergebnis vom Datentyp int bleibt.
#
#  2. Paritätsprüfung mit Modulo (%):
#     Mit n % 2 wird der Divisionsrest bei Teilung durch 2 bestimmt: Rest 0
#     bedeutet gerade, Rest 1 bedeutet ungerade.
#
#  3. Formatierte Ausgabe mit f-Strings:
#     In f"...{variable}..." wertet Python Ausdrücke in geschweiften Klammern
#     zur Laufzeit aus und fügt sie direkt in die Zeichenkette ein.
#
# ══════════════════════════════════════════════════════════════════════════════
