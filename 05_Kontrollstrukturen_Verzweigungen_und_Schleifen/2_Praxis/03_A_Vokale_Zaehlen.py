"""Kapitel 05 – Praxis 3: Vokale in einer Benutzereingabe zählen."""

# Text einlesen und Suchmenge sowie Zähler vorbereiten
text = input("Bitte einen Text eingeben: ")
vokale = "aeiou"
anzahl = 0

# Text in Kleinbuchstaben umwandeln und Zeichen für Zeichen prüfen
for zeichen in text.lower():
    if zeichen in vokale:
        anzahl += 1

print(f"Anzahl der Vokale (a, e, i, o, u): {anzahl}")
