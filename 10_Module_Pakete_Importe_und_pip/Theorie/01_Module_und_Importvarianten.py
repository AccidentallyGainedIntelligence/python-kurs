"""Kapitel 10 – Theorie 1: Module, Pakete, Importvarianten und Suchpfade.

Was ist ein Modul?
- Jede Python-Datei (``.py``) mit Funktionen, Klassen oder Konstanten ist ein Modul.
- Ein Paket (Package) ist ein Ordner mit mehreren zusammengehoerigen Modulen
  (haeufig mit einer ``__init__.py``).
- Vorteile: Wiederverwendbarkeit, Uebersichtlichkeit, klare Struktur und
  getrennte Namensraeume.

>>> importvarianten_demo(25)
{'wurzel_komplett': 5.0, 'wurzel_alias': 5.0, 'wurzel_direkt': 5.0}
>>> hat_sys_path_eintraege()
True
"""

import math
import math as mathe
import sys
from math import sqrt


def importvarianten_demo(zahl: float) -> dict[str, float]:
    """Zeigt die drei wichtigsten Importvarianten anhand von ``math.sqrt``.

    1. ``import math`` -> Zugriff ueber ``math.sqrt(zahl)`` (klarer Namensraum).
    2. ``import math as mathe`` -> kuerzerer Alias fuer haeufige Nutzung.
    3. ``from math import sqrt`` -> direkter Import einzelner Namen.
    Hinweis: ``from math import *`` sollte vermieden werden, weil es den
    lokalen Namensraum unuebersichtlich macht und bestehende Namen ueberschreibt.
    """
    return {
        "wurzel_komplett": math.sqrt(zahl),
        "wurzel_alias": mathe.sqrt(zahl),
        "wurzel_direkt": sqrt(zahl),
    }


def hat_sys_path_eintraege() -> bool:
    """Prueft, ob Python Suchpfade in ``sys.path`` kennt.

    Beim ``import`` durchsucht Python der Reihe nach:
    1. Das aktuelle Arbeitsverzeichnis bzw. den Skriptordner,
    2. die Standardbibliothek (Built-in-Module),
    3. installierte Drittanbieter-Pakete (``site-packages``).
    """
    return isinstance(sys.path, list) and len(sys.path) > 0


if __name__ == "__main__":
    print("Importvarianten fuer 25:", importvarianten_demo(25))
    print("Anzahl Suchpfade in sys.path:", len(sys.path))
    print("Erste 5 Namen in dir(math):", dir(math)[:5])
