"""Kapitel 09 – Sammeldatei `00_Alle_Aufgaben.py` (alle 6 Hauptaufgaben inkl. globalem `count`).

Bündelt alle sechs Hauptaufgaben zum Thema Namensräume, LEGB-Regel und Rekursion
in einer ausführbaren Datei, inklusive globalem Aufrufzähler `count = 0` über den
Dekorator `@zaehle_aufruf`.

Hinweis:
Jede Einzelaufgabe sowie das Zusatzprojekt `07_Zusatz_Vier_Gewinnt.py` liegen
zusätzlich als eigene, sauber kommentierte Einzeldatei im selben Ordner.

Beispiele (automatisch prüfbar per Doctest):
>>> ergebnis = starte_alle_aufgaben(mit_ausgabe=False)
>>> ergebnis["aufgabe_2_endstand"]
32
>>> ergebnis["aufgabe_3_summe"]
404
>>> ergebnis["aufgabe_5_fibonacci_bis_34"]
[0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
>>> len(ergebnis["aufgabe_6_permut_xyz"])
6
>>> ergebnis["count"] > 0
True
"""

from functools import wraps

# Aufgabe 1: Globaler Aufrufzähler im obersten Namensraum
count = 0

# Aufgabe 2: Globale Zielvariable & Beispiel-Zahlenliste
globale_Variable = 0
zahlen = [3, 7, 4, 12, 6]

# Aufgabe 3: Beispiel-Zahlenliste
mehr_zahlen = [11, 84, 42, 37, 65, 28, 91, 54, 120, 19, 76, 63]


def zaehle_aufruf(func):
    """Dekorator (Aufgabe 1 Zusatz): zählt jeden Aufruf einer selbst definierten Funktion."""

    @wraps(func)
    def huellfunktion(*args, **kwargs):
        global count
        count += 1
        return func(*args, **kwargs)

    return huellfunktion


@zaehle_aufruf
def erhoehe_wert(wert: int) -> int:
    """Aufgabe 2: Addiert `wert` zur globalen Variable `globale_Variable`."""
    global globale_Variable
    globale_Variable += wert
    return globale_Variable


@zaehle_aufruf
def summiere_gerade_zahlen(liste: list[int]) -> int:
    """Aufgabe 3: Berechnet die Summe aller geraden Zahlen in `liste`."""
    return sum(z for z in liste if z % 2 == 0)


@zaehle_aufruf
def gruss() -> str:
    """Aufgabe 4: Globale Gruß-Funktion."""
    return "Hallo aus dem GLOBALEN Namensraum!"


@zaehle_aufruf
def outer_gruss() -> str:
    """Aufgabe 4: Überschreibt `gruss()` lokal innerhalb von `outer_gruss()`."""

    @zaehle_aufruf
    def gruss() -> str:
        return "Hallo aus dem LOKALEN Namensraum von outer_gruss()!"

    return gruss()


@zaehle_aufruf
def fibonacci_bis_n(n: int, a: int = 0, b: int = 1) -> list[int]:
    """Aufgabe 5: Rekursive Fibonacci-Zahlen bis maximal `n`."""
    if a > n:
        return []
    return [a] + fibonacci_bis_n(n, b, a + b)


@zaehle_aufruf
def permutationen(text: str) -> list[str]:
    """Aufgabe 6: Rekursive Permutationen aller Zeichen in `text`."""
    if len(text) <= 1:
        return [text]
    ergebnis: list[str] = []
    for idx, ch in enumerate(text):
        rest = text[:idx] + text[idx + 1 :]
        for p in permutationen(rest):
            ergebnis.append(ch + p)
    return ergebnis


def starte_alle_aufgaben(mit_ausgabe: bool = True) -> dict:
    """Führt alle sechs Hauptaufgaben geordnet aus und gibt am Ende `count` aus."""
    global count, globale_Variable
    count = 0
    globale_Variable = 0

    if mit_ausgabe:
        print("=== Aufgabe 2: erhoehe_wert ===")
    for z in zahlen:
        stand = erhoehe_wert(z)
        if mit_ausgabe:
            print(f"  +{z} -> globale_Variable = {stand}")

    summe_gerade = summiere_gerade_zahlen(mehr_zahlen)
    gruss_global = gruss()
    gruss_lokal = outer_gruss()
    fib_34 = fibonacci_bis_n(34)
    perm_xyz = permutationen("xyz")

    if mit_ausgabe:
        print("\n=== Aufgabe 3: summiere_gerade_zahlen ===")
        print("  Summe gerader Zahlen:", summe_gerade)
        print("\n=== Aufgabe 4: gruss() vs. outer_gruss() ===")
        print("  Global:", gruss_global)
        print("  Lokal: ", gruss_lokal)
        print("\n=== Aufgabe 5: Rekursive Fibonacci-Folge bis 34 ===")
        print(" ", fib_34)
        print("\n=== Aufgabe 6: Rekursive Permutationen von 'xyz' ===")
        print(" ", perm_xyz)
        print("\n=== Aufgabe 1: Gesamtzähler aller Funktionsaufrufe ===")
        print("  count =", count)

    return {
        "aufgabe_2_endstand": globale_Variable,
        "aufgabe_3_summe": summe_gerade,
        "aufgabe_4_global": gruss_global,
        "aufgabe_4_lokal": gruss_lokal,
        "aufgabe_5_fibonacci_bis_34": fib_34,
        "aufgabe_6_permut_xyz": perm_xyz,
        "count": count,
    }


if __name__ == "__main__":
    import doctest

    doctest.testmod(verbose=False)
    starte_alle_aufgaben(mit_ausgabe=True)
