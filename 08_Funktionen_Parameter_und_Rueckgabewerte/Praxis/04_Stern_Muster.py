"""
Kapitel 08 – Praxisaufgabe 4: Sternmuster mit Parameter `anzahl_zeilen`.

Aufgabenstellung:
Definiere eine Funktion mit dem Übergabeparameter `anzahl_zeilen`, die eine
Stufenfigur aus Sternzeichen (`*`) auf der Konsole ausgibt: beginnend mit einem
Stern in der ersten Zeile bis hin zu `anzahl_zeilen` Sternen in der letzten Zeile.

# Praxisbeispiel:
# Dynamische Fortschritts- oder Balkenanzeigen im Terminal, deren Höhe über einen Parameter
# gesteuert wird.
"""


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


if __name__ == "__main__":
    stern_muster(5)
