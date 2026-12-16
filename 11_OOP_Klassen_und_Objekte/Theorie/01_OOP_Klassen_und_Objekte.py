"""Kapitel 11 – Theorie 1: Grundgedanke der OOP, Klassen, Objekte und Instanziierung.

Fachbegriffe im Überblick:
- **Objektorientierte Programmierung (OOP):** Programmierparadigma, bei dem
  zusammengehörige Daten (Attribute) und darauf arbeitende Abläufe (Methoden)
  gemeinsam in Objekten gebündelt werden. Ziele: Struktur, Wiederverwendbarkeit,
  Kapselung und leichtere Wartung.
- **Klasse:** Bauplan bzw. Datentyp, der festlegt, welche Eigenschaften und
  welches Verhalten die daraus erzeugten Objekte besitzen. Definiert mit ``class``
  im ``PascalCase`` (z. B. ``Auto`` oder ``BankKonto``).
- **Objekt (Instanz):** Konkrete, eigenständige Ausprägung einer Klasse im
  Arbeitsspeicher zur Laufzeit.
- **Instanziierung:** Das Erzeugen eines neuen Objekts durch Aufruf der Klasse
  mit runden Klammern, z. B. ``mein_auto = Auto()``.
- **Alles ist eine Klasse in Python:** Auch Grunddatentypen wie ``int``,
  ``float``, ``str``, ``bool``, ``list`` und ``dict`` sind intern Klassen.

>>> a1 = LeeresAuto()
>>> a2 = LeeresAuto()
>>> isinstance(a1, LeeresAuto)
True
>>> a1 is not a2
True
>>> pruefe_eingebaute_typen()
{'int': True, 'str': True, 'list': True, 'dict': True, 'bool': True}
"""

# =============================================================================
# KERNTHEMA: EINFÜHRUNG IN DIE OBJEKTORIENTIERTE PROGRAMMIERUNG (OOP)
# -----------------------------------------------------------------------------
# Praxisbezug:
# Ohne OOP werden Daten oft lose in verschachtelten Listen oder Dictionaries
# gespeichert, z. B. {"Auto1": ["BMW", "M5", 10000]}. Dabei muss man sich
# ständig merken, an welchem Index welcher Wert liegt (Index 2 = Kilometerstand?).
#
# Mit OOP definiert man stattdessen eine eigene Klasse (einen Bauplan). Jedes
# erzeugte Objekt (jede Instanz) trägt seine Daten unter klaren Attributnamen
# und bringt die passenden Methoden direkt mit.
# =============================================================================


# 1. Beispiel einer minimalen (leeren) Klasse:
# In Python darf ein Anweisungsblock nach einem Doppelpunkt nicht leer sein.
# Das Schlüsselwort `pass` dient als syntaktischer Platzhalter ("mache nichts").
class LeeresAuto:
    """Minimale Klasse als Bauplan ohne eigene Attribute oder Methoden."""

    pass


# 2. Beispiel einer einfachen Klasse mit ersten Standardwerten:
# Klassenbezeichner beginnen nach PEP 8 immer mit einem Großbuchstaben (PascalCase).
class FahrzeugBasis:
    """Einfache Klasse zur Demonstration von Bauplan vs. konkreter Instanz."""

    marke: str = "Unbekannt"
    farbe: str = "Weiß"
    kilometerstand: int = 0


# 3. Freie Funktion (steht außerhalb einer Klasse, bekommt daher kein `self`):
# Zeigt, dass in Python sogar alle eingebauten Grunddatentypen Instanzen von
# Klassen sind.
def pruefe_eingebaute_typen() -> dict[str, bool]:
    """Prüft mit ``isinstance()``, dass Grundwerte Instanzen eingebauter Klassen sind."""
    # Jeder Wert in Python (Zahl, Text, Liste, Wörterbuch, Wahrheitswert)
    # ist ein Objekt (eine Instanz) seiner jeweiligen eingebauten Klasse.
    return {
        "int": isinstance(42, int),
        "str": isinstance("Python", str),
        "list": isinstance([1, 2, 3], list),
        "dict": isinstance({"a": 1}, dict),
        "bool": isinstance(True, bool),
    }


# Einstiegspunkt bei direktem Start dieser Datei (`python3 01_OOP_Klassen_und_Objekte.py`):
if __name__ == "__main__":
    # Instanziierung: Aus demselben Bauplan (Klasse) entstehen zwei getrennte Objekte.
    auto_eins = FahrzeugBasis()
    auto_zwei = FahrzeugBasis()

    # Individuelle Werte für die zweite Instanz setzen (per Punktnotation):
    auto_zwei.marke = "Ford"
    auto_zwei.farbe = "Blau"
    auto_zwei.kilometerstand = 12500

    print("Typ von auto_eins:", type(auto_eins))
    print("auto_eins:", auto_eins.marke, auto_eins.farbe, auto_eins.kilometerstand)
    print("auto_zwei:", auto_zwei.marke, auto_zwei.farbe, auto_zwei.kilometerstand)
    print("Zwei getrennte Objekte im Speicher?", auto_eins is not auto_zwei)
    print("Typ der Zahl 3:", type(3))
    print("Eingebaute Klassenprüfung:", pruefe_eingebaute_typen())
