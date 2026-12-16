"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 10 · THEORIE 1
  Module, Pakete, die drei Importvarianten und Suchpfade (`sys.path`)
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Verstehen, was ein Modul (`.py`-Datei) und ein Paket (Ordner mit Modulen)
     in Python ausmacht.
  2. Die drei sauberen Importvarianten (`import`, `import ... as`, `from ... import`)
     sicher anwenden und wissen, warum wir `from ... import *` meiden.
  3. Nachvollziehen, in welcher Reihenfolge Python über `sys.path` nach einem
     Modul sucht.

Wenn Python ein `import` ausführt, prüft es `sys.path` strikt der Reihe nach:

  1. Skriptordner / Arbeitsverzeichnis  (eigene lokale Module)
        │
        ▼
  2. Python-Standardbibliothek          (Built-in-Module wie `math`, `os`)
        │
        ▼
  3. `site-packages`                    (mit `pip` installierte Pakete)

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  Modul      │ Jede einzelne `.py`-Datei mit Funktionen, Klassen oder
             │ Konstanten, die wir per `import` wiederverwenden können.

  Paket      │ Ein Ordner, der mehrere zusammengehörige Module bündelt – oft
  (Package)  │ erkennbar an einer Datei `__init__.py`.

  Alias (as) │ Ein kurzer Spitzname beim Import (`import math as mathe`),
             │ damit häufig genutzte Module kompakter geschrieben werden.

  sys.path   │ Eine Liste von Ordnerpfaden, in denen Python beim `import`
             │ automatisch nach der gewünschten Moduldatei sucht.

  dir(math)  │ Eingebaute Inspektions-Funktion, die alle Namen (Funktionen und
             │ Konstanten) eines Moduls als Liste anzeigt.

Automatische Beispieltests (Doctests):
>>> importvarianten_demo(25)
{'wurzel_komplett': 5.0, 'wurzel_alias': 5.0, 'wurzel_direkt': 5.0}
>>> hat_sys_path_eintraege()
True
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · DIE DREI SAUBEREN IMPORTVARIANTEN IM ÜBERBLICK
# ──────────────────────────────────────────────────────────────────────────────
#  Wir laden `math` einmal komplett, einmal mit Alias und einmal gezielt nur
#  die Funktion `sqrt`. Den Sternchen-Import (`from math import *`) vermeiden
#  wir, weil er unbemerkt bestehende Variablennamen überschreiben kann.

import math
import math as mathe
import sys
from math import sqrt


# ──────────────────────────────────────────────────────────────────────────────
#  2 · VERGLEICH DER AUFRUFE IM CODE
# ──────────────────────────────────────────────────────────────────────────────
#  Alle drei Varianten berechnen exakt dieselbe Quadratwurzel – unterscheiden
#  sich aber in Lesbarkeit und Schutz des eigenen Namensraums.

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


# ──────────────────────────────────────────────────────────────────────────────
#  3 · SUCHPFADE IN `sys.path` PRÜFEN
# ──────────────────────────────────────────────────────────────────────────────

def hat_sys_path_eintraege() -> bool:
    """Prueft, ob Python Suchpfade in ``sys.path`` kennt.

    Beim ``import`` durchsucht Python der Reihe nach:
    1. Das aktuelle Arbeitsverzeichnis bzw. den Skriptordner,
    2. die Standardbibliothek (Built-in-Module),
    3. installierte Drittanbieter-Pakete (``site-packages``).
    """
    return isinstance(sys.path, list) and len(sys.path) > 0


# ──────────────────────────────────────────────────────────────────────────────
#  4 · LIVE-TEST IM TERMINAL
# ──────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    print("Importvarianten fuer 25:", importvarianten_demo(25))
    print("Anzahl Suchpfade in sys.path:", len(sys.path))
    print("Erste 5 Namen in dir(math):", dir(math)[:5])


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Modul vs. Paket:
#     Ein Modul ist eine einzelne `.py`-Datei; ein Paket ist ein Verzeichnis,
#     das mehrere Module strukturiert zusammenfasst.
#
#  2. Saubere Import-Praxis:
#     `import modul`, `import modul as alias` und `from modul import name`
#     halten Namensräume transparent; `from modul import *` gilt als schlechter
#     Stil wegen möglicher Namenskonflikte.
#
#  3. Suchreihenfolge über `sys.path`:
#     Da der lokale Skriptordner zuerst durchsucht wird, sollte man eigene
#     Dateien niemals wie Standardmodule (z. B. `random.py` oder `math.py`) nennen.
#
# ══════════════════════════════════════════════════════════════════════════════
