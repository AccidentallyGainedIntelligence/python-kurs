"""Kapitel 10 – Praxisaufgabe 3: ``pip``-Installation und Versionstest.

>>> ergebnis = pruefe_datenpakete()
>>> set(ergebnis.keys()) == {"numpy", "matplotlib", "pandas"}
True
"""

import importlib

ZIEL_PAKETE = ("numpy", "matplotlib", "pandas")


# 1. Alle drei Pakete dynamisch importieren und ihre __version__ auslesen
def pruefe_datenpakete() -> dict[str, str]:
    """Prueft die drei Pakete und liefert die installierte Version oder einen Hinweis."""
    versionen: dict[str, str] = {}
    for paket in ZIEL_PAKETE:
        try:
            modul = importlib.import_module(paket)
            versionen[paket] = getattr(modul, "__version__", "installiert (ohne __version__)")
        except ModuleNotFoundError:
            versionen[paket] = "NICHT INSTALLIERT (Installation: python3 -m pip install " + paket + ")"
    return versionen


# 2. Versionen im Terminal ausgeben
if __name__ == "__main__":
    print("=== Versionstest fuer numpy, matplotlib und pandas ===")
    for name, status in pruefe_datenpakete().items():
        print(f"  {name}: {status}")
