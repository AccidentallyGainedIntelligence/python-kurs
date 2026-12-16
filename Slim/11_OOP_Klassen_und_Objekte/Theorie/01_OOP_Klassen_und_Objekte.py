"""Kapitel 11 – Theorie 1: Grundgedanke der OOP, Klassen, Objekte und Instanziierung. (Slim)

>>> a1 = LeeresAuto()
>>> a2 = LeeresAuto()
>>> isinstance(a1, LeeresAuto)
True
>>> a1 is not a2
True
>>> pruefe_eingebaute_typen()
{'int': True, 'str': True, 'list': True, 'dict': True, 'bool': True}
"""


class LeeresAuto:
    """Minimale Klasse als Bauplan ohne eigene Attribute oder Methoden."""

    pass


class FahrzeugBasis:
    """Einfache Klasse zur Demonstration von Bauplan vs. konkreter Instanz."""

    marke: str = "Unbekannt"
    farbe: str = "Weiß"
    kilometerstand: int = 0


def pruefe_eingebaute_typen() -> dict[str, bool]:
    """Prüft mit ``isinstance()``, dass Grundwerte Instanzen eingebauter Klassen sind."""
    return {
        "int": isinstance(42, int),
        "str": isinstance("Python", str),
        "list": isinstance([1, 2, 3], list),
        "dict": isinstance({"a": 1}, dict),
        "bool": isinstance(True, bool),
    }


if __name__ == "__main__":
    auto_eins = FahrzeugBasis()
    auto_zwei = FahrzeugBasis()

    auto_zwei.marke = "Ford"
    auto_zwei.farbe = "Blau"
    auto_zwei.kilometerstand = 12500

    print("Typ von auto_eins:", type(auto_eins))
    print("auto_eins:", auto_eins.marke, auto_eins.farbe, auto_eins.kilometerstand)
    print("auto_zwei:", auto_zwei.marke, auto_zwei.farbe, auto_zwei.kilometerstand)
    print("Zwei getrennte Objekte im Speicher?", auto_eins is not auto_zwei)
    print("Typ der Zahl 3:", type(3))
    print("Eingebaute Klassenprüfung:", pruefe_eingebaute_typen())
