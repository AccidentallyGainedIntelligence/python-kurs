"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 03 · THEORIE 1
  Datentypen, Typprüfung und Typumwandlung (Konvertierung)
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Die wichtigsten Grund-Datentypen in Python (int, float, complex, bool,
     str) kennenlernen und sicher anwenden.
  2. Datentypen sauber mit type() anzeigen und im Code mit isinstance() prüfen.
  3. Werte gezielt zwischen Datentypen umwandeln (Konvertierung / Casting)
     und typische Stolperfallen wie int(12.52) kennen.

Stell dir vor, wir speichern die Daten eines Kunden oder einer Messung. Ein
Datentyp legt für Python zwei Dinge fest: wie der Wert im Speicher liegt und
welche Rechen- oder Textoperationen überhaupt erlaubt sind:

  ┌──────────┬────────────────────┬────────────────────────────────────┐
  │ Datentyp │ Beispiel           │ Typischer Einsatz                  │
  ├──────────┼────────────────────┼────────────────────────────────────┤
  │ int      │ 12, 100_000        │ Stückzahlen, Alter, Zähler         │
  │ float    │ 12.52, 1e10        │ Preise, Temperaturen, Messwerte    │
  │ bool     │ True, False        │ Schalter, Prüfungen, Status        │
  │ str      │ "Hallo", 'Welt'    │ Namen, Meldungen, Texte            │
  └──────────┴────────────────────┴────────────────────────────────────┘

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  int / float│ int steht für Ganzzahlen (ohne Nachkomma), float für
             │ Gleitkommazahlen (immer mit Punkt statt Komma, z. B. 12.52).

  complex    │ Komplexe Zahl mit imaginärem Anteil (z. B. 12.5j) — wichtig
             │ in Mathematik und Elektrotechnik, hier zur Vollständigkeit.

  bool       │ Wahrheitswert (Boolean): Kennt nur True (wahr) oder False
             │ (falsch) und entsteht oft automatisch bei Vergleichen.

  is         │ Identitätsoperator: Prüft, ob zwei Variablen exakt auf dasselbe
             │ Objekt im Arbeitsspeicher zeigen (nicht nur denselben Wert).

  isinstance │ Eingebaute Funktion isinstance(wert, typ), mit der wir sauber
             │ prüfen, ob ein Wert zu einem bestimmten Datentyp gehört.

  Casting    │ Bewusste Typumwandlung (Konvertierung) mit int(), float() oder
             │ str(), um z. B. eingelesenen Text "123" in die Zahl 123 zu wandeln.
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR STARTEN MIT NUMERISCHEN DATENTYPEN (ZAHLEN)
# ──────────────────────────────────────────────────────────────────────────────
#  Unterstriche wie in 100_000_000_000 ignoriert Python beim Rechnen — sie
#  dienen allein unserer Lesbarkeit. Achte außerdem auf die wissenschaftliche
#  Schreibweise: 1e10 bedeutet 1 * 10 hoch 10 und erzeugt immer einen float!

mein_integer = 12
mein_float = 12.524870987
mein_complex = 12.5j

print("Gerundet auf 2 Stellen:", round(mein_float, 2))

meine_grosse_zahl = 100_000_000_000
print("Große Zahl mit _:", meine_grosse_zahl)
print("Wissenschaftliche Notation (1e10 = 10 ** 10):", 1e10)
print("Achtung: 10e10 ist 10 * 10 ** 10 (100 Mrd.):", 10e10)


# ──────────────────────────────────────────────────────────────────────────────
#  2 · WIR PRÜFEN WAHRHEITSWERTE (bool)
# ──────────────────────────────────────────────────────────────────────────────
#  True und False werden in Python immer mit großem Anfangsbuchstaben
#  geschrieben. Vergleiche wie mein_integer == 10 liefern automatisch bool.

mein_bool = True
mein_anderer_bool = False
print("Ist mein_integer == 10?", mein_integer == 10)


# ──────────────────────────────────────────────────────────────────────────────
#  3 · WIR ARBEITEN MIT ZEICHENKETTEN (str) UND ANFÜHRUNGSZEICHEN
# ──────────────────────────────────────────────────────────────────────────────
#  Doppelte ("...") und einfache ('...') Anführungszeichen sind in Python
#  gleichwertig. Wenn wir im Text selbst Anführungszeichen ausgeben möchten,
#  setzen wir außen einfach die jeweils andere Sorte. Einen eigenen char-Typ
#  für einzelne Zeichen kennt Python nicht — auch ein Zeichen ist ein str.

mein_string = "Hallo"
mein_anderer_string = 'Hallo'

print("Gleicher String im Speicher (is):", mein_string is mein_anderer_string)

print('Hallo Herr "Muster"')
print("Hallo Herr 'Muster'")


# ──────────────────────────────────────────────────────────────────────────────
#  4 · WIR FRAGEN DATENTYPEN MIT type() UND isinstance() AB
# ──────────────────────────────────────────────────────────────────────────────
#  type() zeigt uns beim Lernen und Debuggen sofort den genauen Typ an.
#  In echten Bedingungen im Programm verwenden wir jedoch immer isinstance(),
#  weil diese Prüfung sauberer ist und auch Vererbung berücksichtigt.

print("\nTypen anzeigen mit type():")
print(type(mein_integer))
print(type(mein_float))
print(type(mein_bool))
print(type(mein_string))

print("Ist mein_integer ein int?", isinstance(mein_integer, int))


# ──────────────────────────────────────────────────────────────────────────────
#  5 · WIR WANDELN DATENTYPEN GEZIELT UM (KONVERTIERUNG / CASTING)
# ──────────────────────────────────────────────────────────────────────────────
#  Wichtige Falle beim Umwandeln von float nach int: int(12.52487) rundet
#  NICHT auf 13, sondern schneidet alles hinter dem Punkt hart ab -> 12!
#  Und bei int("12a3") würde Python sofort einen ValueError melden, weil "a"
#  keine gültige Ziffer ist.

print("\nTypumwandlungen:")
print("float -> int (schneidet Nachkomma ab!):", int(mein_float))
print("int -> float:", float(mein_integer))
print("int -> str:", str(mein_integer))
print("str -> int:", int("123"))


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Grund-Datentypen in Python:
#     Zahlen werden als int (Ganzzahl), float (Gleitkommazahl) oder complex
#     gespeichert; Wahrheitswerte als bool (True/False); Texte als str
#     (Zeichenkette — auch für einzelne Zeichen, da kein char-Typ existiert).
#
#  2. Typprüfung:
#     type(x) gibt die konkrete Klasse eines Objekts zurück; für Prüfungen im
#     Programmfluss ist isinstance(x, Typ) die empfohlene Standardfunktion.
#
#  3. Explizite Typkonvertierung (Casting):
#     int(), float() und str() wandeln kompatible Werte um. Bei int(float)
#     werden Nachkommastellen ohne Rundung abgeschnitten; nicht-numerische
#     Zeichenketten lösen bei int(...) einen ValueError aus.
#
# ══════════════════════════════════════════════════════════════════════════════
