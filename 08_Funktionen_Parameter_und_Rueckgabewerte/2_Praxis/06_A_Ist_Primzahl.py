"""Kapitel 08 – Praxisaufgabe 6 (Variante): Primzahl-Pruefung mit Boolean-Rueckgabe.

>>> ist_primzahl(2)
True
>>> ist_primzahl(19)
True
>>> ist_primzahl(1)
False
>>> ist_primzahl(21)
False
>>> ist_primzahl(-5)
False
"""


# 1. Primzahlprüfung per while-Schleife bis zur Quadratwurzel
def ist_primzahl(zahl: int) -> bool:
    """Prueft, ob `zahl` eine Primzahl ist (nur durch 1 und sich selbst teilbar)."""
    if zahl < 2:
        return False

    # Es reicht, Teiler bis zur Quadratwurzel von `zahl` zu pruefen
    teiler = 2
    while teiler * teiler <= zahl:
        if zahl % teiler == 0:
            return False
        teiler += 1

    return True


# 2. Demo-Prüfung mehrerer Testzahlen
if __name__ == "__main__":
    for testzahl in (0, 1, 2, 5, 9, 19, 21, 23):
        print(f"{testzahl:2d} -> Primzahl? {ist_primzahl(testzahl)}")
