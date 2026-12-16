"""Kapitel 11 – Theorie 2: Eigenschaften (Attribute), Methoden und Klassenattribut-Fallstrick.

Fachbegriffe im Überblick:
- **Attribut (Eigenschaft):** Variable, die zu einer Klasse oder zu einem Objekt
  gehört und dessen Zustand beschreibt (was ein Objekt *hat*, z. B. Kilometerstand).
- **Methode:** Funktion innerhalb einer Klasse, die das Verhalten beschreibt
  (was ein Objekt *tut*, z. B. fahren). Der erste Übergabeparameter heißt nach
  Konvention ``self`` und verweist automatisch auf das aufrufende Objekt.
- **Klassenattribut:** Direkt im Klassenrumpf definiert; wird von allen Instanzen
  geteilt (sinnvoll für konstante gemeinsame Werte wie ``anzahl_raeder = 4``).
- **Instanzattribut (Objektattribut):** Gehört genau einem einzelnen Objekt
  (über ``self.name = ...`` gesetzt).
- **Fallstrick veränderliche Klassenattribute:** Wird eine Liste (``[]``) oder
  ein Dictionary (``{}``) als Klassenattribut angelegt, greifen ALLE Instanzen
  auf dieselbe Liste im Speicher zu!

>>> a1 = AutoMitFallstrick()
>>> a2 = AutoMitFallstrick()
>>> a1.passagiere.append("Tom")
>>> a2.passagiere
['Tom']
>>> s1 = AutoSauber("BMW")
>>> s2 = AutoSauber("Audi")
>>> s1.einsteigen("Lisa")
>>> s1.passagiere
['Lisa']
>>> s2.passagiere
[]
>>> AutoSauber.anzahl_raeder
4
"""

# =============================================================================
# KERNTHEMA: KLASSENATTRIBUTE VS. INSTANZATTRIBUTE & METHODEN MIT `self`
# -----------------------------------------------------------------------------
# Praxisbezug:
# Ein häufiger Fehler bei Einsteigern (und ein beliebtes Fachprüfungsthema)
# ist das Ablegen einer leeren Liste direkt im Klassenrumpf. In einer
# Warenkorb- oder Kundenverwaltung würde das dazu führen, dass alle Kunden
# plötzlich dieselben Artikel im Warenkorb sehen.
#
# Merksatz:
# - Unveränderliche, für alle Objekte identische Werte -> Klassenattribut.
# - Individuelle oder veränderliche Daten (Listen, Dicts) -> Instanzattribut
#   im Konstruktor __init__ über `self`.
# =============================================================================


# NEGATIVBEISPIEL (bewusst zur Demonstration des Klassenattribut-Fallstricks):
class AutoMitFallstrick:
    """Zeigt den Fehler einer veränderlichen Liste als Klassenattribut."""

    # ACHTUNG: Diese Liste existiert nur EINMAL im Speicher – auf Klassenebene!
    # Alle erzeugten AutoMitFallstrick-Objekte teilen sich exakt dieselbe Liste.
    passagiere: list[str] = []


# POSITIVBEISPIEL (saubere Trennung von Klassen- und Instanzattributen):
class AutoSauber:
    """Trennt gemeinsame Klassenattribute sauber von eigenen Instanzattributen."""

    # Klassenattribut: Gilt sinnvoll für alle Instanzen dieser Klasse gemeinsam.
    anzahl_raeder: int = 4

    # Konstruktor: Wird bei jeder Instanziierung automatisch ausgeführt und
    # legt für JEDES Objekt eigene Instanzattribute (inkl. eigener Liste) an.
    def __init__(self, marke: str) -> None:
        # Instanzattribute (an `self` gebunden -> jedes Objekt hat eigene Werte):
        self.marke: str = marke
        self.kilometerstand: int = 0
        self.passagiere: list[str] = []

    # Methode (Funktion innerhalb der Klasse):
    # `self` wird von Python beim Aufruf `s1.fahren(50)` automatisch übergeben.
    def fahren(self, strecke: int) -> None:
        """Erhöht den individuellen Kilometerstand dieser Instanz."""
        self.kilometerstand += strecke

    def einsteigen(self, name: str) -> None:
        """Fügt eine Person ausschließlich in die eigene Passagierliste ein."""
        self.passagiere.append(name)


if __name__ == "__main__":
    print("--- 1. Fallstrick: Veränderliches Klassenattribut ---")
    fehler_auto_1 = AutoMitFallstrick()
    fehler_auto_2 = AutoMitFallstrick()
    fehler_auto_1.passagiere.append("Tom")
    fehler_auto_1.passagiere.append("Lisa")
    # Überraschung: Auch fehler_auto_2 enthält jetzt Tom und Lisa!
    print("fehler_auto_1.passagiere:", fehler_auto_1.passagiere)
    print("fehler_auto_2.passagiere:", fehler_auto_2.passagiere)

    print("\n--- 2. Saubere Lösung: Eigene Instanzattribute ---")
    bmw = AutoSauber("BMW")
    audi = AutoSauber("Audi")
    bmw.einsteigen("Anna")
    bmw.fahren(120)

    print(f"{bmw.marke}: {bmw.kilometerstand} km, Passagiere: {bmw.passagiere}, Räder: {bmw.anzahl_raeder}")
    print(f"{audi.marke}: {audi.kilometerstand} km, Passagiere: {audi.passagiere}, Räder: {audi.anzahl_raeder}")
