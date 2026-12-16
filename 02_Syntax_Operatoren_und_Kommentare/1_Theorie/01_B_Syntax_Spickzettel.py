"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 02 · THEORIE 1
  Kurzübersicht: Wichtige Python-Zeichen und Klammern (Syntax)
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Die acht wichtigsten Syntax-Zeichen in Python sicher auseinanderhalten.
  2. Den entscheidenden Unterschied zwischen Zuweisung (=) und Vergleich (==)
     sofort erkennen.
  3. Wissen, wofür runde (), eckige [] und geschweifte {} Klammern stehen.

Stell dir vor, wir lesen zum ersten Mal fremden Python-Code und sehen überall
Klammern, Doppelpunkte und Anführungszeichen. Sobald wir die Bedeutung dieser
wenigen Grundzeichen kennen, wird jeder Code sofort lesbar:

  ┌────────┬───────────────────────────────────────────────────────────────┐
  │ Symbol │ Aufgabe in Python                                             │
  ├────────┼───────────────────────────────────────────────────────────────┤
  │ #      │ Kommentar: Alles dahinter in der Zeile ignoriert Python.      │
  │ ()     │ Funktionsaufruf print("...") oder Rechenreihenfolge (2+3)*4.  │
  │ "" ''  │ Zeichenkette (String): Kennzeichnet reinen Text.              │
  │ []     │ Liste [1, 2, 3] oder Zugriff per Index liste[0].              │
  │ {}     │ Wörterbuch {"Name": "Max"} oder Menge (Set).                  │
  │ =      │ Zuweisung: Speichert einen Wert in einer Variable.            │
  │ ==     │ Vergleich: Prüft, ob zwei Werte gleich sind (True/False).     │
  │ :      │ Doppelpunkt: Leitet einen eingerückten Code-Block ein.        │
  └────────┴───────────────────────────────────────────────────────────────┘

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  Syntax     │ Die verbindlichen Schreibregeln einer Programmiersprache —
             │ fehlen Klammern oder Doppelpunkte, meldet Python einen Fehler.

  Kommentar  │ Ein Hinweis für Menschen, der mit # beginnt und von Python bei
             │ der Ausführung vollständig übersprungen wird.

  Zuweisung  │ Mit einem einzelnen Gleichheitszeichen (=) legen wir einen Wert
             │ unter einem Variablennamen ab (z. B. name = "Max").

  Vergleich  │ Mit zwei Gleichheitszeichen (==) prüfen wir, ob links und rechts
             │ derselbe Wert steht — das Ergebnis ist immer True oder False.
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR PRÜFEN DIE SYNTAX MIT EINEM KLASSISCHEN AUFRUF
# ──────────────────────────────────────────────────────────────────────────────
#  Hier sehen wir gleich zwei Grundzeichen im Zusammenspiel: Die runden
#  Klammern () rufen die Funktion print auf, und die doppelten Anführungs-
#  zeichen "" markieren "Hello World!" als reinen Text (String).
#  Wichtig: In Python leitet niemals "//" einen Kommentar ein, sondern immer
#  die Raute "#".

print("Hello World!")


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Klammertypen in Python:
#     Runde Klammern () dienen Funktionsaufrufen, Tupeln und Rechenvorrang;
#     eckige Klammern [] kennzeichnen Listen und Indexzugriffe; geschweifte
#     Klammern {} definieren Dictionaries und Sets.
#
#  2. Zuweisung (=) vs. Gleichheitsvergleich (==):
#     Ein einzelnes = weist einer Variable einen Wert zu; ein doppeltes ==
#     vergleicht zwei Ausdrücke und liefert einen Wahrheitswert (bool).
#
#  3. Blockeinleitung durch Doppelpunkt (:):
#     Kontrollstrukturen (if, for, while) und Funktionsdefinitionen (def)
#     enden im Kopf immer mit einem Doppelpunkt und einem eingerückten Block.
#
# ══════════════════════════════════════════════════════════════════════════════
