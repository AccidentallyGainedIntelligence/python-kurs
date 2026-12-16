"""Kapitel 08 – Praxisaufgabe 4 (Variante): Sternmuster nach Zeilenanzahl. (Slim)

>>> sternmuster(3)
*
**
***
"""


def sternmuster(anzahl_zeilen: int) -> None:
    """Gibt `anzahl_zeilen` Zeilen mit jeweils 1 bis `anzahl_zeilen` Sternen aus."""
    for zeile in range(1, anzahl_zeilen + 1):
        print("*" * zeile)


if __name__ == "__main__":
    sternmuster(3)
