"""Kapitel 08 – Praxisaufgabe 6 (Variante): Primzahl-Pruefung mit Boolean-Rueckgabe. (Slim)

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


def ist_primzahl(zahl: int) -> bool:
    """Prueft, ob `zahl` eine Primzahl ist (nur durch 1 und sich selbst teilbar)."""
    if zahl < 2:
        return False

    teiler = 2
    while teiler * teiler <= zahl:
        if zahl % teiler == 0:
            return False
        teiler += 1

    return True


if __name__ == "__main__":
    for testzahl in (0, 1, 2, 5, 9, 19, 21, 23):
        print(f"{testzahl:2d} -> Primzahl? {ist_primzahl(testzahl)}")
