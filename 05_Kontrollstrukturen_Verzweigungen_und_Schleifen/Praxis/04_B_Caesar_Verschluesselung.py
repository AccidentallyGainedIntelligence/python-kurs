"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 05 · PRAXIS 4
  Texte zyklisch verschlüsseln und entschlüsseln (Caesar-Verfahren)
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Das Grundprinzip der symmetrischen Verschlüsselung mit derselben
     Verschiebung für Hin- und Rückweg umsetzen.
  2. Mit dem Modulo-Operator (% 26) nach dem Buchstaben Z nahtlos wieder bei A
     ankommen (zyklischer Überlauf).
  3. Zwei gleichwertige Lösungswege vergleichen: über Zeichencodes (ord/chr)
     und über direkte Alphabet-Strings (.index).

Stell dir vor, wir möchten einen Text nach einer festen Regel unlesbar machen
und später mit demselben Schlüssel wieder herstellen. Beim Caesar-Verfahren
rücken wir jeden Buchstaben um eine feste Schrittzahl im Alphabet weiter –
Satzzeichen und Leerzeichen bleiben dabei unverändert.

So wirkt eine Verschiebung um +4 am Ende des Alphabets:

  Position:  ...  23    24    25  ──(+1)──▶   0     1     2  ...
                 ┌───┐ ┌───┐ ┌───┐          ┌───┐ ┌───┐ ┌───┐
  Buchstabe:     │ X │ │ Y │ │ Z │          │ A │ │ B │ │ C │
                 └───┘ └───┘ └───┘          └───┘ └───┘ └───┘
  Beispiel: Y (24) + 4 = 28  ──▶  28 % 26 = 2  ──▶  C

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  ord()      │ Liefert den numerischen Unicode-/ASCII-Code eines Zeichens
             │ (z. B. ord("A") = 65, ord("a") = 97).

  chr()      │ Gegenstück zu ord(): Wandelt eine ganze Codezahl zurück in das
             │ dazugehörige Zeichen (z. B. chr(69) = "E").

  Modulo (%) │ Gibt den Divisionsrest zurück. Mit % 26 springt jede Position
             │ über 25 automatisch zurück in den Bereich 0 bis 25.

  .strip()   │ Entfernt versehentliche Leerzeichen am Anfang und Ende einer
             │ Benutzereingabe (z. B. " e " -> "e").

  .index()   │ Sucht ein Zeichen in einem String und gibt dessen erste
             │ Indexposition (0 bis 25) zurück.
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR LESEN TEXT, VERSCHIEBUNG UND MODUS EIN
# ──────────────────────────────────────────────────────────────────────────────
#  Der Verschiebewert muss mit int() in eine ganze Zahl umgewandelt werden.
#  Wenn wir entschlüsseln ("e"), kehren wir einfach das Vorzeichen um: Aus +4
#  wird -4, und dieselbe Formel läuft automatisch rückwärts.

text = input("Text eingeben: ")
verschiebung = int(input("Verschiebewert (z. B. 4): "))
modus = input("Verschlüsseln (v) oder Entschlüsseln (e)? ").strip().lower()

if modus == "e":
    verschiebung = -verschiebung


# ──────────────────────────────────────────────────────────────────────────────
#  2 · LÖSUNG 1: BERECHNUNG ÜBER ZEICHENCODES MIT ord() UND chr()
# ──────────────────────────────────────────────────────────────────────────────
#  Wir prüfen für jedes Zeichen, ob es ein Großbuchstabe ("A" bis "Z") oder ein
#  Kleinbuchstabe ("a" bis "z") ist. Die Formel macht vier klare Schritte:
#    1. ord(zeichen) - ord("A")  -> Position im Alphabet (0 bis 25)
#    2. + verschiebung           -> nach rechts oder links verschieben
#    3. % 26                     -> am Alphabet-Ende sauber wieder vorne starten
#    4. + ord("A")               -> zurück zum echten Zeichencode

ergebnis = ""
for zeichen in text:
    if "A" <= zeichen <= "Z":
        neu = (ord(zeichen) - ord("A") + verschiebung) % 26 + ord("A")
        ergebnis += chr(neu)
    elif "a" <= zeichen <= "z":
        neu = (ord(zeichen) - ord("a") + verschiebung) % 26 + ord("a")
        ergebnis += chr(neu)
    else:
        ergebnis += zeichen

print("Ergebnis:", ergebnis)


# ──────────────────────────────────────────────────────────────────────────────
#  3 · LÖSUNG 2 (ALTERNATIVE): ALPHABET-STRINGS UND .index()
# ──────────────────────────────────────────────────────────────────────────────
#  Ganz ohne ord() und chr() geht es ebenfalls: Wir schreiben beide Alphabete
#  als Strings auf, suchen die aktuelle Stelle mit .index(zeichen), rechnen mit
#  % 26 den neuen Index aus und lesen das neue Zeichen per [neuer_index] ab.

kleinbuchstaben = "abcdefghijklmnopqrstuvwxyz"
grossbuchstaben = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
ergebnis_alt = ""

for zeichen in text:
    if zeichen in kleinbuchstaben:
        index = kleinbuchstaben.index(zeichen)
        neuer_index = (index + verschiebung) % 26
        ergebnis_alt += kleinbuchstaben[neuer_index]
    elif zeichen in grossbuchstaben:
        index = grossbuchstaben.index(zeichen)
        neuer_index = (index + verschiebung) % 26
        ergebnis_alt += grossbuchstaben[neuer_index]
    else:
        ergebnis_alt += zeichen  # Sonderzeichen und Leerzeichen bleiben

print("Ergebnis (Alternative):", ergebnis_alt)


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Symmetrisches Prinzip:
#     Verschlüsselung (+k) und Entschlüsselung (-k) verwenden denselben
#     Schlüssel mit umgekehrtem Vorzeichen.
#
#  2. Zyklische Arithmetik mit Modulo:
#     In Python liefert (wert % 26) auch für negative Zahlen immer ein Ergebnis
#     im Bereich 0 bis 25 – ideal für zyklische Verschiebungen.
#
#  3. Zeichencodierung (ord / chr):
#     ord() übersetzt ein einzelnes Zeichen in seinen ganzzahligen Zeichencode,
#     chr() führt die Umkehrung durch.
#
# ══════════════════════════════════════════════════════════════════════════════
