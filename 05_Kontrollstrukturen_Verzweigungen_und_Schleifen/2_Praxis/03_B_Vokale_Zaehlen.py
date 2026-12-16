"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 05 · PRAXIS 3
  Vokale in einem Text zählen – unabhängig von Groß- und Kleinschreibung
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Einen beliebigen Text über input() einlesen und Zeichen für Zeichen
     auswerten.
  2. Mit .lower() Groß- und Kleinschreibung vorab vereinheitlichen, statt
     doppelt zu prüfen.
  3. Das klassische Zähler-Muster (Initialisieren bei 0, Erhöhen bei Treffer)
     sicher anwenden.

Stell dir vor, wir analysieren Texteingaben in einem Editor oder einer
Auswertungs-Software und wollen zählen, wie oft bestimmte Zeichengruppen
vorkommen. Statt sowohl "A" als auch "a" einzeln abzufragen, vereinheitlichen
wir den Text zuerst in Kleinbuchstaben.

So wandert unser Zähler durch das Wort "Hallo":

  "Hallo".lower()  ──▶  'h'   'a'   'l'   'l'   'o'
                         │     │     │     │     │
  in "aeiou"?           nein  ja!   nein  nein  ja!
  anzahl:                0     1     1     1     2

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  input()    │ Hält das Programm kurz an, zeigt eine Eingabeaufforderung und
             │ liefert die getippte Eingabe immer als Text (String) zurück.

  .lower()   │ String-Methode, die eine Kopie des Textes komplett in
             │ Kleinbuchstaben zurückgibt (z. B. "Hallo" -> "hallo").

  Zähler     │ Eine Ganzzahl-Variable (hier "anzahl"), die vor der Schleife
             │ mit 0 startet und bei jedem Treffer um 1 erhöht wird.

  in         │ Prüft, ob ein einzelnes Zeichen in einer anderen Zeichenkette
             │ enthalten ist (hier: kommt das Zeichen in "aeiou" vor?).
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR LESEN DEN TEXT EIN UND BEREITEN SUCHMENGE UND ZÄHLER VOR
# ──────────────────────────────────────────────────────────────────────────────
#  Zuerst fragen wir den gewünschten Text ab. Danach legen wir fest, welche
#  Zeichen als Vokale zählen, und starten unsere Zählvariable sauber bei 0.

text = input("Bitte einen Text eingeben: ")
vokale = "aeiou"
anzahl = 0


# ──────────────────────────────────────────────────────────────────────────────
#  2 · WIR LAUFEN ZEICHEN FÜR ZEICHEN DURCH UND ZÄHLEN JEDEN TREFFER
# ──────────────────────────────────────────────────────────────────────────────
#  Mit text.lower() wandeln wir den gesamten Text einmalig für den Durchlauf in
#  Kleinbuchstaben um. Die for-Schleife greift sich jedes einzelne Zeichen und
#  erhöht anzahl immer dann um 1, wenn das Zeichen in "aeiou" vorkommt.

for zeichen in text.lower():
    if zeichen in vokale:
        anzahl += 1


# ──────────────────────────────────────────────────────────────────────────────
#  3 · ZUM SCHLUSS GEBEN WIR DIE GESAMTZAHL FORMATIERT AUS
# ──────────────────────────────────────────────────────────────────────────────

print(f"Anzahl der Vokale (a, e, i, o, u): {anzahl}")


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Normalisierung vor dem Vergleich:
#     Mit .lower() oder .upper() lässt sich ein Vergleich unabhängig von Groß-
#     und Kleinschreibung (case-insensitive) umsetzen, ohne doppelte Prüfregeln.
#
#  2. Das Zählermuster (Akkumulator):
#     Eine Zählvariable wird stets VOR der Schleife mit 0 initialisiert und
#     innerhalb der Schleife nur bei erfüllter Bedingung inkrementiert (+= 1).
#
#  3. Strings sind unveränderlich (immutable):
#     text.lower() verändert die ursprüngliche Variable text nicht, sondern
#     liefert eine neue Zeichenkette in Kleinbuchstaben zurück.
#
# ══════════════════════════════════════════════════════════════════════════════
