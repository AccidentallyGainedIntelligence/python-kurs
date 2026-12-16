"""Kapitel 10 – Theorie 1: Module, Pakete, Importvarianten und Suchpfade.

>>> importvarianten_demo(25)
{'wurzel_komplett': 5.0, 'wurzel_alias': 5.0, 'wurzel_direkt': 5.0}
>>> hat_sys_path_eintraege()
True
"""

# 1. Drei Importvarianten am Beispiel des Built-in-Moduls math
import math
import math as mathe
import sys
from math import sqrt


# 2. Alle drei Varianten liefern dasselbe Ergebnis (from ... import * vermeiden)
def importvarianten_demo(zahl: float) -> dict[str, float]:
    """Zeigt die drei wichtigsten Importvarianten anhand von ``math.sqrt``."""
    return {
        "wurzel_komplett": math.sqrt(zahl),
        "wurzel_alias": mathe.sqrt(zahl),
        "wurzel_direkt": sqrt(zahl),
    }


# 3. Suchpfade in sys.path prüfen
def hat_sys_path_eintraege() -> bool:
    """Prueft, ob Python Suchpfade in ``sys.path`` kennt."""
    return isinstance(sys.path, list) and len(sys.path) > 0


if __name__ == "__main__":
    print("Importvarianten fuer 25:", importvarianten_demo(25))
    print("Anzahl Suchpfade in sys.path:", len(sys.path))
    print("Erste 5 Namen in dir(math):", dir(math)[:5])
