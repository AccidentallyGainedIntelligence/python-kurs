"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 12 · PRAXIS ZUSATZAUFGABE
  Kartenspiel „Höchste Karte gewinnt“: Vererbung, Operatoren & Komposition
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Vererbung (Spielkarte erbt von Karte) und Komposition (Kartendeck &
     Spieler verwalten Spielkarte-Objekte) sauber voneinander unterscheiden.
  2. Mit __lt__ (<) und __gt__ (>) Spielkarten direkt nach ihrem Zahlenwert
     vergleichbar machen.
  3. Ein komplettes 52er-Blatt erzeugen, reproduzierbar mischen und eine
     Spielrunde simulieren.

In diesem Mini-Spiel arbeiten beide OOP-Beziehungen perfekt zusammen:

  VERERBUNG ("Ist-ein"):          KOMPOSITION ("Hat-ein"):
  ┌──────────────┐                ┌──────────────┐       ┌──────────────┐
  │    Karte     │                │  Kartendeck  │──────>│ 52 Spielk.   │
  └──────┬───────┘                └──────────────┘       └──────────────┘
         v                        ┌──────────────┐       ┌──────────────┐
  ┌──────────────┐                │   Spieler    │──────>│  Kartenhand  │
  │  Spielkarte  │ (<, >)         └──────────────┘       └──────────────┘
  └──────────────┘

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  Konstante      │ Unveränderliche Tupel FARBEN und RAENGE_UND_WERTE in
                 │ GROSSBUCHSTABEN schützen die Spielregeln vor Änderungen.

  .pop()         │ Entfernt das oberste (letzte) Element einer Liste und gibt
                 │ es zurück – klassisches Stapelprinzip (LIFO / Stack).

  IndexError     │ Saubere Fehlermeldung, falls jemand aus einem leeren Deck
                 │ oder einer leeren Hand eine Karte ziehen will.

Automatische Beispieltests (Doctests):
>>> str(Karte("Herz", "Koenig"))
'Koenig von Herz'
>>> Spielkarte("Pik", "Ass", 14) > Spielkarte("Karo", "7", 7)
True
>>> deck = Kartendeck()
>>> deck.erstelle_standarddeck()
>>> deck.anzahl_karten()
52
>>> ergebnis = spiele_hoechste_karte("Nora", "Timo", seed=77, mit_ausgabe=False)
>>> ergebnis["gewinner"] in ("Nora", "Timo", "Unentschieden")
True
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · KONSTANTEN FÜR DAS 52ER-BLATT (4 FARBEN x 13 RÄNGE)
# ──────────────────────────────────────────────────────────────────────────────

import random

FARBEN = ("Herz", "Pik", "Karo", "Kreuz")
RAENGE_UND_WERTE = (
    ("2", 2),
    ("3", 3),
    ("4", 4),
    ("5", 5),
    ("6", 6),
    ("7", 7),
    ("8", 8),
    ("9", 9),
    ("10", 10),
    ("Bube", 11),
    ("Dame", 12),
    ("Koenig", 13),
    ("Ass", 14),
)


# ──────────────────────────────────────────────────────────────────────────────
#  2 · VERERBUNG: "Karte" UND DIE VERGLEICHBARE UNTERKLASSE "Spielkarte"
# ──────────────────────────────────────────────────────────────────────────────

class Karte:
    """Basisklasse für eine einzelne Spielkarte mit Farbe und Rang."""

    def __init__(self, farbe: str, rang: str) -> None:
        self.farbe = farbe
        self.rang = rang

    def __str__(self) -> str:
        return f"{self.rang} von {self.farbe}"


class Spielkarte(Karte):
    """Erweitert ``Karte`` um einen numerischen Wert und Vergleichsoperatoren."""

    def __init__(self, farbe: str, rang: str, wert: int) -> None:
        super().__init__(farbe, rang)
        self.wert = wert

    def __lt__(self, andere: "Spielkarte") -> bool:
        return self.wert < andere.wert

    def __gt__(self, andere: "Spielkarte") -> bool:
        return self.wert > andere.wert


