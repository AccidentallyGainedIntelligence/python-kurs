"""Kapitel 08 – Praxisaufgabe 3: Funktion `anzahl_vokale` (Zeichenhäufigkeit zählen)."""


# 1. Vokale unabhängig von Groß- und Kleinschreibung in einem Dictionary zählen
def anzahl_vokale(satz: str) -> dict[str, int]:
    """Zählt die Vokale a, e, i, o, u unabhängig von Groß- und Kleinschreibung.

    >>> anzahl_vokale("Programmieren macht richtig Freude!")
    {'a': 2, 'e': 4, 'i': 3, 'o': 1, 'u': 1}
    >>> anzahl_vokale("AEIOU aeiou")
    {'a': 2, 'e': 2, 'i': 2, 'o': 2, 'u': 2}
    """
    ergebnis = {"a": 0, "e": 0, "i": 0, "o": 0, "u": 0}
    for zeichen in satz.lower():
        if zeichen in ergebnis:
            ergebnis[zeichen] += 1
    return ergebnis


# 2. Demo-Aufruf im Terminal
if __name__ == "__main__":
    print(anzahl_vokale("Programmieren macht richtig Freude!"))
