"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 06 · ÜBUNG 1
  Sechs kompakte Kontrollstruktur-Funktionen mit eingebauten Doctests
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Alle Kernbausteine der Kontrollstrukturen (while, for, verschachtelte
     Schleifen, or, if/elif/else und verschachtelte Bedingungen) gezielt in
     eigenen Funktionen trainieren.
  2. Verstehen, wie automatische Beispieltests (Doctests mit ">>>") unseren
     Code sofort beim Ausführen überprüfen.

Stell dir vor, wir schreiben sechs kleine, wiederverwendbare Werkzeug-
Funktionen – vom Summieren über das Zählen von Zeichen bis zur Login-Prüfung.
Dank der eingebauten Doctests prüfen wir alle 18 Testfälle auf einen Schlag.

Die sechs Bausteine im Überblick:

  ┌──────────────────┬──────────────────────────────────────────────────────┐
  │ sum_up_to(n)     │ while-Schleife mit laufender Summe (1 bis n)         │
  │ count_char(t, c) │ for-Schleife über Text, exakter Zeichenvergleich     │
  │ matrix_sum(m)    │ verschachtelte Schleife über 2D-Liste (Zeile/Wert)   │
  │ any_true(a, b)   │ logisches ODER mit sauberem bool()-Rückgabewert      │
  │ get_sign(number) │ Dreiteilung per if / elif / else                     │
  │ login_check(u,p) │ verschachtelte if-Prüfung (Konto + Passwort)         │
  └──────────────────┴──────────────────────────────────────────────────────┘

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  def/return │ Mit "def" legen wir eine wiederverwendbare Funktion an; "return"
             │ beendet sie und gibt das berechnete Ergebnis an den Aufrufer.

  Doctest    │ Beispielaufrufe mit ">>>" direkt im Docstring einer Funktion.
             │ Das Modul doctest führt sie aus und vergleicht Soll mit Ist.

  bool(...)  │ Wandelt einen Ausdruck explizit in einen echten Wahrheitswert
             │ (True oder False) um.

  __main__   │ Schutzzeile "if __name__ == '__main__':" sorgt dafür, dass die
             │ Testausgabe nur beim direkten Start dieser Datei erscheint.
