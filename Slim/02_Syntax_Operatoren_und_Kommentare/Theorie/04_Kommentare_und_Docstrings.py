"""Kapitel 02 – Grundlagen: Kommentare (#) und Docstrings (''' ... '''). (Slim)."""


print("Hallo")


def begruessung():
    """Gibt eine freundliche Begrüßung im Terminal aus."""
    print("Willkommen zu Python!")


begruessung()
print("Gespeicherter Docstring der Funktion:", begruessung.__doc__)
