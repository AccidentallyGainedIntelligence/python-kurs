"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 03 · THEORIE 2
  Vergleiche, In-Place-Operatoren, float-Aufwertung und Text-Operationen
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Alle sechs Vergleichsoperatoren (==, !=, >, <, >=, <=) sicher nutzen
     und wissen, dass sie immer einen Wahrheitswert (bool) liefern.
  2. Werte kompakt mit In-Place-Operatoren (+=, -=, *=, /=) aktualisieren und
     die automatische float-Aufwertung erkennen.
  3. Verstehen, welche Operatoren bei Strings erlaubt sind (+ und *) und wie
     Python Texte über ASCII-Werte (ord) und Hexadezimalzahlen (hex) vergleicht.

Stell dir vor, wir prüfen in einem Programm einen Lagerbestand, passen ihn
laufend an und vergleichen Artikelnamen alphabetisch. Python arbeitet dabei
nach klaren Typ-Regeln:

  ┌─────────────────────┬───────────────────────────────┬───────────────────┐
  │ Ausdruck            │ Ergebnis                      │ Datentyp          │
  ├─────────────────────┼───────────────────────────────┼───────────────────┤
  │ 8 >= 8              │ True                          │ bool              │
  │ 10 / 2              │ 5.0                           │ float (immer!)    │
  │ "Hallo" * 3         │ "HalloHalloHallo"             │ str               │
  │ "Hallo" + 3         │ TypeError! (nicht erlaubt)    │ Fehler            │
  └─────────────────────┴───────────────────────────────┴───────────────────┘

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  In-Place   │ Kurzschreibweise wie x += 1 für x = x + 1. Spart Tipparbeit
  Operator   │ und macht Zähler- oder Kontostand-Änderungen sofort lesbar.

  float-     │ Sobald in einer Rechnung ein float oder ein / vorkommt, wird
  Aufwertung │ das gesamte Rechenergebnis automatisch zum Typ float.

  ASCII /    │ Jedem Zeichen ist eine eindeutige Zahl zugeordnet (z. B. "c" =
  ord()      │ 99). Die Funktion ord() liefert diese Zeichen-Nummer zurück.

  Hex (hex)  │ Zahlensystem zur Basis 16 (Ziffern 0-9 und a-f), erkennbar am
             │ Präfix 0x (z. B. 0xab = 171) — wichtig für Farben und Speicher.
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR PRÜFEN ALLE SECHS VERGLEICHSOPERATOREN
# ──────────────────────────────────────────────────────────────────────────────
#  Jeder Vergleich beantwortet eine Ja/Nein-Frage und liefert deshalb immer
#  entweder True oder False.

x = 8
print("Gleichheit (x == 10):     ", x == 10)
print("Ungleichheit (x != 10):   ", x != 10)
print("Größer als (x > 5):       ", x > 5)
print("Kleiner als (x < 8):      ", x < 8)
print("Größer gleich (x >= 8):   ", x >= 8)
print("Kleiner gleich (x <= 8):  ", x <= 8)


# ──────────────────────────────────────────────────────────────────────────────
#  2 · WIR AKTUALISIEREN x MIT IN-PLACE-OPERATOREN
# ──────────────────────────────────────────────────────────────────────────────
#  Wir erhöhen x erst klassisch mit x = x + 1 und dann kompakt mit x += 1.
#  Beachte den letzten Schritt x /= 2: Durch die Division wechselt x von int
#  zu float!

print("\nIn-Place-Operatoren:")
x = x + 1
x += 1
print("Nach +1 und += 1:", x)

x -= 1
x *= 2
x /= 2
print("Nach -= 1, *= 2, /= 2:", x, type(x))


# ──────────────────────────────────────────────────────────────────────────────
#  3 · WIR BEOBACHTEN DIE AUTOMATISCHE FLOAT-AUFWERTUNG
# ──────────────────────────────────────────────────────────────────────────────
#  Steckt irgendwo in einer längeren Rechnung ein / oder eine Kommazahl wie
#  2.0, wandelt Python das Gesamtergebnis automatisch in float um.
#  Hinweis: Eine Division durch 0 (z. B. 1 / 0) ist verboten und löst sofort
#  einen ZeroDivisionError aus.

print("\nTyp von 10 / 3:", type(10 / 3))

ergebnis = 1 + 2 * 3 / 4 * 100 - 12 + 2.0
print("Mit float in der Rechnung:", ergebnis, type(ergebnis))
print("Zurück als Ganzzahl int():", int(ergebnis))


# ──────────────────────────────────────────────────────────────────────────────
#  4 · WAS BEI TEXTEN (str) ERLAUBT IST — UND WAS NICHT
# ──────────────────────────────────────────────────────────────────────────────
#  Texte dürfen wir mit + aneinanderhängen (Verkettung) und mit * und einer
#  Ganzzahl vervielfachen. Unzulässige Mischungen wie text + zahl, text * 1.1
#  oder text / zahl lehnt Python dagegen mit einem TypeError ab.

zahl = 3
text = "Hallo"

print("\nText-Operationen:")
print("String-Verkettung (+):", text + " " + text)
print("String-Wiederholung (*):", text * zahl)


# ──────────────────────────────────────────────────────────────────────────────
#  5 · LEXIKOGRAFISCHER VERGLEICH, ASCII-NUMMER UND HEXADEZIMAL
# ──────────────────────────────────────────────────────────────────────────────
#  Wenn Python zwei Wörter mit > vergleicht, schaut es auf die zugrundeliegende
#  Zeichen-Nummer: Da "h" weiter hinten liegt als "a", ist "hallo" > "apfel"
#  wahr (True). Mit ord() sehen wir diese Zahl direkt, und mit int(..., 16)
#  bzw. hex() wechseln wir bequem zwischen Hexadezimal- und Dezimalsystem.

print('\n"hallo" > "apfel":', "hallo" > "apfel")
print('ASCII-Nummer von "c":', ord("c"))
print('Hex "0xab" als int:', int("0xab", 16))
print("int 171 als Hex:", hex(171))


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Vergleichsoperatoren:
#     ==, !=, >, <, >= und <= vergleichen Operanden und geben stets einen
#     booleschen Wahrheitswert (bool: True oder False) zurück.
#
#  2. Typ-Aufwertung und In-Place-Operatoren:
#     +=, -=, *= und /= aktualisieren Variablen direkt. Sobald ein Ausdruck
#     eine Division (/) oder einen float-Operanden enthält, wird das Ergebnis
#     zum Datentyp float aufgewertet.
#
#  3. String-Operatoren und Zeichencodierung:
#     Auf Strings sind + (Konkatenation zweier Strings) und * (Wiederholung
#     mit int) definiert. Textvergleiche erfolgen lexikografisch über die
#     Unicode-/ASCII-Codepunkte (abfragbar per ord()).
#
# ══════════════════════════════════════════════════════════════════════════════
