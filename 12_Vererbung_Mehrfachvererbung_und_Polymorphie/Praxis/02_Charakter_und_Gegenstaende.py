"""Kapitel 12 – Aufgabe 2: ``Charakter``, ``Gegenstand``, ``Gift`` und ``Trank``.

Aufgabenstellung:
Implementieren Sie eine Klasse ``Charakter`` (Attribute: ``name``, ``leben``
mit Standardwert 100) samt einer Methode ``status()``. Definieren Sie zudem
eine Basisklasse ``Gegenstand`` mit ``name`` und einer Platzhalter-Methode
``verwenden(charakter)``. Leiten Sie daraus ``Gift`` (verringert die
Lebenspunkte) und ``Trank`` (erhoeht die Lebenspunkte) ab und ueberschreiben
Sie ``verwenden(charakter)`` entsprechend.

>>> held = Charakter("Kael")
>>> held.status()
'Kael hat noch 100 Leben.'
>>> Gift("Nachtschatten", 35).verwenden(held)
'Nachtschatten fuegt Kael 35 Schaden zu.'
>>> held.leben
65
>>> Trank("Kraeutertrank", 20).verwenden(held)
'Kraeutertrank heilt Kael um 20 Leben.'
>>> held.leben
85
"""

# =============================================================================
# KERNTHEMA: OBJEKTZUSAMMENARBEIT, VERERBUNG, super() UND POLYMORPHIE
# -----------------------------------------------------------------------------
# Praxisbezug:
# In einer Spiele-Engine (z. B. Rollenspiel-Inventar) gibt es Dutzende
# Gegenstandsarten (Tränke, Gifte, Schriftrollen, Schlüssel). Das Inventar-Menü
# ruft beim Klick auf „Verwenden“ immer nur gegenstand.verwenden(spieler) auf.
# Jeder Gegenstand weiß selbst, was er am Charakter-Objekt verändert.
# =============================================================================


# Eigenständige Klasse für eine Spielfigur (kein Teil der Gegenstand-Vererbung).
class Charakter:
    """Repraesentiert eine Spielfigur mit Name und Lebenspunkten."""

    # Konstruktor (__init__):
    # Wird von Python automatisch aufgerufen, sobald ein neues Objekt (eine
    # Instanz) erzeugt wird, z. B. held = Charakter("Kael").
    # Übergabeparameter:
    # - self: Referenz auf das neu entstehende Objekt selbst.
    # - name: str -> Pflichtparameter für den Namen der Spielfigur.
    # - leben: int = 100 -> optionaler Parameter mit Standardwert (Default) 100.
    # Rückgabewert -> None: Ein Konstruktor initialisiert das Objekt und gibt
    # keinen eigenen Wert zurück.
    def __init__(self, name: str, leben: int = 100) -> None:
        # Instanzattribute (Eigenschaften, die dauerhaft an diesem Objekt hängen):
        self.name = name
        self.leben = leben

    # Methode zur Abfrage des aktuellen Zustands als lesbarer Text.
    def status(self) -> str:
        """Gibt den aktuellen Lebensstatus als Zeichenkette zurueck."""
        # f-String (formatierte Zeichenkette): setzt die aktuellen Attributwerte
        # des Objekts direkt in den Text ein.
        return f"{self.name} hat noch {self.leben} Leben."


# Basisklasse (Oberklasse) für alle benutzbaren Gegenstände:
# Hier wird alles gesammelt, was JEDER Gegenstand gemeinsam hat (Generalisierung):
# einen Namen und die gemeinsame Schnittstelle verwenden(charakter).
class Gegenstand:
    """Basisklasse fuer verwendbare Gegenstaende."""

    # Konstruktor der Oberklasse: speichert das gemeinsame Attribut name.
    def __init__(self, name: str) -> None:
        self.name = name

    # Platzhalter-Methode:
    # Sie nimmt ein Charakter-Objekt als Übergabeparameter entgegen.
    # So ist die Schnittstelle für alle Unterklassen einheitlich vorgegeben.
    def verwenden(self, charakter: Charakter) -> str:
        """Platzhalter-Methode fuer Unterklassen."""
        return f"{self.name} hat keine Wirkung auf {charakter.name}."


# Unterklasse (Subklasse) Gift erbt von der Oberklasse Gegenstand (Spezialisierung).
class Gift(Gegenstand):
    """Unterklasse von ``Gegenstand``: reduziert Lebenspunkte (nicht unter 0)."""

    # Konstruktor der Unterklasse:
    # Erweitert die Oberklasse um das zusätzliche Attribut schaden.
    def __init__(self, name: str, schaden: int) -> None:
        # super().__init__(name) ruft den Konstruktor der Oberklasse Gegenstand auf.
        # Warum? So wird self.name genau einmal zentral gesetzt und nicht in jeder
        # Unterklasse doppelt programmiert (Vermeidung von Code-Duplikation).
        super().__init__(name)
        # Zusätzliches, gift-spezifisches Attribut:
        self.schaden = schaden

    # Methodenüberschreibung (Override) von verwenden():
    # Verändert direkt das Attribut leben des übergebenen Charakter-Objekts.
    def verwenden(self, charakter: Charakter) -> str:
        # max(0, ...) bildet eine sichere Untergrenze bei 0.
        # Praxisbezug: Lebenspunkte (wie auch Lagerbestände oder Restlaufzeiten)
        # dürfen in der Praxis nicht ins Negative fallen (z. B. -15 Leben).
        charakter.leben = max(0, charakter.leben - self.schaden)
        return f"{self.name} fuegt {charakter.name} {self.schaden} Schaden zu."


# Zweite Unterklasse (Subklasse) Trank erbt ebenfalls von Gegenstand.
class Trank(Gegenstand):
    """Unterklasse von ``Gegenstand``: erhoeht die Lebenspunkte des Charakters."""

    # Konstruktor der Unterklasse mit zusätzlichem Attribut heilung.
    def __init__(self, name: str, heilung: int) -> None:
        # Name wird wieder sauber über die Oberklasse Gegenstand initialisiert.
        super().__init__(name)
        # Zusätzliches, trank-spezifisches Attribut:
        self.heilung = heilung

    # Methodenüberschreibung (Override) von verwenden():
    # Erhöht die Lebenspunkte des übergebenen Charakters.
    def verwenden(self, charakter: Charakter) -> str:
        # += ist die Kurzform für: charakter.leben = charakter.leben + self.heilung
        charakter.leben += self.heilung
        return f"{self.name} heilt {charakter.name} um {self.heilung} Leben."


# Test- und Demonstrationslauf bei direktem Aufruf der Datei:
if __name__ == "__main__":
    # Objekt (Instanz) der Klasse Charakter mit Standardwert leben=100 erzeugen.
    held = Charakter("Kael")
    print(held.status())

    # Gift-Objekt erzeugen und sofort auf dem Charakter-Objekt anwenden.
    print(Gift("Nachtschatten", 35).verwenden(held))
    print(held.status())

    # Trank-Objekt erzeugen und auf demselben Charakter-Objekt anwenden.
    print(Trank("Kraeutertrank", 20).verwenden(held))
    print(held.status())
