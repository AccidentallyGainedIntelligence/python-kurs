"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 12 · PRAXIS AUFGABE 2
  Rollenspiel-Inventar: Charakter wirkt zusammen mit Gegenstand, Gift & Trank
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Eine eigenständige Klasse Charakter (Name, Lebenspunkte, status())
     modellieren.
  2. Eine Basisklasse Gegenstand mit gemeinsamer Schnittstelle
     verwenden(charakter) entwerfen und Gift sowie Trank daraus ableiten.
  3. Verstehen, wie Objekte über Methodenparameter direkt den Zustand eines
     anderen Objekts verändern (Objektkommunikation).

Stell dir ein Rollenspiel-Inventar vor: Ein Klick auf "Verwenden" ruft auf
jedem Gegenstand schlicht gegenstand.verwenden(held) auf – Gift zieht
Lebenspunkte ab (niemals unter 0), Trank füllt sie wieder auf:

  ┌──────────────────┐          verwenden(held)          ┌──────────────────┐
  │    Gegenstand    │ ────────────────────────────────> │  Charakter Kael  │
  │  ┌────┴─────┐    │    Gift:  100 - 35 = 65 Leben     │  leben = 85      │
  │ Gift      Trank  │    Trank:  65 + 20 = 85 Leben     └──────────────────┘
  └──────────────────┘

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  Objekt-        │ Ein Objekt wird als Argument an die Methode eines anderen
  kommunikation  │ Objekts übergeben (gift.verwenden(held)) und dort verändert.

  max(0, wert)   │ Stellt eine sichere Untergrenze bei 0 sicher, damit
                 │ Lebenspunkte niemals ins Negative rutschen können.

  super().__init__│ Übergibt das gemeinsame Attribut name sauber an den
                 │ Konstruktor der Basisklasse Gegenstand.

Automatische Beispieltests (Doctests):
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

# ──────────────────────────────────────────────────────────────────────────────
#  1 · DIE SPIELFIGUR: KLASSE "Charakter"
# ──────────────────────────────────────────────────────────────────────────────

class Charakter:
    """Repräsentiert eine Spielfigur mit Name und Lebenspunkten."""

    def __init__(self, name: str, leben: int = 100) -> None:
        self.name = name
        self.leben = leben

    def status(self) -> str:
        """Gibt den aktuellen Lebensstatus als Zeichenkette zurück."""
        return f"{self.name} hat noch {self.leben} Leben."


# ──────────────────────────────────────────────────────────────────────────────
#  2 · BASISKLASSE "Gegenstand" UND IHRE UNTERKLASSEN "Gift" UND "Trank"
# ──────────────────────────────────────────────────────────────────────────────

class Gegenstand:
    """Basisklasse für verwendbare Gegenstände."""

    def __init__(self, name: str) -> None:
        self.name = name

    def verwenden(self, charakter: Charakter) -> str:
        """Platzhalter-Methode für Unterklassen."""
        return f"{self.name} hat keine Wirkung auf {charakter.name}."


class Gift(Gegenstand):
    """Unterklasse von ``Gegenstand``: reduziert Lebenspunkte (nicht unter 0)."""

    def __init__(self, name: str, schaden: int) -> None:
        super().__init__(name)
        self.schaden = schaden

    def verwenden(self, charakter: Charakter) -> str:
        charakter.leben = max(0, charakter.leben - self.schaden)
        return f"{self.name} fuegt {charakter.name} {self.schaden} Schaden zu."


class Trank(Gegenstand):
    """Unterklasse von ``Gegenstand``: erhöht die Lebenspunkte des Charakters."""

    def __init__(self, name: str, heilung: int) -> None:
        super().__init__(name)
        self.heilung = heilung

    def verwenden(self, charakter: Charakter) -> str:
        charakter.leben += self.heilung
        return f"{self.name} heilt {charakter.name} um {self.heilung} Leben."


# ──────────────────────────────────────────────────────────────────────────────
#  3 · LIVE-SZENARIO IM TERMINAL
# ──────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    held = Charakter("Kael")
    print(held.status())

    print(Gift("Nachtschatten", 35).verwenden(held))
    print(held.status())

    print(Trank("Kraeutertrank", 20).verwenden(held))
    print(held.status())


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Einheitliche Schnittstelle über Basisklasse:
#     Gegenstand definiert verwenden(charakter) als gemeinsame Signatur; jede
#     Unterklasse implementiert darin ihre konkrete Wirkung auf das Zielobjekt.
#
#  2. Untergrenzen mit max(0, ...):
#     Werte wie Lebenspunkte, Lagerbestände oder Guthaben werden gegen
#     unsinnige Negativwerte abgesichert.
#
# ══════════════════════════════════════════════════════════════════════════════
