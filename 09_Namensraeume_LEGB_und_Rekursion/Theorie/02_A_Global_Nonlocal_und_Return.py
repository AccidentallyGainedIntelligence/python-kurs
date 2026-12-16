"""Kapitel 09 – Theorie 2: global, nonlocal und die bessere Alternative return.

>>> zaehler_demo_global()
11
>>> zaehler_demo_nonlocal()
2
>>> erhoehe_sauber_mit_return(10, 5)
15
"""

globaler_zaehler = 10


# 1. Globale Variable ausdrücklich mit `global` ändern (nur als Demo)
def zaehler_demo_global() -> int:
    """Ändert die globale Variable ausdrücklich per `global` (nur als Demo)."""
    global globaler_zaehler
    globaler_zaehler += 1
    return globaler_zaehler


# 2. Variable der umschließenden Funktion mit `nonlocal` ändern
def zaehler_demo_nonlocal() -> int:
    """Ändert eine Variable aus der umschließenden Funktion mit `nonlocal`."""
    schritte = 0

    def eins_weiter() -> None:
        nonlocal schritte
        schritte += 1

    eins_weiter()
    eins_weiter()
    return schritte


# 3. Empfohlene Praxis-Lösung: Wert per Parameter rein, neues Ergebnis per return raus
def erhoehe_sauber_mit_return(aktueller_wert: int, plus: int) -> int:
    """Empfohlene Lösung ohne `global`: alten Wert rein, neuen Wert per `return` raus."""
    return aktueller_wert + plus


# 4. Doctest und Demo-Ausgabe im Terminal
if __name__ == "__main__":
    import doctest

    print("=== Theorie 2: global, nonlocal und return ===")
    doctest.testmod(verbose=False)
    punkte = 10
    punkte = erhoehe_sauber_mit_return(punkte, 5)
    print("Sauber mit return aktualisiert:", punkte)
    print("Nonlocal-Demo:", zaehler_demo_nonlocal())
