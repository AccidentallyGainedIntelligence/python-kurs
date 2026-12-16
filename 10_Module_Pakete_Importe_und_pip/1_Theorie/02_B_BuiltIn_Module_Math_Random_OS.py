"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 10 · THEORIE 2
  Die Standardbibliothek nutzen: `math`, `random`, `os` und `datetime`
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Verstehen, dass Built-in-Module direkt mit Python geliefert werden (ohne
     `pip`), aber dennoch bewusst importiert werden müssen.
  2. Mit `random.Random(seed)` Zufallsfunktionen reproduzierbar und testbar
     machen.
  3. Dateinamen und Endungen betriebssystemunabhängig mit `os.path` zerlegen.

Die vier wichtigsten Werkzeuge aus der Python-Standardbibliothek auf einen Blick:

  ┌──────────┬─────────────────────────────────────────────────┐
  │ math     │ Wurzeln, Potenzen, Konstanten wie `math.pi`     │
  │ random   │ Zufallszahlen, Mischen, zufällige Auswahl       │
  │ os       │ Ordner, Dateipfade, Dateigrößen, Dateinamen     │
  │ datetime │ Aktuelles Datum, Uhrzeiten, ISO-Formatierung    │
  └──────────┴─────────────────────────────────────────────────┘

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  Standard-  │ Sammlung fertiger Module, die bei jeder Python-Installation
  bibliothek │ automatisch dabei sind ("Batteries included").

  seed       │ Ein fester Startwert für den Zufallsgenerator: Gleicher Seed
             │ liefert exakt dieselbe "zufällige" Folge – perfekt für Tests.

  splitext() │ Funktion aus `os.path`, die `"auswertung_2026.pdf"` sauber in
             │ das Tuple `('auswertung_2026', '.pdf')` trennt.

  isoformat()│ Wandelt ein `datetime.date`-Objekt in den internationalen
             │ Standardtext `"JJJJ-MM-TT"` um.

Automatische Beispieltests (Doctests):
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


# ──────────────────────────────────────────────────────────────────────────────
#  1 · MATHEMATIK MIT `math`
# ──────────────────────────────────────────────────────────────────────────────

def math_grundfunktionen(wert: float, basis: float, exponent: float) -> dict[str, float]:
    """Demonstriert typische Funktionen und Konstanten aus dem ``math``-Modul."""
    return {
        "wurzel": math.sqrt(wert),
        "potenz": math.pow(basis, exponent),
        "pi_gerundet": round(math.pi, 4),
    }


# ──────────────────────────────────────────────────────────────────────────────
#  2 · REPRODUZIERBARER ZUFALL MIT `random.Random(seed)`
# ──────────────────────────────────────────────────────────────────────────────
#  Statt den globalen Zufallsgenerator zu verstellen, legen wir ein eigenes
#  `random.Random(seed)`-Objekt an. Mit `seed=42` erhalten wir in jedem Testlauf
#  garantiert `'C'`.

def deterministische_zufallswahl(elemente: list[str], seed: int | None = None) -> str:
    """Waehlt ein Element aus einer Liste mit ``random.Random``.

    Ein fester ``seed`` (Startwert) macht Zufallsfunktionen fuer Tests
    reproduzierbar, ohne den globalen Zufallsgenerator zu beeinflussen.
    """
    zufall = random.Random(seed)
    return zufall.choice(elemente)


# ──────────────────────────────────────────────────────────────────────────────
#  3 · DATEIPFADE ZERLEGEN MIT `os.path`
# ──────────────────────────────────────────────────────────────────────────────
#  Mit `os.path.basename` lösen wir zuerst den reinen Dateinamen aus einem Pfad
#  und trennen ihn dann mit `os.path.splitext` in Stammnamen und Endung.

def zerlege_dateiname(pfad: str) -> tuple[str, str]:
    """Trennt mit ``os.path.splitext`` den Dateinamen von seiner Dateiendung."""
    basisname = os.path.basename(pfad)
    return os.path.splitext(basisname)


# ──────────────────────────────────────────────────────────────────────────────
#  4 · LIVE-TEST IM TERMINAL
# ──────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    print("math:", math_grundfunktionen(25, 3, 2))
    print("random (seed=42):", deterministische_zufallswahl(["A", "B", "C"], seed=42))
    print("os.path.splitext:", zerlege_dateiname("auswertung_2026.pdf"))
    print("datetime.date.today():", datetime.date.today().isoformat())


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Expliziter Import trotz Standardbibliothek:
#     Standardmodule wie `math`, `random`, `os` und `datetime` müssen nicht per
#     `pip` installiert, aber immer explizit importiert werden.
#
#  2. Testbare Zufallscode mit `random.Random(seed)`:
#     Ein eigener Generator mit festem Seed macht Zufallslogik in automatischen
#     Tests deterministisch, ohne globale Zustände zu verändern.
#
# ══════════════════════════════════════════════════════════════════════════════
