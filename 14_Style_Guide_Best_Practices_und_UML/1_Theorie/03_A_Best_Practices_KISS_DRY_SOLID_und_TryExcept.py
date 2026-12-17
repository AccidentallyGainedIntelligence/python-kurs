"""Kapitel 14 · Theorie 3 (A) – Best Practices: KISS, DRY, SOLID & try/except.

Leitprinzipien für wartbaren Code ("Code is Communication"):
- KISS (Keep It Simple, Stupid): einfach und direkt lösen.
- DRY (Don't Repeat Yourself): Logik bündeln statt kopieren.
- YAGNI (You Ain't Gonna Need It): nur bauen, was heute gebraucht wird.
- Docstrings (für help()), Typannotationen und gezieltes try/except.
- SOLID im Überblick (Single Responsibility, Open/Closed, Liskov Substitution,
  Interface Segregation, Dependency Inversion).

>>> berechne_umsatz(4, 19.99)
79.96
>>> filtere_positive_werte([-5, 0, 12, 7, -1])
[12, 7]
>>> sichere_ganzzahl(" 42 ")
42
>>> sichere_ganzzahl("abc", standard=-1)
-1
"""


def berechne_umsatz(anzahl: int, stueckpreis: float) -> float:
    """Berechnet den Gesamtumsatz (DRY + Single Responsibility)."""
    if anzahl < 0 or stueckpreis < 0:
        raise ValueError("Anzahl und Stückpreis dürfen nicht negativ sein.")
    return round(anzahl * stueckpreis, 2)


def filtere_positive_werte(werte: list[int]) -> list[int]:
    """Gibt alle positiven Zahlen zurück (KISS ohne unnötige Komplexität)."""
    return [wert for wert in werte if wert > 0]


def sichere_ganzzahl(eingabe: str, standard: int = 0) -> int:
    """Wandelt Text robust per try/except ValueError in eine Ganzzahl um."""
    try:
        return int(eingabe.strip())
    except ValueError:
        return standard


if __name__ == "__main__":
    print("Umsatz (4 x 19,99 €):", berechne_umsatz(4, 19.99))
    print("Positive Werte:", filtere_positive_werte([-10, 0, 15, 25]))
    print("Gültige Eingabe:", sichere_ganzzahl("250"))
    print("Ungültige Eingabe:", sichere_ganzzahl("unbekannt", standard=0))
