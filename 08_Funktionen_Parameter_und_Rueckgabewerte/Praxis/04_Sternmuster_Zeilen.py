"""
Kapitel 08 – Praxisaufgabe 4 (Variante): Sternmuster nach Zeilenanzahl.

Aufgabenstellung:
Implementiere eine Funktion mit dem Parameter `anzahl_zeilen`, die zeilenweise
eine wachsende Anzahl von Sternen (`*`) auf der Konsole ausgibt – von einem
Stern in Zeile 1 bis zu `anzahl_zeilen` Sternen in der untersten Zeile.

>>> sternmuster(3)
*
**
***
"""


# Praxisbeispiel: Konsolen-Fortschrittsbalken oder einfache ASCII-Balkendiagramme,
# bei denen die Laenge jeder Zeile direkt von einer Zahl abhaengt.
def sternmuster(anzahl_zeilen: int) -> None:
    """Gibt `anzahl_zeilen` Zeilen mit jeweils 1 bis `anzahl_zeilen` Sternen aus."""
    for zeile in range(1, anzahl_zeilen + 1):
        print("*" * zeile)


if __name__ == "__main__":
    sternmuster(3)
