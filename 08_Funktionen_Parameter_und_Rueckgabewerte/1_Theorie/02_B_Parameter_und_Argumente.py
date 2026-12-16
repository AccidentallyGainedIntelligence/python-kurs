"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 08 · THEORIE 2
  Parameter, Argumente und Standardwerte (Default-Parameter)
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Parameter (in der Definition) und Argumente (beim Aufruf) klar unterscheiden.
  2. Positionelle Argumente und bezeichnete Argumente (Keyword Arguments) sicher
     kombinieren.
  3. Optionale Standardwerte (Default-Parameter) an einem echten Preisrechner
     mit Mehrwertsteuer und Rabatt anwenden.

Stell dir vor, wir schreiben einen Preisrechner für einen Online-Shop. Meistens
gilt der normale Mehrwertsteuersatz von 19 % und es gibt keinen Rabatt. Mit
Default-Parametern übergeben wir im Normalfall nur den Nettopreis – und greifen
nur bei Ausnahmen gezielt per Namen ein:

  Definition (Parameter):   def berechne_endpreis(netto, mwst=0.19, rabatt=0.0)
                                                   ▲        ▲          ▲
  Aufruf (Argumente):           berechne_endpreis(100, rabatt=0.10)
                                                   │     └─ gezielt per Namen
                                                   └─ per Position (1. Stelle)

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  Parameter  │ Der Platzhalter-Name in der Funktionsdefinition (`def echo(wort):`),
             │ der festlegt, welche Eingaben die Funktion erwartet.

  Argument   │ Der konkrete Wert, den wir beim Aufruf in die Funktion geben,
             │ zum Beispiel `"Python"` oder `100`.

  Keyword-   │ Ein bezeichnetes Argument mit `name=wert` beim Aufruf – dadurch
  Argument   │ wird die Reihenfolge frei wählbar und der Aufruf besser lesbar.

  Default-   │ Ein Parameter mit vorgegebenem Standardwert (z. B. `mwst=0.19`),
  Parameter  │ der automatisch greift, wenn wir beim Aufruf nichts angeben.

  .join()    │ Eine String-Methode, die alle Elemente einer Textliste mit einem
             │ Trennzeichen (hier ein Leerzeichen `" "`) zu einem Text verbindet.

  round()    │ Eingebaute Funktion zum Runden von Kommazahlen auf eine feste
             │ Anzahl Nachkommastellen, z. B. `round(wert, 2)` für Centbeträge.
"""


# ──────────────────────────────────────────────────────────────────────────────
#  1 · POSITIONELLE UND BEZEICHNETE ARGUMENTE
# ──────────────────────────────────────────────────────────────────────────────
#  Bei unserer ersten Funktion `echo` sind beide Parameter Pflicht. Wir sehen
#  direkt, dass wir Werte entweder über ihre Position (links nach rechts) oder
#  über ihren Namen (`zahl=2, wort="Hallo"`) übergeben können.

def echo(wort: str, zahl: int) -> str:
    """Wiederholt ein Wort `zahl`-mal getrennt durch Leerzeichen.

    >>> echo("Python", 3)
    'Python Python Python'
    >>> echo(zahl=2, wort="Hallo")
    'Hallo Hallo'
    """
    return " ".join([wort] * zahl)


# ──────────────────────────────────────────────────────────────────────────────
#  2 · OPTIONALE STANDARDWERTE (DEFAULT-PARAMETER)
# ──────────────────────────────────────────────────────────────────────────────
#  Jetzt machen wir unsere Funktionssignatur flexibler: `a` und `b` bleiben
#  Pflichtparameter, während `c` und `d` den Standardwert `0` erhalten.
#  Goldene Regel: Parameter mit Default-Wert stehen in der Definition immer
#  ganz rechts – niemals vor einem Pflichtparameter!

def addiere(a: float, b: float, c: float = 0, d: float = 0) -> float:
    """Addiert 2 bis 4 Zahlen; `c` und `d` sind optionale Default-Parameter (Standard 0).

    >>> addiere(2, 2)
    4
    >>> addiere(2, 2, 2)
    6
    >>> addiere(12, 13, d=5, c=3)
    33
    """
    return a + b + c + d


# ──────────────────────────────────────────────────────────────────────────────
#  3 · PRAXISBEISPIEL: ENDPREIS MIT STANDARD-MWST UND OPTIONALEM RABATT
# ──────────────────────────────────────────────────────────────────────────────
#  In echten Anwendungen sparen Default-Parameter enorm viel Tipparbeit.
#  Wer nur `berechne_endpreis(100)` aufruft, bekommt automatisch 19 % MwSt und
#  0 % Rabatt. Wer nur den Rabatt ändern will, überspringt `mwst` bequem per
#  Keyword-Argument `rabatt=0.10`:
#
#    Netto 100.0 ──(-10 % Rabatt)──▶ 90.0 ──(+19 % MwSt)──▶ 107.1

def berechne_endpreis(netto: float, mwst: float = 0.19, rabatt: float = 0.0) -> float:
    """Praxisbeispiel: Endpreis mit Standard-MwSt (19 %) und optionalem Rabatt.

    >>> berechne_endpreis(100)
    119.0
    >>> berechne_endpreis(100, rabatt=0.10)
    107.1
    """
    nach_rabatt = netto * (1.0 - rabatt)
    return round(nach_rabatt * (1.0 + mwst), 2)


# ──────────────────────────────────────────────────────────────────────────────
#  4 · LIVE-TEST ALLER AUFRUFVARIANTEN IM TERMINAL
# ──────────────────────────────────────────────────────────────────────────────
#  Hier rufen wir jede Funktion sowohl positionell als auch mit benannten
#  Argumenten auf, damit das Zusammenspiel direkt sichtbar wird.

if __name__ == "__main__":
    print(echo("Hallo", 3))
    print(echo(zahl=2, wort="Python"))
    print("addiere(2, 2):", addiere(2, 2))
    print("addiere(12, 13, d=5, c=3):", addiere(12, 13, d=5, c=3))
    print("Endpreis mit 10 % Rabatt:", berechne_endpreis(100, rabatt=0.10))


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Parameter vs. Argument:
#     Parameter sind die formalen Platzhalter im Funktionskopf (`def f(x):`).
#     Argumente sind die konkreten Übergabewerte beim Funktionsaufruf (`f(42)`).
#
#  2. Reihenfolgeregel beim Aufruf:
#     Positionelle Argumente stehen immer vor bezeichneten Argumenten (Keyword
#     Arguments). Nach einem `name=wert`-Argument darf kein positionelles folgen.
#
#  3. Reihenfolgeregel in der Definition:
#     Pflichtparameter stehen immer links, optionale Default-Parameter mit
#     Standardwert (`param=wert`) stehen immer rechts am Ende der Parameterliste.
#
# ══════════════════════════════════════════════════════════════════════════════
