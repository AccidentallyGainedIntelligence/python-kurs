"""
Kapitel 08 – Praxisaufgabe 3: Funktion `anzahl_vokale`.

Aufgabenstellung:
Schreibe eine Funktion `anzahl_vokale`, die einen Text entgegennimmt und
ermittelt, wie oft jeder der fünf Vokale (`a`, `e`, `i`, `o`, `u`) darin
vorkommt. Groß- und Kleinschreibung spielen keine Rolle; das Ergebnis wird als
Dictionary mit den Vokalen als Schlüsseln und ihren Zählwerten zurückgegeben.

# Praxisbeispiel:
# Einfache Zeichen- und Textanalyse (z. B. Häufigkeitsverteilung von Buchstaben in einer
# Eingabe oder einem Textkorpus).
"""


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


if __name__ == "__main__":
    print(anzahl_vokale("Programmieren macht richtig Freude!"))
