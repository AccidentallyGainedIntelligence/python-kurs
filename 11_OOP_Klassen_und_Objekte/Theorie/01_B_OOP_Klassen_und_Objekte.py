"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 11 · THEORIE 1
  Warum wir Klassen statt loser Listen nutzen: Bauplan und Objekt im Überblick
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Verstehen, wie objektorientierte Programmierung (OOP) zusammengehörige
     Daten und Abläufe sauber in Objekten bündelt.
  2. Den Unterschied zwischen Klasse (Bauplan) und Objekt/Instanz (konkretes
     Exemplar im Speicher) sicher unterscheiden können.
  3. Sehen, dass selbst Grunddatentypen wie int, str und list in Python intern
     Klassen sind.

Stell dir vor, wir verwalten Fahrzeuge in einem Fuhrpark. Mit losen Listen
müssten wir uns ständig merken, dass Index 2 der Kilometerstand ist. Mit einer
Klasse erstellen wir einmal einen klaren Bauplan und erzeugen daraus beliebig
viele unabhängige Objekte:

                     ┌───────────────────────────┐
                     │  Klasse: FahrzeugBasis    │  (Bauplan)
                     │  marke, farbe, km-Stand   │
                     └─────────────┬─────────────┘
                       ┌───────────┴───────────┐
                       v                       v
            ┌──────────────────┐    ┌──────────────────────┐
            │    auto_eins     │    │      auto_zwei       │  (Instanzen)
            │ "Unbekannt", 0km │    │ "Ford", "Blau", 12500│
            └──────────────────┘    └──────────────────────┘

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  OOP          │ Steht für "Objektorientierte Programmierung": Daten (Attribute)
               │ und Verhalten (Methoden) werden gemeinsam in Objekten gebündelt.

  class        │ Schlüsselwort zum Anlegen einer Klasse (des Bauplans). Namen
               │ schreiben wir nach Konvention in PascalCase (z. B. FahrzeugBasis).

  Instanz      │ Ein konkretes, eigenständiges Objekt, das aus einer Klasse im
               │ Arbeitsspeicher erzeugt wurde (z. B. auto_eins = FahrzeugBasis()).

  pass         │ Syntaktischer Platzhalter in Python ("mache nichts"), weil ein
               │ Codeblock nach einem Doppelpunkt niemals völlig leer sein darf.

  isinstance() │ Eingebaute Prüffunktion, die klärt, ob ein Objekt zu einer
               │ bestimmten Klasse gehört – liefert True oder False zurück.

  is not       │ Prüft auf Identität im Speicher: Zwei verschiedene Instanzen
               │ derselben Klasse belegen zwei getrennte Speicherplätze.

Automatische Beispieltests (Doctests):
>>> a1 = LeeresAuto()
>>> a2 = LeeresAuto()
>>> isinstance(a1, LeeresAuto)
True
>>> a1 is not a2
True
>>> pruefe_eingebaute_typen()
{'int': True, 'str': True, 'list': True, 'dict': True, 'bool': True}
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR BAUEN UNSERE ALLERERSTE, MINIMALE KLASSE
# ──────────────────────────────────────────────────────────────────────────────
#  Um zu zeigen, wie wenig Code ein Bauplan mindestens braucht, starten wir mit
#  einer leeren Klasse. Das Schlüsselwort "pass" füllt den leeren Rumpf sauber.

class LeeresAuto:
    """Minimale Klasse als Bauplan ohne eigene Attribute oder Methoden."""

    pass


# ──────────────────────────────────────────────────────────────────────────────
#  2 · EINE KLASSE MIT KLAR BENANNTEN STANDARDWERTEN
# ──────────────────────────────────────────────────────────────────────────────
#  Statt anonymer Listen-Indizes vergeben wir jetzt sprechende Attributnamen.
#  Jede neue Instanz startet mit diesen Standardwerten, bis wir sie überschreiben.

class FahrzeugBasis:
    """Einfache Klasse zur Demonstration von Bauplan vs. konkreter Instanz."""

    marke: str = "Unbekannt"
    farbe: str = "Weiß"
    kilometerstand: int = 0


# ──────────────────────────────────────────────────────────────────────────────
#  3 · ALLES IN PYTHON IST EIN OBJEKT EINER KLASSE
# ──────────────────────────────────────────────────────────────────────────────
#  Diese freie Funktion steht außerhalb einer Klasse (sie braucht daher kein
#  "self") und prüft mit isinstance(), dass auch Zahlen, Texte und Listen echte
#  Objekte eingebauter Klassen sind.

def pruefe_eingebaute_typen() -> dict[str, bool]:
    """Prüft mit ``isinstance()``, dass Grundwerte Instanzen eingebauter Klassen sind."""
    return {
        "int": isinstance(42, int),
        "str": isinstance("Python", str),
        "list": isinstance([1, 2, 3], list),
        "dict": isinstance({"a": 1}, dict),
        "bool": isinstance(True, bool),
    }


# ──────────────────────────────────────────────────────────────────────────────
#  4 · LIVE-TEST: ZWEI GETRENNTE OBJEKTE AUS DEMSELBEN BAUPLAN
# ──────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    auto_eins = FahrzeugBasis()
    auto_zwei = FahrzeugBasis()

    # Wir passen nur die zweite Instanz individuell an – auto_eins bleibt unberührt:
    auto_zwei.marke = "Ford"
    auto_zwei.farbe = "Blau"
    auto_zwei.kilometerstand = 12500

    print("Typ von auto_eins:", type(auto_eins))
    print("auto_eins:", auto_eins.marke, auto_eins.farbe, auto_eins.kilometerstand)
    print("auto_zwei:", auto_zwei.marke, auto_zwei.farbe, auto_zwei.kilometerstand)
    print("Zwei getrennte Objekte im Speicher?", auto_eins is not auto_zwei)
    print("Typ der Zahl 3:", type(3))
    print("Eingebaute Klassenprüfung:", pruefe_eingebaute_typen())


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Klasse vs. Objekt (Instanz):
#     Eine Klasse ist der abstrakte Bauplan (Datentyp), der Attribute und
#     Methoden festlegt. Durch Instanziierung (Aufruf der Klasse mit Klammern)
#     entstehen beliebig viele unabhängige Objekte im Arbeitsspeicher.
#
#  2. Funktion vs. Methode:
#     Eine freie Funktion steht außerhalb einer Klasse; eine Methode gehört zu
#     einer Klasse und arbeitet auf deren Instanzen.
#
#  3. Einheitliches Objektmodell in Python:
#     Auch Grunddatentypen wie int, str, list, dict und bool sind intern Klassen;
#     jeder Wert ist eine Instanz seiner Klasse (prüfbar mit isinstance()).
#
# ══════════════════════════════════════════════════════════════════════════════
