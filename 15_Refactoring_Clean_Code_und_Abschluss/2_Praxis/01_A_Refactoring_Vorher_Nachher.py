"""Kapitel 15 · Praxis 1 (A) – Vorher/Nachher-Refactoring mit Verhaltenstest.

>>> alt_auswerten(["12.5", "abc", "-3", "7.5"])
(2, 10.0)
>>> neu_auswerten(["12.5", "abc", "-3", "7.5"])
(2, 10.0)
>>> verhalten_identisch(["10", "x", "20", "0", "-5", "30"])
True
"""


def alt_auswerten(rohdaten: list[str]) -> tuple[int, float]:
    """Unaufgeraeumte Ausgangsversion (alles in einer Schleife)."""
    s = 0.0
    c = 0
    for x in rohdaten:
        try:
            v = float(x)
            if v > 0:
                s = s + v
                c = c + 1
        except ValueError:
            pass
    if c == 0:
        return (0, 0.0)
    return (c, round(s / c, 2))


def parse_positive_zahlen(rohdaten: list[str]) -> list[float]:
    """Filtert gueltige positive Kommazahlen robust per try/except."""
    gueltig: list[float] = []
    for eintrag in rohdaten:
        try:
            wert = float(eintrag)
        except ValueError:
            continue
        if wert > 0:
            gueltig.append(wert)
    return gueltig


def neu_auswerten(rohdaten: list[str]) -> tuple[int, float]:
    """Refaktorierte Version: klare Hilfsfunktion, PEP-8, sprechende Namen."""
    werte = parse_positive_zahlen(rohdaten)
    if not werte:
        return (0, 0.0)
    return (len(werte), round(sum(werte) / len(werte), 2))


def verhalten_identisch(rohdaten: list[str]) -> bool:
    """Prueft, ob Vorher- und Nachher-Version exakt dasselbe liefern."""
    return alt_auswerten(rohdaten) == neu_auswerten(rohdaten)


if __name__ == "__main__":
    probe = ["19.90", "fehler", "-2.5", "10.10", "0"]
    print("Vorher :", alt_auswerten(probe))
    print("Nachher:", neu_auswerten(probe))
    print("Identisch:", verhalten_identisch(probe))