# ──────────────────────────────────────────────────────────────────────────────
#  3 · KOMPOSITION: "Kartendeck" UND "Spieler" VERWALTEN SPIELKARTEN
# ──────────────────────────────────────────────────────────────────────────────

class Kartendeck:
    """Verwaltet eine Liste aus ``Spielkarte``-Objekten (französisches 52er-Blatt)."""

    def __init__(self) -> None:
        self.karten: list[Spielkarte] = []

    def erstelle_standarddeck(self) -> None:
        """Befüllt das Deck mit allen 52 Karten (4 Farben mal 13 Ränge)."""
        self.karten = [
            Spielkarte(farbe, rang, wert)
            for farbe in FARBEN
            for rang, wert in RAENGE_UND_WERTE
        ]

    def mischen(self, seed: int | None = None) -> None:
        """Mischt alle Karten im Deck zufällig."""
        random.Random(seed).shuffle(self.karten)

    def karte_ziehen(self) -> Spielkarte:
        """Entfernt die oberste Karte vom Deck und gibt sie zurück."""
        if not self.karten:
            raise IndexError("Das Kartendeck ist leer.")
        return self.karten.pop()

    def anzahl_karten(self) -> int:
        """Gibt die Anzahl der noch im Deck verbleibenden Karten zurück."""
        return len(self.karten)


class Spieler:
    """Repräsentiert eine Spielerin oder einen Spieler mit Kartenhand."""

    def __init__(self, name: str) -> None:
        self.name = name
        self.hand: list[Spielkarte] = []

    def karte_ziehen(self, deck: Kartendeck) -> Spielkarte:
        """Zieht eine Karte vom übergebenen Deck und legt sie in die Hand."""
        karte = deck.karte_ziehen()
        self.hand.append(karte)
        return karte

    def zeige_hand(self) -> list[str]:
        """Liefert alle Handkarten als lesbare Texte."""
        return [str(k) for k in self.hand]

    def spiele_karte(self) -> Spielkarte:
        """Spielt die zuletzt gezogene Karte aus der Hand aus."""
        if not self.hand:
            raise IndexError(f"{self.name} hat keine Karten auf der Hand.")
        return self.hand.pop()


# ──────────────────────────────────────────────────────────────────────────────
#  4 · SPIELABLAUF UND LIVE-RUNDE IM TERMINAL
# ──────────────────────────────────────────────────────────────────────────────

def spiele_hoechste_karte(
    name_1: str,
    name_2: str,
    seed: int | None = None,
    mit_ausgabe: bool = True,
) -> dict[str, object]:
    """Simuliert eine Runde „Höchste Karte gewinnt“ zwischen zwei Spielenden."""
    deck = Kartendeck()
    deck.erstelle_standarddeck()
    deck.mischen(seed=seed)

    s1 = Spieler(name_1)
    s2 = Spieler(name_2)
    s1.karte_ziehen(deck)
    s2.karte_ziehen(deck)

    k1 = s1.spiele_karte()
    k2 = s2.spiele_karte()

    if k1 > k2:
        gewinner = s1.name
    elif k2 > k1:
        gewinner = s2.name
    else:
        gewinner = "Unentschieden"

    if mit_ausgabe:
        print(f"{s1.name} zieht: {k1} (Wert {k1.wert})")
        print(f"{s2.name} zieht: {k2} (Wert {k2.wert})")
        print("Ergebnis:", "Unentschieden!" if gewinner == "Unentschieden" else f"{gewinner} gewinnt!")

    return {"karte_1": str(k1), "karte_2": str(k2), "gewinner": gewinner}


if __name__ == "__main__":
    spiele_hoechste_karte("Nora", "Timo")


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Vererbung vs. Komposition:
#     Eine Spielkarte IST eine Karte (Vererbung). Ein Kartendeck oder Spieler
#     IST KEINE Karte, sondern HAT Karten (Komposition als Attributliste).
#
#  2. Vergleichsoperatoren auf Fachobjekten:
#     Mit __lt__ und __gt__ werden eigene Objekte direkt über < und > vergleichbar
#     und lassen sich ohne Zusatzschlüssel in Python sortieren.
#
# ══════════════════════════════════════════════════════════════════════════════
