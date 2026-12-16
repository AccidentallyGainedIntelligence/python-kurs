"""Kapitel 12 – Aufgabe 4: Basisklasse ``Kreatur`` und rundenbasierter Kampf.

Aufgabenstellung:
Erstellen Sie eine Basisklasse ``Kreatur`` mit Lebenspunkten, Angriffs- und
Verteidigungswert sowie vier spezialisierte Unterklassen (``Drache``,
``Goblin``, ``Elf`` und ``Zauberer``) mit jeweils eigenen Startwerten.
Implementieren Sie die Kampflogik so, dass zwei Kreaturen abwechselnd
angreifen, bis eine Seite keine Lebenspunkte mehr besitzt.

>>> drache = Drache("Pyra")
>>> goblin = Goblin("Grok")
>>> gewinner = simuliere_kampf(drache, goblin, mit_ausgabe=False)
>>> gewinner.name
'Pyra'
>>> goblin.ist_lebendig()
False
"""

# =============================================================================
# KERNTHEMA: BASISKLASSE, SPEZIALISIERTE UNTERKLASSEN UND POLYMORPHE SIMULATION
# -----------------------------------------------------------------------------
# Praxisbezug:
# In Spiele-Engines oder Simulationssystemen definiert man die gemeinsame
# Kampf- und Lebenslogik genau einmal in einer Basisklasse. Neue Figurentypen
# (hier Drache, Goblin, Elf, Zauberer — später z. B. Ritter oder Golem) lassen
# sich als schlanke Unterklassen ergänzen, ohne den Kampf-Algorithmus anzufassen.
# =============================================================================


# Basisklasse (Oberklasse) für alle kämpfenden Einheiten:
class Kreatur:
    """Basisklasse fuer alle kaempfenden Kreaturen."""

    # Konstruktor (__init__):
    # Legt die vier gemeinsamen Attribute jeder Kreatur fest.
    def __init__(self, name: str, leben: int, angriff: int, verteidigung: int) -> None:
        self.name = name
        self.leben = leben
        self.angriff = angriff
        self.verteidigung = verteidigung

    # Zustandsabfrage mit Rückgabewert bool (Wahrheitswert: True oder False):
    def ist_lebendig(self) -> bool:
        """Prueft, ob die Kreatur noch mehr als 0 Lebenspunkte besitzt."""
        return self.leben > 0

    # Kampf-Methode:
    # - ziel: "Kreatur" steht in Anführungszeichen (Vorwärtsreferenz / Forward Reference),
    #   weil Python die Klasse Kreatur in diesem Moment gerade erst einliest.
    # - Rückgabewert -> int: liefert den tatsächlich verursachten Schaden zurück.
    def angreifen(self, ziel: "Kreatur") -> int:
        """Berechnet den effektiven Schaden (mindestens 1) und zieht ihn ab."""
        # max(1, ...) garantiert mindestens 1 Schadenspunkt pro Treffer.
        # Warum? Wäre die Verteidigung höher als der Angriff, entstünde 0 Schaden
        # und die while-Schleife im Kampf würde endlos laufen (Endlosschleife).
        schaden = max(1, self.angriff - ziel.verteidigung)

        # max(0, ...) verhindert negative Lebenspunkte beim getroffenen Ziel.
        ziel.leben = max(0, ziel.leben - schaden)
        return schaden


# Unterklasse (Subklasse) 1 — Spezialisierung über feste Startwerte:
# Jede Unterklasse erbt alle Attribute und Methoden von Kreatur und ruft über
# super().__init__(...) den Oberklassen-Konstruktor mit eigenen Kampf-Werten auf.
class Drache(Kreatur):
    """Sehr hohe Lebenspunkte und starker Angriff."""

    def __init__(self, name: str = "Drache") -> None:
        super().__init__(name, leben=170, angriff=30, verteidigung=11)


# Unterklasse (Subklasse) 2:
class Goblin(Kreatur):
    """Geringere Lebenspunkte, aber wendiger Schnellangriff."""

    def __init__(self, name: str = "Goblin") -> None:
        super().__init__(name, leben=65, angriff=15, verteidigung=4)


# Unterklasse (Subklasse) 3:
class Elf(Kreatur):
    """Ausgewogene Werte mit solider Verteidigung."""

    def __init__(self, name: str = "Elf") -> None:
        super().__init__(name, leben=100, angriff=21, verteidigung=8)


# Unterklasse (Subklasse) 4:
class Zauberer(Kreatur):
    """Hoher Angriff bei niedriger Verteidigung."""

    def __init__(self, name: str = "Zauberer") -> None:
        super().__init__(name, leben=85, angriff=27, verteidigung=5)


# Freie Funktion (keine Methode einer Klasse) zur Steuerung des Gesamtablaufs:
# Polymorphie: k1 und k2 haben den Typ Kreatur — deshalb funktioniert diese
# Funktion mit jeder beliebigen Kombination aus Drache, Goblin, Elf, Zauberer
# oder künftigen Unterklassen.
def simuliere_kampf(k1: Kreatur, k2: Kreatur, mit_ausgabe: bool = True) -> Kreatur:
    """Laesst zwei Kreaturen abwechselnd kaempfen, bis eine 0 Leben erreicht."""
    # Rundenzähler für das Kampfprotokoll:
    runde = 1

    # Rollenverteilung für Runde 1: k1 beginnt als Angreifer, k2 verteidigt.
    angreifer, verteidiger = k1, k2

    # Kopfgesteuerte Schleife (while-Kontrollstruktur):
    # Läuft so lange weiter, wie BEIDE Kreaturen noch mehr als 0 Leben haben.
    while k1.ist_lebendig() and k2.ist_lebendig():
        # Aktueller Angreifer führt seine geerbte Methode angreifen() aus.
        schaden = angreifer.angreifen(verteidiger)

        # Optionales Kampfprotokoll für die Konsolenausgabe:
        if mit_ausgabe:
            print(
                f"Runde {runde}: {angreifer.name} trifft {verteidiger.name} "
                f"fuer {schaden} Schaden (Restleben: {verteidiger.leben})."
            )

        # Python-Tupel-Tausch ohne Hilfsvariable:
        # In der nächsten Runde tauschen Angreifer und Verteidiger ihre Rollen.
        angreifer, verteidiger = verteidiger, angreifer
        runde += 1

    # Bedingter Ausdruck (Ternary Operator):
    # Die Kreatur, die nach Schleifenende noch lebt, wird als Sieger bestimmt.
    sieger = k1 if k1.ist_lebendig() else k2

    if mit_ausgabe:
        print(f"Sieger: {sieger.name} mit {sieger.leben} verbleibenden Lebenspunkten.")

    # Rückgabewert ist das Gewinner-Objekt selbst (kann im Aufrufer weiter geprüft werden).
    return sieger


# Direktstart der Datei für einen Beispielkampf:
if __name__ == "__main__":
    simuliere_kampf(Elf("Sylva"), Zauberer("Orin"))
