"""Kapitel 10 – Praxisaufgabe 1: Kreativer Zufallssatz-Generator.

Aufgabenstellung:
Implementiere eine Funktion, die aus drei vorgegebenen Wortlisten
(Adjektive, Substantive und Verben) jeweils ein zufälliges Wort auswählt und
daraus einen vollständigen Satz mit Großbuchstaben am Anfang und Punkt am Ende
zusammensetzt.

>>> satz_a = erstelle_zufallssatz(seed=7)
>>> satz_b = erstelle_zufallssatz(seed=7)
>>> satz_a == satz_b
True
>>> satz_a[0].isupper() and satz_a.endswith(".") and len(satz_a.split()) == 3
True
"""

import random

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


if __name__ == "__main__":
    for nr in range(1, 4):
        print(f"Satz {nr}: {erstelle_zufallssatz()}")
