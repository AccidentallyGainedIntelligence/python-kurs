"""Kapitel 14 · Theorie 1 (A) – PEP 8 Grundlagen und Code-Formatierung.

Regeln im Überblick:
- Einrückung mit 4 Leerzeichen (keine Tabs).
- Maximale Zeilenlänge 79 Zeichen; lange Ausdrücke in Klammern umbrechen.
- 2 Leerzeilen um Top-Level-Funktionen/-Klassen, 1 zwischen Methoden.
- Leerzeichen um Operatoren (x = 1), nach Kommas (f(a, b)),
  aber keine Leerzeichen bei Standardparametern (def f(x=1):).
- Werkzeuge: flake8 (Linter) und autopep8 (Auto-Formatter).

>>> pruefe_pep8_zeilen(["def demo(x=1):", "    return x + 1"])["ist_sauber"]
True
>>> pruefe_pep8_zeilen(["\\treturn 1"])["tab_zeilen"]
[1]
>>> pruefe_pep8_zeilen(["x = " + "a" * 80])["zu_lang"]
[1]
>>> pruefe_pep8_zeilen(["ergebnis = f( 1 , 2)"])["leerzeichen_fehler"]
[1]
"""


def pruefe_pep8_zeilen(
    zeilen: list[str],
    max_laenge: int = 79,
) -> dict[str, object]:
    """Prüft Codezeilen auf Tabs, Überlänge und typische Leerzeichenfehler."""
    tab_zeilen: list[int] = []
    zu_lang: list[int] = []
    leerzeichen_fehler: list[int] = []

    for zeilen_nr, zeile in enumerate(zeilen, start=1):
        # Regel 1: Einrückung nur mit 4 Leerzeichen, keine Tabs
        if "\t" in zeile:
            tab_zeilen.append(zeilen_nr)
        # Regel 2: Zeilenlänge standardmäßig auf 79 Zeichen begrenzen
        if len(zeile) > max_laenge:
            zu_lang.append(zeilen_nr)
        # Regel 3: Kein Leerzeichen direkt nach "(" oder vor ","
        if "( " in zeile or " ," in zeile:
            leerzeichen_fehler.append(zeilen_nr)

    ist_sauber = not (tab_zeilen or zu_lang or leerzeichen_fehler)
    return {
        "ist_sauber": ist_sauber,
        "tab_zeilen": tab_zeilen,
        "zu_lang": zu_lang,
        "leerzeichen_fehler": leerzeichen_fehler,
    }


def berechne_jahres_summe(q1: int, q2: int, q3: int, q4: int) -> int:
    """Zeigt einen PEP-8-konformen Zeilenumbruch in Klammern vor Operatoren."""
    return (
        q1
        + q2
        + q3
        + q4
    )


if __name__ == "__main__":
    beispiel_code = [
        "def gruss(name='Welt'):",
        "    return f'Hallo {name}'",
        "\tprint( 1 , 2)",
    ]
    print("PEP-8-Prüfung:", pruefe_pep8_zeilen(beispiel_code))
    print("Jahressumme:", berechne_jahres_summe(120, 150, 180, 210))
