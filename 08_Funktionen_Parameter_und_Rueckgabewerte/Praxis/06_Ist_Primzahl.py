"""
Kapitel 08 – Praxisaufgabe 6 (Variante): Primzahl-Pruefung mit Boolean-Rueckgabe.

Aufgabenstellung:
Implementiere eine Funktion, die fuer eine ganze Zahl bestimmt, ob es sich um
eine Primzahl handelt, und das Ergebnis als Wahrheitswert (`bool`) liefert.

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


# Praxisbeispiel: Grundlagen der asymmetrischen Verschluesselung (z. B. RSA),
# bei der grosse Primzahlen auf ihre Teilbarkeit geprueft werden.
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


if __name__ == "__main__":
    for testzahl in (0, 1, 2, 5, 9, 19, 21, 23):
        print(f"{testzahl:2d} -> Primzahl? {ist_primzahl(testzahl)}")
