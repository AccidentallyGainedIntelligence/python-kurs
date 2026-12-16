"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 12 · THEORIE 2
  Konstruktoren und Methoden sauber weiterleiten mit super()
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Mit super().__init__(...) gemeinsame Attribute einmalig in der Basisklasse
     initialisieren und Code-Duplikate vermeiden.
  2. Geerbte Methoden wie profil() über super().profil() aufrufen und das
     Ergebnis gezielt um eigene Fachdetails erweitern.
  3. Verstehen, warum super() auch in mehrstufigen Hierarchien stabil bleibt.

Stell dir eine Personalverwaltung vor: Jeder Mitarbeiter hat Namen und Gehalt.
Ein Fachinformatiker bringt zusätzlich seine Fachrichtung mit. Dank super()
müssen wir nichts doppelt schreiben:

  Fachinformatiker("Lina", 1200.0, "Daten- und Prozessanalyse")
       │
       ├── super().__init__("Lina", 1200.0)  ──> setzt name & gehalt in Mitarbeiter
       └── self.fachrichtung = ...           ──> ergänzt nur das Neue!

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  super()        │ Gibt einen Verweis auf die nächste Klasse in der
                 │ Vererbungskette (MRO) zurück, um Konstruktor oder Methoden
                 │ ohne harten Klassennamen weiterzuleiten.

  Delegation     │ Weiterreichen einer Teilaufgabe an eine übergeordnete Klasse
                 │ oder ein anderes Objekt, statt Logik zweimal zu pflegen.

Automatische Beispieltests (Doctests):
>>> azubi = Fachinformatiker("Lina", 1200.0, "Daten- und Prozessanalyse")
>>> azubi.profil()
'Lina | Verguetung: 1200.00 EUR | Fachrichtung: Daten- und Prozessanalyse'
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · BASISKLASSE "Mitarbeiter" FÜR ALLE GEMEINSAMEN STAMMDATEN
# ──────────────────────────────────────────────────────────────────────────────

class Mitarbeiter:
    """Basisklasse für alle Beschäftigten eines Betriebs."""

    def __init__(self, name: str, gehalt: float) -> None:
        self.name = name
        self.gehalt = gehalt

    def profil(self) -> str:
        """Gibt Basisdaten als Zeichenkette zurück."""
        return f"{self.name} | Verguetung: {self.gehalt:.2f} EUR"


# ──────────────────────────────────────────────────────────────────────────────
#  2 · UNTERKLASSE "Fachinformatiker" ERWEITERT PER super()
# ──────────────────────────────────────────────────────────────────────────────
#  Sowohl im Konstruktor als auch in profil() lassen wir zuerst Mitarbeiter die
#  Basisarbeit erledigen und hängen anschließend nur die Fachrichtung an.

class Fachinformatiker(Mitarbeiter):
    """Unterklasse, die per ``super()`` den Konstruktor und ``profil()`` erweitert."""

    def __init__(self, name: str, gehalt: float, fachrichtung: str) -> None:
        super().__init__(name, gehalt)
        self.fachrichtung = fachrichtung

    def profil(self) -> str:
        """Ruft ``Mitarbeiter.profil()`` über ``super()`` auf und hängt Details an."""
        basis = super().profil()
        return f"{basis} | Fachrichtung: {self.fachrichtung}"


# ──────────────────────────────────────────────────────────────────────────────
#  3 · LIVE-AUSGABE IM TERMINAL
# ──────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    azubi = Fachinformatiker("Lina", 1200.0, "Daten- und Prozessanalyse")
    print(azubi.profil())


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Konstruktor-Weiterleitung mit super().__init__():
#     Gemeinsame Attribute werden zentral in der Basisklasse initialisiert;
#     Änderungen an der Basisklasse greifen sofort für alle Unterklassen.
#
#  2. Methoden-Erweiterung statt Komplett-Neubau:
#     Mit super().methode() übernimmt die Unterklasse das Basisergebnis und
#     ergänzt nur die spezialisierte Ausgabe.
#
# ══════════════════════════════════════════════════════════════════════════════
