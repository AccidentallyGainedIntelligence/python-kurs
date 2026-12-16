"""
Kapitel 08 – Theorie 02: Parameter, Argumente und Standardwerte (Default-Parameter).

Begriffe sauber getrennt:
- Parameter: Die Platzhalter-Namen in der Funktionsdefinition (z. B. `def echo(wort, zahl):`).
- Argumente: Die konkreten Werte beim Aufruf (z. B. `echo("Hallo", 5)`).
- Positionelle Argumente werden nach Reihenfolge zugeordnet; bezeichnete Argumente
  (Keyword Arguments, z. B. `zahl=3, wort="Python"`) direkt über den Parameternamen.
- Goldene Regel: Immer erst positionelle, danach bezeichnete Argumente übergeben;
  und in der Definition stehen Parameter mit Default-Wert immer ganz am Ende.

# Praxisbeispiel:
# Eine Preisberechnung mit optionalem Rabatt und optionaler Mehrwertsteuer, bei der
# Standardwerte greifen, wenn beim Aufruf nur der Grundpreis übergeben wird.
"""


def echo(wort: str, zahl: int) -> str:
    """Wiederholt ein Wort `zahl`-mal getrennt durch Leerzeichen.

    >>> echo("Python", 3)
    'Python Python Python'
    >>> echo(zahl=2, wort="Hallo")
    'Hallo Hallo'
    """
    return " ".join([wort] * zahl)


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


def berechne_endpreis(netto: float, mwst: float = 0.19, rabatt: float = 0.0) -> float:
    """Praxisbeispiel: Endpreis mit Standard-MwSt (19 %) und optionalem Rabatt.

    >>> berechne_endpreis(100)
    119.0
    >>> berechne_endpreis(100, rabatt=0.10)
    107.1
    """
    nach_rabatt = netto * (1.0 - rabatt)
    return round(nach_rabatt * (1.0 + mwst), 2)


if __name__ == "__main__":
    print(echo("Hallo", 3))
    print(echo(zahl=2, wort="Python"))
    print("addiere(2, 2):", addiere(2, 2))
    print("addiere(12, 13, d=5, c=3):", addiere(12, 13, d=5, c=3))
    print("Endpreis mit 10 % Rabatt:", berechne_endpreis(100, rabatt=0.10))
