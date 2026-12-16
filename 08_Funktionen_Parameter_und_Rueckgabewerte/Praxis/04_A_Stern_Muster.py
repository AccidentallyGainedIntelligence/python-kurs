"""Kapitel 08 – Praxisaufgabe 4: Sternmuster mit Parameter `anzahl_zeilen`."""


# 1. Wachsendes Stern-Dreieck Zeile für Zeile ausgeben
def stern_muster(anzahl_zeilen: int) -> None:
    """Gibt ein wachsendes Stern-Dreieck mit `anzahl_zeilen` Zeilen aus.

    >>> stern_muster(5)
    *
    **
    ***
    ****
    *****
    """
    for zeile in range(1, anzahl_zeilen + 1):
        print("*" * zeile)


# 2. Demo-Aufruf mit 5 Zeilen
if __name__ == "__main__":
    stern_muster(5)
