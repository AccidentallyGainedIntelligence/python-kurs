"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 05 · PRAXIS 11
  Bug Detective: Zwei klassische Matrix-Fehler erkennen und sauber beheben
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Verstehen, warum [[0] * 5] * 5 eine gefährliche Referenz-Falle baut und
     wie wir stattdessen fünf echte, unabhängige Zeilen anlegen.
  2. Den typischen Off-by-One-Fehler (IndexError) bei der Gegendiagonale
     erkennen und mit groesse - row - 1 sauber korrigieren.

Stell dir vor, wir bauen ein 5×5-Spielfeld oder einen Sitzplan und setzen in
Zeile 0 eine 1 – plötzlich taucht diese 1 in allen fünf Zeilen gleichzeitig
auf! Das passiert, wenn Python statt fünf getrennter Zeilen nur fünf Verweise
auf dieselbe innere Liste anlegt.

Der Unterschied im Speicher auf einen Blick:

  FALSCH: [[0] * 5] * 5                RICHTIG: eigene Liste pro Durchlauf
  ┌───┐                                ┌───┐
  │ 0 ├──┐                             │ 0 ├──▶ [0, 0, 0, 0, 0]  (eigenes Objekt)
  │ 1 ├──┼──▶ [0, 0, 0, 0, 0]          │ 1 ├──▶ [0, 0, 0, 0, 0]  (eigenes Objekt)
  │ 2 ├──┘    (alle zeigen auf         │ 2 ├──▶ [0, 0, 0, 0, 0]  (eigenes Objekt)
  └───┘        dieselbe Liste!)        └───┘

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  Matrix     │ Eine 2D-Tabelle aus Zeilen und Spalten – in Python als Liste
             │ von Listen umgesetzt: liste[zeile][spalte].

  Referenz   │ Ein Verweis auf ein Objekt im Arbeitsspeicher. Teilen sich
             │ mehrere Zeilen dieselbe Referenz, ändert ein Schreibzugriff alle.

  _ (Schleife)│ Konvention für eine Schleifenvariable, deren Wert wir im Block
             │ nicht brauchen – die Schleife soll schlicht 5-mal laufen.

  Off-by-One │ Typischer Grenzfehler um genau 1: Bei 5 Elementen sind nur die
             │ Indizes 0 bis 4 gültig; Index 5 löst sofort einen IndexError aus.
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · KORREKTUR 1: FÜNF EIGENE, UNABHÄNGIGE ZEILEN-LISTEN ANLEGEN
# ──────────────────────────────────────────────────────────────────────────────
#  Statt [[0] * groesse] * groesse legen wir in einer for-Schleife bei jedem
#  Durchlauf ein brandneues [0] * groesse an und hängen es an "liste" an.
#  So besitzt jede Zeile ihren eigenen Speicherplatz.

groesse = 5

liste = []
for _ in range(groesse):
    zeile = [0] * groesse
    liste.append(zeile)

print("Initialzustand:")
for zeile in liste:
    print(zeile)


# ──────────────────────────────────────────────────────────────────────────────
#  2 · KORREKTUR 2: HAUPT- UND GEGENDIAGONALE OHNE IndexError SETZEN
# ──────────────────────────────────────────────────────────────────────────────
#  Bei groesse = 5 sind die gültigen Indizes 0, 1, 2, 3, 4.
#  - Hauptdiagonale (links oben nach rechts unten): (0,0), (1,1), ..., (4,4)
#  - Gegendiagonale (rechts oben nach links unten): groesse - row - 1
#    liefert für row = 0..4 genau die Spalten 4, 3, 2, 1, 0 (nie 5!).

for row in range(groesse):
    liste[row][row] = 1                  # Hauptdiagonale
    liste[row][groesse - row - 1] = 1    # Gegendiagonale


# ──────────────────────────────────────────────────────────────────────────────
#  3 · ERGEBNIS ZEILENWEISE UND ALS ROHLISTE PRÜFEN
# ──────────────────────────────────────────────────────────────────────────────

print("\nNach dem Setzen der Diagonalen:")
for zeile in liste:
    print(zeile)

print("\nGesamte Liste:", liste)


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Flache Vervielfachung bei verschachtelten Listen vermeiden:
#     [[0] * n] * n kopiert lediglich die Referenz auf eine einzige innere
#     Liste. Für unabhängige 2D-Matrizen muss jede Zeile neu erzeugt werden.
#
#  2. 0-basierte Rückwärtsindizierung:
#     Der letzte gültige Index einer Liste der Länge n ist stets n - 1. Die
#     Gegendiagonale einer quadratischen Matrix liegt daher bei [row][n - row - 1].
#
#  3. Lesbare Matrix-Ausgabe:
#     Das zeilenweise Ausgeben mit "for zeile in liste: print(zeile)" macht
#     2D-Strukturen beim Debuggen sofort visuell prüfbar.
#
# ══════════════════════════════════════════════════════════════════════════════
