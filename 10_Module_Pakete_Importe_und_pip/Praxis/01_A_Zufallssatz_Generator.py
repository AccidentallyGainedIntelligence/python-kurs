"""Kapitel 10 – Praxisaufgabe 1: Kreativer Zufallssatz-Generator.

>>> satz_a = erstelle_zufallssatz(seed=7)
>>> satz_b = erstelle_zufallssatz(seed=7)
>>> satz_a == satz_b
True
>>> satz_a[0].isupper() and satz_a.endswith(".") and len(satz_a.split()) == 3
True
"""

import random

# 1. Wortlisten für Adjektive, Substantive und Verben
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


# 2. Aus jeder Liste zufällig ein Wort wählen und sauber als Satz formatieren
def erstelle_zufallssatz(
    adjektive: list[str] = ADJEKTIVE,
    substantive: list[str] = SUBSTANTIVE,
    verben: list[str] = VERBEN,
    seed: int | None = None,
) -> str:
    """Waehlt aus jeder Liste genau ein Wort und formt einen vollstaendigen Satz."""
    zufall = random.Random(seed)
    adjektiv = zufall.choice(adjektive).capitalize()
    substantiv = zufall.choice(substantive)
    verb = zufall.choice(verben)
    return f"{adjektiv} {substantiv} {verb}."


if __name__ == "__main__":
    for nr in range(1, 4):
        print(f"Satz {nr}: {erstelle_zufallssatz()}")
