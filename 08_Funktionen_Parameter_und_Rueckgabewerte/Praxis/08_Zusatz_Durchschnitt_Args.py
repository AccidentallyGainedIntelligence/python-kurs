"""
Kapitel 08 – Zusatzaufgabe 1: Durchschnitt beliebig vieler Zahlen (`*args`).

Aufgabenstellung:
Implementiere eine Funktion mit variabler Parameteranzahl, die beliebig viele
Zahlen entgegennimmt und deren arithmetischen Mittelwert berechnet.

# Praxisbeispiel:
# Berechnung der Durchschnittsnote oder der mittleren Antwortzeit (Latenz) beliebig
# vieler Server-Messungen über `*zahlen`.
"""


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


if __name__ == "__main__":
    print("Durchschnitt (12, 18, 30, 40):", durchschnitt(12, 18, 30, 40))
    print("Durchschnitt ohne Werte:", durchschnitt())
