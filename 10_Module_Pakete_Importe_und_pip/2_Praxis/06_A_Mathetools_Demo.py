"""Kapitel 10 – Praxisaufgabe 6: Anwendung des eigenen Moduls ``mathetools.py``.

>>> daten = berechne_beispiele()
>>> round(daten["kreis_flaeche"], 2)
78.54
>>> daten["rechteck_umfang"]
28.0
>>> daten["dreieck_flaeche"]
30.0
"""

import os
import sys

# 1. Eigenen Ordner in sys.path sichern, damit import mathetools von überall klappt
_ORDNER = os.path.dirname(os.path.abspath(__file__))
if _ORDNER not in sys.path:
    sys.path.insert(0, _ORDNER)

import mathetools


# 2. Alle sechs Geometrie-Funktionen aus mathetools auf Beispielmaße anwenden
def berechne_beispiele() -> dict[str, float]:
    """Nutzt alle sechs Funktionen aus ``mathetools`` fuer konkrete Beispielmasse."""
    return {
        "kreis_flaeche": mathetools.kreis_flaeche(5),
        "kreis_umfang": mathetools.kreis_umfang(5),
        "rechteck_flaeche": mathetools.rechteck_flaeche(6, 8),
        "rechteck_umfang": mathetools.rechteck_umfang(6, 8),
        "dreieck_flaeche": mathetools.dreieck_flaeche(5, 12, 13),
        "dreieck_umfang": mathetools.dreieck_umfang(5, 12, 13),
    }


if __name__ == "__main__":
    werte = berechne_beispiele()
    print("=== Demo mathetools.py ===")
    print(f"Kreis (r=5):         Flaeche = {werte['kreis_flaeche']:.2f}, Umfang = {werte['kreis_umfang']:.2f}")
    print(f"Rechteck (6x8):      Flaeche = {werte['rechteck_flaeche']:.2f}, Umfang = {werte['rechteck_umfang']:.2f}")
    print(f"Dreieck (5, 12, 13): Flaeche = {werte['dreieck_flaeche']:.2f}, Umfang = {werte['dreieck_umfang']:.2f}")
