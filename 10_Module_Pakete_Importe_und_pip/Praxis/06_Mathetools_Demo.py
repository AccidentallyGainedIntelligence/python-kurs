"""Kapitel 10 – Praxisaufgabe 6: Anwendung des eigenen Moduls ``mathetools.py``.

Aufgabenstellung:
Lege ein eigenes lokales Modul ``mathetools.py`` mit Funktionen für Fläche und
Umfang von Kreis, Rechteck und Dreieck an. Importiere dieses Modul im
Hauptprogramm (``00_Alle_Aufgaben.py``) und teste alle Berechnungen an
konkreten Beispielmaßen.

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

# Sicherstellen, dass mathetools.py im selben Ordner auch bei Aufruf aus einem
# anderen Arbeitsverzeichnis (z. B. python3 -m doctest ...) sauber gefunden wird.
_ORDNER = os.path.dirname(os.path.abspath(__file__))
if _ORDNER not in sys.path:
    sys.path.insert(0, _ORDNER)

import mathetools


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
