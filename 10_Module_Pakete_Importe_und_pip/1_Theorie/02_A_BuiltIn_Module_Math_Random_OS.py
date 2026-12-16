"""Kapitel 10 – Theorie 2: Wichtige Built-in-Module (math, random, os, datetime).

>>> math_grundfunktionen(25, 3, 2)
{'wurzel': 5.0, 'potenz': 9.0, 'pi_gerundet': 3.1416}
>>> deterministische_zufallswahl(["A", "B", "C"], seed=42)
'C'
>>> zerlege_dateiname("auswertung_2026.pdf")
('auswertung_2026', '.pdf')
"""

import datetime
import math
import os
import random


# 1. Mathematische Grundfunktionen aus math
def math_grundfunktionen(wert: float, basis: float, exponent: float) -> dict[str, float]:
    """Demonstriert typische Funktionen und Konstanten aus dem ``math``-Modul."""
    return {
        "wurzel": math.sqrt(wert),
        "potenz": math.pow(basis, exponent),
        "pi_gerundet": round(math.pi, 4),
    }


# 2. Reproduzierbare Zufallswahl mit lokalem random.Random(seed)
def deterministische_zufallswahl(elemente: list[str], seed: int | None = None) -> str:
    """Waehlt ein Element aus einer Liste mit ``random.Random``."""
    zufall = random.Random(seed)
    return zufall.choice(elemente)


# 3. Dateinamen und Endung mit os.path trennen
def zerlege_dateiname(pfad: str) -> tuple[str, str]:
    """Trennt mit ``os.path.splitext`` den Dateinamen von seiner Dateiendung."""
    basisname = os.path.basename(pfad)
    return os.path.splitext(basisname)


if __name__ == "__main__":
    print("math:", math_grundfunktionen(25, 3, 2))
    print("random (seed=42):", deterministische_zufallswahl(["A", "B", "C"], seed=42))
    print("os.path.splitext:", zerlege_dateiname("auswertung_2026.pdf"))
    print("datetime.date.today():", datetime.date.today().isoformat())
