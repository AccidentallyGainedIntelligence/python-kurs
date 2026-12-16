"""
Kapitel 08 – Praxisaufgabe 6: Primzahl-Prüfung (`bool`).

Aufgabenstellung:
Schreibe eine Funktion, die prüft, ob eine übergebene ganze Zahl eine Primzahl
ist, und entsprechend `True` oder `False` zurückgibt.

# Praxisbeispiel:
# Grundlage asymmetrischer Verschlüsselungsverfahren (z. B. RSA) und Hash-Tabellengrößen.
"""


def ist_primzahl(zahl: int) -> bool:
    """Prüft, ob `zahl` eine Primzahl ist (nur durch 1 und sich selbst teilbar).

    >>> ist_primzahl(1)
    False
    >>> ist_primzahl(2)
    True
    >>> ist_primzahl(23)
    True
    >>> ist_primzahl(25)
    False
    """
    if zahl < 2:
        return False
    # Es genügt, Teiler bis zur Quadratwurzel von `zahl` zu prüfen.
    grenze = int(zahl ** 0.5) + 1
    for teiler in range(2, grenze):
        if zahl % teiler == 0:
            return False
    return True


if __name__ == "__main__":
    for testwert in (0, 1, 2, 11, 15, 23, 25):
        print(f"{testwert:2d} -> Primzahl: {ist_primzahl(testwert)}")
