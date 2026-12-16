r"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 01 · THEORIE 1
  Konsolenausgaben mit print() und dynamische Variablen
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Verstehen, wie Python Code Zeile für Zeile ausführt und Text mit print()
     sichtbar im Terminal ausgibt.
  2. Erleben, dass Variablen in Python dynamisch typisiert sind und jederzeit
     neue Datentypen aufnehmen können.
  3. Die Steuerparameter sep (Trennzeichen) und end (Zeilenende) von print()
     sicher anwenden.

Stell dir vor, wir schreiben unser allererstes kleines Programm — zum Beispiel
ein Status-Skript, das im Terminal eine kurze Meldung und Messwerte ausgibt.
Python arbeitet dabei wie ein Übersetzer, der unseren Code streng von oben nach
unten Zeile für Zeile liest und sofort ausführt:

  Zeile 1  ──►  print("Hallo")           ──►  Ausgabe im Terminal
  Zeile 2  ──►  x = 10                   ──►  Speicherplatz x erhält 10 (int)
  Zeile 3  ──►  x = "Hallo"              ──►  Speicherplatz x erhält "Hallo" (str)

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  print()    │ Eingebaute Funktion für die Konsolenausgabe: Sie schreibt Texte
             │ oder Variablenwerte sichtbar in das Terminal.

  Variable   │ Ein benannter Speicherplatz im Arbeitsspeicher, dem wir mit dem
             │ Zuweisungsoperator (=) einen Wert geben.

  int        │ Kurz für "Integer" (Ganzzahl) — steht für ganze Zahlen ohne
             │ Nachkommastellen, zum Beispiel 10 oder -4.

  str        │ Kurz für "String" (Zeichenkette) — steht für normalen Text, der
             │ immer in Anführungszeichen ("..." oder '...') steht.

  float      │ Steht für "Floating-Point Number" (Gleitkommazahl) — eine Zahl
             │ mit Nachkommastellen, in Python immer mit Punkt (1.5).

  sep        │ Kurz für "Separator" (Trennzeichen): Bestimmt bei print(),
             │ welches Zeichen zwischen mehreren Werten eingefügt wird.

  end        │ Bestimmt bei print(), was ganz am Ende der Ausgabe angehängt
             │ wird — standardmäßig ein Zeilenumbruch (\n).
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR GEBEN UNSEREN ERSTEN TEXT IM TERMINAL AUS
# ──────────────────────────────────────────────────────────────────────────────
#  Ein Text wie "Hallo" allein bewirkt im Programm noch nichts Sichtbares.
#  Erst wenn wir ihn an die Funktion print() übergeben, erscheint er im
#  Terminal auf dem Bildschirm.

print("Hallo")


# ──────────────────────────────────────────────────────────────────────────────
#  2 · WIR SEHEN, WIE VARIABLEN IHREN DATENTYP WECHSELN
# ──────────────────────────────────────────────────────────────────────────────
#  Jetzt legen wir eine Variable namens x an. In Python müssen wir vorher
#  keinen festen Datentyp festlegen — Python erkennt den Typ automatisch am
#  zugewiesenen Wert (dynamische Typisierung).
#
#      x = 10       ──►  ┌─────────┐  int (Ganzzahl)
#      x = "Hallo"  ──►  │ "Hallo" │  str (Zeichenkette)
#      x = 1.5      ──►  │   1.5   │  float (Gleitkommazahl)
#                        └─────────┘

x = 10
x = "Hallo"
print(x)

x = 1.5
print(x)


# ──────────────────────────────────────────────────────────────────────────────
#  3 · WIR STEUERN TRENNZEICHEN (sep) UND ZEILENENDE (end)
# ──────────────────────────────────────────────────────────────────────────────
#  Übergeben wir mehrere Werte mit Komma getrennt an print(), setzt Python
#  standardmäßig genau ein Leerzeichen dazwischen. Mit sep="-" tauschen wir
#  dieses Leerzeichen gegen einen Bindestrich aus.
#
#      print(1.5, 1, "Text")          ──►  1.5 1 Text
#      print(1.5, 1, "Text", sep="-") ──►  1.5-1-Text

print(x, 1, "Text")
print(x, 1, "Text", sep="-")

#  Normalerweise springt print() nach jeder Ausgabe automatisch in eine neue
#  Zeile (Zeilenumbruch \n). Setzen wir end=" ", bleibt der Cursor in derselben
#  Zeile stehen und der nächste print()-Aufruf schließt direkt dahinter an:

print("Hallo", end=" ")
print("Welt")


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Interpretierte Ausführung:
#     Python führt Anweisungen sequenziell (Zeile für Zeile von oben nach
#     unten) aus; sichtbare Terminalausgaben erfolgen über die Funktion print().
#
#  2. Dynamische Typisierung:
#     Der Datentyp einer Variable wird zur Laufzeit durch den zugewiesenen
#     Wert bestimmt (z. B. int, str, float) und kann durch erneute Zuweisung
#     jederzeit wechseln.
#
#  3. Schlüsselwortparameter von print():
#     Mit sep="..." wird das Trennzeichen zwischen mehreren Übergabeparametern
#     festgelegt (Standard: Leerzeichen); mit end="..." das Abschlusszeichen
#     der Ausgabe (Standard: Zeilenumbruch \n).
#
# ══════════════════════════════════════════════════════════════════════════════
