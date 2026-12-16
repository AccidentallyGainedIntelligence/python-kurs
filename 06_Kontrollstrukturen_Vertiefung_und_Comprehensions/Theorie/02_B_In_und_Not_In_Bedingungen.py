"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 06 · THEORIE 2
  Zugehörigkeit elegant prüfen mit den Operatoren in und not in
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Verstehen, wie "in" als Bedingung prüft, ob ein Element in einer Liste
     oder ein Teiltext in einem String vorkommt.
  2. Den Unterschied zwischen "for x in y" (Durchlaufen) und "if x in y"
     (Prüfen auf Enthaltensein) sicher auseinanderhalten.
  3. Mit "not in" lesbar und direkt abfragen, ob ein Wert noch fehlt.

Stell dir vor, wir prüfen bei einer Registrierung, ob ein Benutzername noch
frei ist, oder gleichen zwei Lagerlisten ab, um gemeinsame Artikel zu finden.
In Python erledigen die beiden Operatoren "in" und "not in" genau diese
Prüfung in einer einzigen, fast wie Englisch lesbaren Zeile.

Zwei Rollen desselben Schlüsselworts "in":

  for zahl in liste_1:   ──▶ Schleife: nacheinander jedes Element holen
  if zahl in liste_2:    ──▶ Prüfung:  ist dieses Element enthalten? (True/False)

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  in         │ Mitgliedschafts-Operator (Membership): Liefert True, wenn ein
             │ Element in einer Liste oder ein Teiltext in einem String steckt.

  not in     │ Verneinung von "in": Liefert True, wenn der gesuchte Wert
             │ gerade NICHT in der geprüften Sammlung enthalten ist.

  Teiltext   │ Eine zusammenhängende Zeichenfolge innerhalb eines größeren
             │ Strings (Substring), z. B. "Welt" innerhalb von "Hallo Welt".
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR PRÜFEN DIE MITGLIEDSCHAFT IN EINER LISTE
# ──────────────────────────────────────────────────────────────────────────────
#  Der Ausdruck "wert in erlaubte_werte" liefert direkt einen Wahrheitswert
#  (True oder False), den wir sofort ausgeben oder in einem if nutzen können.

erlaubte_werte = [1, 2, 3]
wert = 3
print("Ist 3 in [1, 2, 3]?", wert in erlaubte_werte)


# ──────────────────────────────────────────────────────────────────────────────
#  2 · WIR FINDEN GEMEINSAME ZAHLEN ZWEIER LISTEN MIT for + in
# ──────────────────────────────────────────────────────────────────────────────
#  Hier kombinieren wir beide Rollen von "in": Die for-Schleife geht jedes
#  Element aus liste_1 durch, und das innere "if zahl in liste_2" prüft, ob
#  dieselbe Zahl auch in der zweiten Liste vorkommt.

liste_1 = [1, 2, 3, 5, 8]
liste_2 = [4, 6, 2, 8, 1]
print("\nGemeinsame Zahlen in beiden Listen:")
for zahl in liste_1:
    if zahl in liste_2:
        print(f"{zahl} ist auch in liste_2")


# ──────────────────────────────────────────────────────────────────────────────
#  3 · AUCH IN STRINGS FINDET in GANZE TEILTEXTE – UND not in PRÜFT DAS FEHLEN
# ──────────────────────────────────────────────────────────────────────────────
#  Bei Zeichenketten sucht "in" nicht nur nach einzelnen Buchstaben, sondern
#  auch nach kompletten Wörtern wie "Welt". Und statt "if not (9 in ...)"
#  schreiben wir sauber und gut lesbar "if 9 not in erlaubte_werte:".

text = "Hallo Welt"
if "Welt" in text:
    print("\nTeiltext 'Welt' gefunden!")

if 9 not in erlaubte_werte:
    print("9 ist nicht in der Liste enthalten.")


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Zugehörigkeitsoperatoren (in / not in):
#     Beide Operatoren liefern stets einen booleschen Wahrheitswert (True oder
#     False) und funktionieren auf Listen, Tupeln, Strings, Sets und
#     Dictionary-Schlüsseln.
#
#  2. Lesbare Verneinung:
#     "x not in sammlung" ist die idiomatische Schreibweise und gegenüber
#     "not (x in sammlung)" immer vorzuziehen.
#
#  3. Teiltextsuche bei Strings:
#     "teil in text" unterscheidet Groß- und Kleinschreibung (case-sensitive).
#
# ══════════════════════════════════════════════════════════════════════════════
