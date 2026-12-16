"""Kapitel 08 – Zusatzaufgabe 1: Durchschnitt beliebig vieler Zahlen (`*args`)."""


# 1. Arithmetischer Mittelwert für beliebig viele Werte (*zahlen)
def durchschnitt(*zahlen: float) -> float:
    """Berechnet den arithmetischen Mittelwert beliebig vieler Zahlen (0.0 ohne Eingabe).

    >>> durchschnitt(12, 18, 30)
    20.0
    >>> durchschnitt(4.5, 5.5)
    5.0
    >>> durchschnitt()
    0.0
    """
    if not zahlen:
        return 0.0
    return sum(zahlen) / len(zahlen)


# 2. Demo-Aufrufe mit Werten und ohne Werte
if __name__ == "__main__":
    print("Durchschnitt (12, 18, 30, 40):", durchschnitt(12, 18, 30, 40))
    print("Durchschnitt ohne Werte:", durchschnitt())
