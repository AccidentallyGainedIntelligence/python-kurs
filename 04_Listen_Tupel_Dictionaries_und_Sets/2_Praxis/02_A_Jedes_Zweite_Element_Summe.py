"""Kapitel 04 · Praxis 2: Jedes zweite Listenelement per Slicing auswählen und summieren."""

input_liste = [
    14, 63, 28, 91, 35, 12, 47, 84, 52, 19,
    66, 8, 31, 75, 44, 27, 59, 82, 16, 70,
]

# Jedes zweite Element (Indizes 0, 2, 4, ...) per Slicing [::2] herausziehen
neue_liste = input_liste[::2]

# Gesamtsumme der ausgewählten Elemente berechnen
gesamtsumme = sum(neue_liste)

print("Jedes zweite Element:", neue_liste)
print("Summe der neuen Liste:", gesamtsumme)
