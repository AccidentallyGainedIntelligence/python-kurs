"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 05 · ÜBUNG 2
  Gemeinsame Buchstaben mehrerer Wörter über Mengen-Schnittmengen finden
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Verstehen, wie Mengen (Sets) doppelte Buchstaben entfernen und über
     intersection() exakt die gemeinsamen Elemente herausfiltern.
  2. Die kompakte Kurzform mit map(set, words) und Entpacken (*) gegen die
     schrittweise Schleifen-Variante vergleichen.

Stell dir vor, wir suchen freie Termine, an denen alle Teammitglieder
gleichzeitig Zeit haben, oder Buchstaben, die in jedem Wort einer Liste
vorkommen. Genau dafür gibt es in der Mathematik und in Python die
Schnittmenge (intersection) von Mengen.

Am Beispiel unserer drei Wörter:

  set("karton")   = {'k', 'a', 'r', 't', 'o', 'n'}
  set("traktor")  = {'t', 'r', 'a', 'k', 'o'}
  set("reaktor")  = {'r', 'e', 'a', 'k', 't', 'o'}
  ────────────────────────────────────────────────────
  Schnittmenge    = {'a', 'k', 'o', 'r', 't'}  (in ALLEN drei Wörtern!)

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  set        │ Ungeordnete Menge ohne Duplikate: set("traktor") enthält jedes
             │ Zeichen nur einmal – ideal für Vergleiche und Schnittmengen.

  intersection│ Mengen-Methode: Behält ausschließlich die Elemente, die in
             │ allen beteiligten Mengen gleichzeitig vorhanden sind.

  map(set,…) │ Wendet die Funktion set() automatisch auf jedes einzelne Wort
             │ der Liste an. Der Stern (*) entpackt diese Sets als Argumente.

  sorted()   │ Sortiert eine Menge oder Liste aufsteigend (hier alphabetisch)
             │ und liefert das Ergebnis als geordnete Liste zurück.

  words[1:]  │ Slicing (Teilliste): Liefert alle Wörter ab Index 1, lässt also
             │ das erste Wort (Index 0) sauber weg.
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR LEGEN UNSERE WORTLISTE AN
# ──────────────────────────────────────────────────────────────────────────────

words = ["karton", "traktor", "reaktor"]


# ──────────────────────────────────────────────────────────────────────────────
#  2 · LÖSUNG 1: KOMPAKTE SCHNITTMENGE IN EINER ZEILE
# ──────────────────────────────────────────────────────────────────────────────
#  map(set, words) macht aus jedem Wort eine Buchstabenmenge. Der Stern (*)
#  übergibt alle drei Mengen einzeln an set.intersection(...), und sorted(...)
#  bringt die Treffer in alphabetische Reihenfolge. Mit "\n".join(...) landet
#  jeder Buchstabe in einer eigenen Zeile.

common_letters = sorted(set.intersection(*map(set, words)))
print("\n".join(common_letters))


# ──────────────────────────────────────────────────────────────────────────────
#  3 · LÖSUNG 2: SCHRITT-FÜR-SCHRITT-VARIANTE ZUM NACHVOLLZIEHEN
# ──────────────────────────────────────────────────────────────────────────────
#  Hier starten wir mit den Buchstaben des ersten Wortes (words[0]) und bilden
#  in einer for-Schleife über alle übrigen Wörter (words[1:]) Schritt für
#  Schritt die Schnittmenge.

gemeinsam = set(words[0])

for wort in words[1:]:
    gemeinsam = gemeinsam.intersection(set(wort))

print("\nSchrittweise geprüft:", sorted(gemeinsam))


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Mengenoperationen (set):
#     Ein Set speichert nur eindeutige Elemente ohne feste Reihenfolge. Mit
#     intersection() (oder dem Operator &) wird die Schnittmenge bestimmt.
#
#  2. Sortierte Ausgabe aus Sets:
#     Da Sets ungeordnet sind, liefert sorted(menge) eine deterministisch
#     sortierte Liste für saubere Ausgaben und Tests.
#
#  3. Slicing zur Vermeidung doppelter Arbeit:
#     Wird das Startelement bereits über words[0] übernommen, iteriert die
#     nachfolgende Schleife gezielt über die Restliste words[1:].
#
# ══════════════════════════════════════════════════════════════════════════════
