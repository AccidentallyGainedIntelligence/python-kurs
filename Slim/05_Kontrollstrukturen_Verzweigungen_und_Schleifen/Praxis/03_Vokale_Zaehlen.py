"""Kapitel 05 – Praxisaufgabe: Vokale in einer Benutzereingabe zählen. (Slim)."""


text = input("Bitte einen Text eingeben: ")

vokale = "aeiou"

anzahl = 0

for zeichen in text.lower():
    if zeichen in vokale:
        anzahl += 1

print(f"Anzahl der Vokale (a, e, i, o, u): {anzahl}")
