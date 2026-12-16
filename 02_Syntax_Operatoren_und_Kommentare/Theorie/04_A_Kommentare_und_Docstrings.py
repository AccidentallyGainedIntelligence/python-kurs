"""Kapitel 02 · Theorie 4: Kommentare (#) und Docstrings im Vergleich."""

# Zeilenkommentar und Inline-Kommentar (2 Leerzeichen Abstand nach PEP 8)
print("Hallo")  # Inline-Kommentar direkt hinter dem Code

# Code vorübergehend deaktivieren (auskommentieren)
# print("Diese Zeile wird übersprungen!")


# Docstring in einer Funktion und Zugriff über __doc__
def begruessung():
    """Gibt eine freundliche Begrüßung im Terminal aus."""
    print("Willkommen zu Python!")


begruessung()
print("Gespeicherter Docstring der Funktion:", begruessung.__doc__)
