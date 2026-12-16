"""
Kapitel 02 – Grundlagen: Kommentare (#) und Docstrings (\"\"\" ... \"\"\").

Unterschied auf einen Blick:
- Ein #-Kommentar wird von Python beim Ausführen komplett ignoriert.
- Ein Docstring (\"\"\"...\"\"\") ganz oben in der Datei oder direkt unter def ...:
  wird als echte Dokumentation gespeichert (sichtbar per Mouseover in VS Code
  oder über help()).
"""

# ------------------------------------------------------------------------------
# 1. Normale Kommentare mit #
# ------------------------------------------------------------------------------
# Ein Kommentar in einer eigenen Zeile beginnt mit # und einem Leerzeichen.
print("Hallo")  # Inline-Kommentar: immer 2 Leerzeichen Abstand zum Code (PEP 8)

# ------------------------------------------------------------------------------
# 2. Code vorübergehend "entschärfen" (auskommentieren)
# ------------------------------------------------------------------------------
# Wenn du ein # vor eine Code-Zeile setzt, wird sie nicht mehr ausgeführt:
# print("Diese Zeile wird übersprungen!")


# ------------------------------------------------------------------------------
# 3. Docstring in einer Funktion + Abruf über __doc__
# ------------------------------------------------------------------------------
def begruessung():
    """Gibt eine freundliche Begrüßung im Terminal aus."""
    print("Willkommen zu Python!")


begruessung()
print("Gespeicherter Docstring der Funktion:", begruessung.__doc__)
