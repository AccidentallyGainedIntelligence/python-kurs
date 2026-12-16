"""Kapitel 12 – Zusatzaufgabe: Kartenspiel „Hoechste Karte gewinnt“.

Aufgabenstellung:
1. Definieren Sie eine Basisklasse ``Karte`` mit Farbe, Rang und ``__str__``
   (z. B. ``Koenig von Herz``).
2. Leiten Sie ``Spielkarte(Karte)`` mit einem numerischen Vergleichswert sowie
   den Vergleichsoperatoren ``__lt__`` und ``__gt__`` ab.
3. Implementieren Sie eine Klasse ``Kartendeck``, die ein Standardblatt mit
   52 Karten erzeugt, mischt, Karten zieht und die Restanzahl meldet.
4. Modellieren Sie eine Klasse ``Spieler`` mit Kartenhand und den Aktionen
   Ziehen, Anzeigen und Ausspielen.
5. Simulieren Sie eine Spielrunde „Hoechste Karte gewinnt“ zwischen zwei
   Spielenden.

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

# =============================================================================
# KERNTHEMA: VERERBUNG, OPERATORÜBERLADUNG (__lt__/__gt__) UND KOMPOSITION
# -----------------------------------------------------------------------------
# Praxisbezug:
# Nicht nur Kartenspiele nutzen eigene Vergleichsoperatoren und Behälterklassen:
# Auch in Geschäftssoftware (z. B. Priorisierung von Support-Tickets, Angeboten
# oder Aufgabenlisten) erlauben __lt__ und __gt__ direkte Vergleiche und
# automatisches Sortieren, während eine Verwaltungs-Klasse (hier Kartendeck)
# eine Sammlung von Einzelobjekten sauber kapselt.
# =============================================================================

import random

# Modul-Konstanten (in Python per Konvention komplett in GROSSBUCHSTABEN):
# Als Tupel (...) statt Liste [...] definiert, damit die Standard-Farben und
# -Ränge versehentlich nirgends im Programm verändert werden können.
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


# Basisklasse (Oberklasse) für eine allgemeine Karte ohne Spielregeln/Zahlenwert:
class Karte:
    """Basisklasse fuer eine einzelne Spielkarte mit Farbe und Rang."""

    # Konstruktor (__init__): speichert Farbe und Rang als Attribute des Objekts.
    def __init__(self, farbe: str, rang: str) -> None:
        self.farbe = farbe
        self.rang = rang

    # Dunder-Methode __str__:
    # Legt fest, wie eine Karte als Text erscheint, z. B. bei print(karte) oder str(karte).
    def __str__(self) -> str:
        return f"{self.rang} von {self.farbe}"


# Unterklasse (Subklasse) Spielkarte erbt Farbe, Rang und __str__() von Karte
# und ergänzt sie um einen numerischen Vergleichswert (Spezialisierung).
class Spielkarte(Karte):
    """Erweitert ``Karte`` um einen numerischen Wert und Vergleichsoperatoren."""

    def __init__(self, farbe: str, rang: str, wert: int) -> None:
        # Farbe und Rang zentral über den Konstruktor der Oberklasse setzen:
        super().__init__(farbe, rang)
        # Zusätzliches Attribut für den Zahlenwert (2 bis 14):
        self.wert = wert

    # Operatorüberladung mit der Dunder-Methode __lt__ ("less than" = kleiner als):
    # Ermöglicht den direkten Vergleich `karte_a < karte_b` im Code.
    # Rückgabewert ist ein Wahrheitswert (bool: True oder False).
    def __lt__(self, andere: "Spielkarte") -> bool:
        return self.wert < andere.wert

    # Operatorüberladung mit der Dunder-Methode __gt__ ("greater than" = größer als):
    # Ermöglicht den direkten Vergleich `karte_a > karte_b` im Code.
    def __gt__(self, andere: "Spielkarte") -> bool:
        return self.wert > andere.wert


# Behälterklasse (Komposition / "hat-ein"-Beziehung statt Vererbung):
# Ein Kartendeck IST KEINE Karte, sondern VERWALTET viele Spielkarte-Objekte.
class Kartendeck:
    """Verwaltet eine Liste aus ``Spielkarte``-Objekten (franzoesisches 52er-Blatt)."""

    # Konstruktor: startet mit einer leeren Liste für Spielkarte-Objekte.
    def __init__(self) -> None:
        self.karten: list[Spielkarte] = []

    # Erzeugt alle 52 Kombinationen aus 4 Farben und 13 Rängen:
    def erstelle_standarddeck(self) -> None:
        """Befuellt das Deck mit allen 52 Karten (4 Farben mal 13 Raenge)."""
        # List-Comprehension (kompakte Listen-Erzeugung mit verschachtelter Schleife):
        # Für jede Farbe und jedes (Rang, Wert)-Paar wird ein Spielkarte-Objekt erzeugt.
        self.karten = [
            Spielkarte(farbe, rang, wert)
            for farbe in FARBEN
            for rang, wert in RAENGE_UND_WERTE
        ]

    # Mischt die Kartenliste direkt an Ort und Stelle (in-place):
    # Über den optionalen Parameter seed kann für Tests eine feste Mischreihenfolge
    # reproduziert werden; ohne seed (None) wird jedes Mal neu zufällig gemischt.
    def mischen(self, seed: int | None = None) -> None:
        """Mischt alle Karten im Deck zufaellig."""
        random.Random(seed).shuffle(self.karten)

    # Zieht die oberste Karte vom Stapel:
    def karte_ziehen(self) -> Spielkarte:
        """Entfernt die oberste Karte vom Deck und gibt sie zurueck."""
        # Sicherheitsprüfung: Ein leeres Deck darf nicht still abstürzen, sondern
        # meldet sauber eine IndexError-Ausnahme mit verständlichem Grund.
        if not self.karten:
            raise IndexError("Das Kartendeck ist leer.")
        # pop() entfernt das letzte Element der Liste und liefert es als Rückgabewert.
        # Praxisbezug: So funktioniert eine klassische Stapelstruktur (Stack / LIFO).
        return self.karten.pop()

    # Gibt die aktuelle Anzahl der verbliebenen Karten zurück:
    def anzahl_karten(self) -> int:
        """Gibt die Anzahl der noch im Deck verbleibenden Karten zurueck."""
        return len(self.karten)


# Klasse Spieler — ebenfalls eine "hat-ein"-Beziehung (ein Spieler hat eine Kartenhand):
class Spieler:
    """Repraesentiert eine Spielerin oder einen Spieler mit Kartenhand."""

    def __init__(self, name: str) -> None:
        self.name = name
        self.hand: list[Spielkarte] = []

    # Objektkommunikation: Der Spieler ruft eine Methode auf dem übergebenen deck-Objekt auf.
    def karte_ziehen(self, deck: Kartendeck) -> Spielkarte:
        """Zieht eine Karte vom uebergebenen Deck und legt sie in die Hand."""
        karte = deck.karte_ziehen()
        self.hand.append(karte)
        return karte

    # Wandelt alle Spielkarte-Objekte in der Hand über str(k) (also __str__) in Texte um:
    def zeige_hand(self) -> list[str]:
        """Liefert alle Handkarten als lesbare Texte."""
        return [str(k) for k in self.hand]

    # Legt die zuletzt gezogene Karte aus der Hand auf den Tisch:
    def spiele_karte(self) -> Spielkarte:
        """Spielt die zuletzt gezogene Karte aus der Hand aus."""
        if not self.hand:
            raise IndexError(f"{self.name} hat keine Karten auf der Hand.")
        return self.hand.pop()


# Freie Funktion zur Steuerung einer kompletten Spielrunde:
# Rückgabewert dict[str, object] ist ein strukturiertes Wörterbuch (Dictionary),
# das sich einfach auswerten und in automatischen Tests prüfen lässt.
def spiele_hoechste_karte(
    name_1: str,
    name_2: str,
    seed: int | None = None,
    mit_ausgabe: bool = True,
) -> dict[str, object]:
    """Simuliert eine Runde „Hoechste Karte gewinnt“ zwischen zwei Spielenden."""
    # 1. Kartendeck anlegen, mit 52 Karten befüllen und mischen:
    deck = Kartendeck()
    deck.erstelle_standarddeck()
    deck.mischen(seed=seed)

    # 2. Zwei Spieler-Objekte (Instanzen) erstellen und je eine Karte ziehen lassen:
    s1 = Spieler(name_1)
    s2 = Spieler(name_2)
    s1.karte_ziehen(deck)
    s2.karte_ziehen(deck)

    # 3. Beide Spieler legen ihre gezogene Karte aus:
    k1 = s1.spiele_karte()
    k2 = s2.spiele_karte()

    # 4. Vergleich nutzt direkt unsere überladene Dunder-Methode __gt__ (>):
    if k1 > k2:
        gewinner = s1.name
    elif k2 > k1:
        gewinner = s2.name
    else:
        # Gleichstand bei identischem Kartenwert (z. B. Herz-Dame gegen Pik-Dame):
        gewinner = "Unentschieden"

    # 5. Optionale Ausgabe für die Konsole:
    if mit_ausgabe:
        print(f"{s1.name} zieht: {k1} (Wert {k1.wert})")
        print(f"{s2.name} zieht: {k2} (Wert {k2.wert})")
        print("Ergebnis:", "Unentschieden!" if gewinner == "Unentschieden" else f"{gewinner} gewinnt!")

    # 6. Strukturiertes Ergebnis-Dictionary an den Aufrufer zurückgeben:
    return {"karte_1": str(k1), "karte_2": str(k2), "gewinner": gewinner}


# Direktstart für eine sichtbare Beispielrunde im Terminal:
if __name__ == "__main__":
    spiele_hoechste_karte("Nora", "Timo")