"""


# ──────────────────────────────────────────────────────────────────────────────
#  1 · ÜBUNG 1: LAUFENDE SUMME MIT EINER while-SCHLEIFE
# ──────────────────────────────────────────────────────────────────────────────
#  Wir starten mit total = 0 und i = 1. Solange i <= n gilt, addieren wir i
#  dazu und erhöhen i um 1. Bei n = 0 ist 1 <= 0 sofort falsch – die Schleife
#  läuft kein einziges Mal und wir geben sauber 0 zurück.

def sum_up_to(n):
    """Berechnet die Summe aller ganzen Zahlen von 1 bis einschließlich n.

    >>> sum_up_to(5)
    15
    >>> sum_up_to(1)
    1
    >>> sum_up_to(0)
    0
    """
    total = 0
    i = 1
    while i <= n:
        total += i
        i += 1
    return total


# ──────────────────────────────────────────────────────────────────────────────
#  2 · ÜBUNG 2: ZEICHEN ZÄHLEN MIT EINER for-SCHLEIFE
# ──────────────────────────────────────────────────────────────────────────────
#  Wir gehen den Text Zeichen für Zeichen durch. Weil "==" Groß- und
#  Kleinschreibung exakt unterscheidet, zählt count_char("BbB", "b") genau 1.

def count_char(text, char):
    """Zählt, wie häufig das Zeichen char exakt im übergebenen Text erscheint.

    >>> count_char("Programmieren", "r")
    3
    >>> count_char("Python", "z")
    0
    >>> count_char("BbB", "b")
    1
    """
    count = 0
    for c in text:
        if c == char:
            count += 1
    return count


# ──────────────────────────────────────────────────────────────────────────────
#  3 · ÜBUNG 3: ZWEIDIMENSIONALE MATRIX SUMMIEREN (VERSCHACHTELTE SCHLEIFEN)
# ──────────────────────────────────────────────────────────────────────────────
#  Die äußere Schleife holt sich Zeile für Zeile aus der 2D-Liste; die innere
#  addiert jeden einzelnen Zahlenwert. Leere Zeilen wie [] überspringt Python
#  dabei ganz automatisch.

def matrix_sum(matrix):
    """Addiert sämtliche Zahlen innerhalb einer zweidimensionalen Liste (Matrix).

    >>> matrix_sum([[2, 3], [4, 5]])
    14
    >>> matrix_sum([[7]])
    7
    >>> matrix_sum([[], [3, -3], []])
    0
    """
    total = 0
    for row in matrix:
        for value in row:
            total += value
    return total


# ──────────────────────────────────────────────────────────────────────────────
#  4 · ÜBUNG 4: LOGISCHES ODER MIT GARANTIERTEM BOOLEAN-ERGEBNIS
# ──────────────────────────────────────────────────────────────────────────────
#  Sobald mindestens einer der beiden Werte wahr ist, liefert "a or b" einen
#  wahren Wert; das umschließende bool(...) stellt sicher, dass das Ergebnis
#  immer exakt True oder False ist.

def any_true(a, b):
    """Gibt True zurück, sobald mindestens einer der beiden Wahrheitswerte True ist.

    >>> any_true(True, False)
    True
    >>> any_true(False, False)
    False
    >>> any_true(True, True)
    True
    """
    return bool(a or b)


# ──────────────────────────────────────────────────────────────────────────────
#  5 · ÜBUNG 5: VORZEICHEN BESTIMMEN PER if / elif / else
# ──────────────────────────────────────────────────────────────────────────────
#  Genau drei sich gegenseitig ausschließende Fälle: größer 0 ("positiv"),
#  kleiner 0 ("negativ") oder genau 0 ("null").

def get_sign(number):
    """Bestimmt das Vorzeichen einer Zahl als Text: "positiv", "negativ" oder "null".

    >>> get_sign(9)
    'positiv'
    >>> get_sign(-7)
    'negativ'
    >>> get_sign(0)
    'null'
    """
    if number > 0:
        return "positiv"
    elif number < 0:
        return "negativ"
    else:
        return "null"


# ──────────────────────────────────────────────────────────────────────────────
#  6 · ÜBUNG 6: VERSCHACHTELTE BEDINGUNGEN BEIM LOGIN-CHECK
# ──────────────────────────────────────────────────────────────────────────────
#  Zuerst prüfen wir den Benutzernamen; nur wenn dieser passt, folgt innen die
#  Passwortprüfung. In jedem anderen Fall landet die Funktion unten bei "Fehler".

def login_check(user, pwd):
    """Prüft Benutzername und Passwort über verschachtelte Bedingungen.

    >>> login_check('admin', 'secret')
    'Zugriff'
    >>> login_check('admin', 'falsch')
    'Fehler'
    >>> login_check("gast", "secret")
    'Fehler'
    """
    if user == "admin":
        if pwd == "secret":
            return "Zugriff"
    return "Fehler"


# ──────────────────────────────────────────────────────────────────────────────
#  7 · ZUM ABSCHLUSS STARTEN WIR ALLE DOCTESTS AUTOMATISCH
# ──────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    import doctest

    result = doctest.testmod(verbose=True)
    print(f"\nErgebnis: {result.attempted} Tests ausgeführt, {result.failed} fehlgeschlagen.")


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Rückgabewert (return) statt print() in testbaren Funktionen:
#     Funktionen mit return lassen sich sauber automatisiert testen (z. B. per
#     doctest) und flexibel in anderen Programmteilen weiterverwenden.
#
#  2. Randfälle immer mitdenken:
#     Gute Tests prüfen nicht nur Normalfälle, sondern gezielt Grenzfälle wie
#     n = 0 bei sum_up_to, leere Zeilen [] bei matrix_sum oder 0 bei get_sign.
#
#  3. Verschachtelte Bedingungen vs. flaches Early Return:
#     Führt eine äußere und innere if-Prüfung zum Erfolg ("Zugriff"), dient ein
#     gemeinsames "return 'Fehler'" am Ende als klarer Standard-Fallback.
#
# ══════════════════════════════════════════════════════════════════════════════
