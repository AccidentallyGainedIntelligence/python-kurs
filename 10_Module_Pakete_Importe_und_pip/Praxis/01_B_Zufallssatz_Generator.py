"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 10 · PRAXISAUFGABE 1
  Kreativer Zufallssatz-Generator mit `random.Random(seed)`
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Mit `random.Random(seed).choice(...)` aus drei Wortlisten jeweils ein
     zufälliges Element auswählen.
  2. Den Satzanfang sauber mit `.capitalize()` großschreiben und per f-String
     mit einem Punkt abschließen.

Aufgabenstellung:
Implementiere eine Funktion, die aus drei vorgegebenen Wortlisten
(Adjektive, Substantive und Verben) jeweils ein zufälliges Wort auswählt und
daraus einen vollständigen Satz mit Großbuchstaben am Anfang und Punkt am Ende
zusammensetzt.

So entsteht ein Satz aus drei Bausteinen:

  ADJEKTIVE (.capitalize())  +  SUBSTANTIVE  +  VERBEN  + "."
  ┌───────────┐                 ┌─────────┐     ┌─────────┐
  │ "Mutiger" │                 │"Pinguin"│     │"rechnet"│  ──▶ "Mutiger Pinguin rechnet."
  └───────────┘                 └─────────┘     └─────────┘

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  .choice()  │ Methode eines `random.Random`-Objekts, die genau ein zufälliges
             │ Element aus einer nicht-leeren Liste zurückliefert.

  .capitalize│ String-Methode, die exakt den ersten Buchstaben groß und alle
             │ übrigen Buchstaben klein schreibt (`"mutiger"` -> `"Mutiger"`).

  seed       │ Optionaler Startwert für den Zufallsgenerator: `seed=7` liefert
             │ bei jedem Aufruf denselben Satz und macht Doctests stabil.

Automatische Beispieltests (Doctests):
>>> satz_a = erstelle_zufallssatz(seed=7)
>>> satz_b = erstelle_zufallssatz(seed=7)
>>> satz_a == satz_b
True
>>> satz_a[0].isupper() and satz_a.endswith(".") and len(satz_a.split()) == 3
True
"""

import random


# ──────────────────────────────────────────────────────────────────────────────
#  1 · WORTLISTEN ALS MODUL-KONSTANTEN
# ──────────────────────────────────────────────────────────────────────────────

# Eigene Beispiel-Wortlisten für den Satzgenerator
ADJEKTIVE = [
    "mutiger",
    "neugieriger",
    "flinker",
    "gelassener",
    "kreativer",
    "hellwacher",
    "geduldiger",
    "zielstrebiger",
]
SUBSTANTIVE = [
    "Pinguin",
    "Fuchs",
    "Entwickler",
    "Kranich",
    "Server",
    "Roboterhund",
    "Komet",
    "Kompass",
]
VERBEN = [
    "rechnet",
    "sprintet",
    "zeichnet",
    "tüftelt",
    "gleitet",
    "leuchtet",
    "knobelt",
    "navigiert",
]


# ──────────────────────────────────────────────────────────────────────────────
#  2 · ZUFALLSSATZ ZUSAMMENSETZEN UND FORMATIEREN
# ──────────────────────────────────────────────────────────────────────────────
#  Weil alle drei Listen als Default-Parameter hinterlegt sind, klappt sowohl
#  der kurze Aufruf `erstelle_zufallssatz()` als auch ein Aufruf mit eigenen
#  Wortlisten.

def erstelle_zufallssatz(
    adjektive: list[str] = ADJEKTIVE,
    substantive: list[str] = SUBSTANTIVE,
    verben: list[str] = VERBEN,
    seed: int | None = None,
) -> str:
    """Waehlt aus jeder Liste genau ein Wort und formt einen vollstaendigen Satz.

    Das erste Zeichen des Adjektivs wird per ``capitalize()`` grossgeschrieben,
    damit der Satz grammatikalisch sauber beginnt (z. B. ``Mutiger Pinguin rechnet.``).
    """
    zufall = random.Random(seed)
    adjektiv = zufall.choice(adjektive).capitalize()
    substantiv = zufall.choice(substantive)
    verb = zufall.choice(verben)
    return f"{adjektiv} {substantiv} {verb}."


# ──────────────────────────────────────────────────────────────────────────────
#  3 · LIVE-TEST IM TERMINAL
# ──────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    for nr in range(1, 4):
        print(f"Satz {nr}: {erstelle_zufallssatz()}")


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Zufallsauswahl aus Sequenzen:
#     `zufall.choice(liste)` wählt ein einzelnes Element gleichverteilt aus.
#
#  2. Reproduzierbarkeit durch `seed`:
#     Ein lokaler Generator `random.Random(seed)` ermöglicht verlässliche
#     Unit- und Doctests, ohne den globalen Zufallszustand zu verändern.
#
# ══════════════════════════════════════════════════════════════════════════════
