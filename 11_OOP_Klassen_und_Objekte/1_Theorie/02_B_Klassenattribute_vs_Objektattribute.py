"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 11 · THEORIE 2
  Klassenattribute gegen Instanzattribute – und der typische Listen-Fallstrick
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Sicher unterscheiden, wann ein Attribut auf Klassenebene und wann es pro
     Objekt (Instanzattribut über self) gespeichert werden muss.
  2. Den klassischen Fallstrick veränderlicher Klassenattribute (Listen, Dicts)
     sofort erkennen und vermeiden können.
  3. Verstehen, wie Methoden mit self gezielt das aufrufende Objekt verändern.

Stell dir vor, wir bauen einen Online-Shop oder eine Fahrzeugverwaltung. Legen
wir eine leere Liste direkt im Klassenrumpf an, teilen sich plötzlich ALLE
Objekte exakt dieselbe Liste im Arbeitsspeicher:

  FALLSTRICK (Liste auf Klassenebene):
  ┌──────────────┐                      ┌──────────────┐
  │ fehler_auto_1├───┐              ┌───┤ fehler_auto_2│
  └──────────────┘   v              v   └──────────────┘
                    ┌────────────────┐
                    │ ["Tom","Lisa"] │  <── Beide zeigen auf DIESELBE Liste!
                    └────────────────┘

  SAUBERE LÖSUNG (self.passagiere = [] im Konstruktor __init__):
  ┌──────────────┐   ┌──────────┐       ┌──────────────┐   ┌──────────┐
  │     bmw      ├──>│ ["Anna"] │       │     audi     ├──>│    []    │
  └──────────────┘   └──────────┘       └──────────────┘   └──────────┘

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  Klassenattribut │ Direkt im Klassenrumpf angelegt; wird von allen Instanzen
                  │ geteilt – sinnvoll für feste Gemeinsamkeiten (anzahl_raeder).

  Instanzattribut │ Über self.name = ... im Konstruktor gesetzt; gehört exklusiv
                  │ zu genau diesem einen Objekt.

  Methode         │ Funktion innerhalb einer Klasse; beschreibt das Verhalten
                  │ eines Objekts (z. B. fahren oder einsteigen).

  self            │ Erster Übergabeparameter jeder Instanzmethode; verweist
                  │ automatisch auf das Objekt, auf dem die Methode aufgerufen wird.

  veränderlich    │ Datentypen wie list oder dict lassen sich nachträglich
                  │ ändern ("mutable") – deshalb gehören sie NIEMALS als leere
                  │ Sammlung auf die Klassenebene.

Automatische Beispieltests (Doctests):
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

# ──────────────────────────────────────────────────────────────────────────────
#  1 · NEGATIVBEISPIEL: DER VERÄNDERLICHE KLASSENATTRIBUT-FALLSTRICK
# ──────────────────────────────────────────────────────────────────────────────
#  Hier legen wir passagiere = [] direkt im Klassenrumpf ab. Jedes neu erzeugte
#  Auto teilt sich nun genau dieselbe Liste – steigt jemand in Auto 1 ein, sitzt
#  er sofort auch in Auto 2.

class AutoMitFallstrick:
    """Zeigt den Fehler einer veränderlichen Liste als Klassenattribut."""

    passagiere: list[str] = []


# ──────────────────────────────────────────────────────────────────────────────
#  2 · POSITIVBEISPIEL: KLARE TRENNUNG VON KLASSEN- UND INSTANZATTRIBUTEN
# ──────────────────────────────────────────────────────────────────────────────
#  Feste Gemeinsamkeiten wie anzahl_raeder = 4 bleiben auf Klassenebene. Alle
#  individuellen Werte (marke, kilometerstand, passagiere) erzeugen wir frisch
#  im Konstruktor __init__ über self – so hat jedes Auto seine eigene Liste.

class AutoSauber:
    """Trennt gemeinsame Klassenattribute sauber von eigenen Instanzattributen."""

    anzahl_raeder: int = 4

    def __init__(self, marke: str) -> None:
        self.marke: str = marke
        self.kilometerstand: int = 0
        self.passagiere: list[str] = []

    def fahren(self, strecke: int) -> None:
        """Erhöht den individuellen Kilometerstand dieser Instanz."""
        self.kilometerstand += strecke

    def einsteigen(self, name: str) -> None:
        """Fügt eine Person ausschließlich in die eigene Passagierliste ein."""
        self.passagiere.append(name)


# ──────────────────────────────────────────────────────────────────────────────
#  3 · LIVE-VERGLEICH IM TERMINAL
# ──────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    print("--- 1. Fallstrick: Veränderliches Klassenattribut ---")
    fehler_auto_1 = AutoMitFallstrick()
    fehler_auto_2 = AutoMitFallstrick()
    fehler_auto_1.passagiere.append("Tom")
    fehler_auto_1.passagiere.append("Lisa")
    print("fehler_auto_1.passagiere:", fehler_auto_1.passagiere)
    print("fehler_auto_2.passagiere:", fehler_auto_2.passagiere)

    print("\n--- 2. Saubere Lösung: Eigene Instanzattribute ---")
    bmw = AutoSauber("BMW")
    audi = AutoSauber("Audi")
    bmw.einsteigen("Anna")
    bmw.fahren(120)

    print(f"{bmw.marke}: {bmw.kilometerstand} km, Passagiere: {bmw.passagiere}, Räder: {bmw.anzahl_raeder}")
    print(f"{audi.marke}: {audi.kilometerstand} km, Passagiere: {audi.passagiere}, Räder: {audi.anzahl_raeder}")


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Klassenattribut vs. Instanzattribut:
#     Unveränderliche, für alle Instanzen identische Werte dürfen als
#     Klassenattribut definiert werden. Individuelle Daten und veränderliche
#     Container (list, dict, set) gehören zwingend als Instanzattribut über self
#     in den Konstruktor __init__.
#
#  2. Rolle von self in Methoden:
#     self ist der erste formale Parameter jeder Instanzmethode und bindet den
#     Methodenaufruf automatisch an das konkrete aufrufende Objekt.
#
# ══════════════════════════════════════════════════════════════════════════════
