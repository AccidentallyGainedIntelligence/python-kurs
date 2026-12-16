"""Kapitel 04 – Praxisaufgabe: Jedes zweite Listenelement auswählen und aufsummieren. (Slim)."""


input_liste = [
    14, 63, 28, 91, 35, 12, 47, 84, 52, 19,
    66, 8, 31, 75, 44, 27, 59, 82, 16, 70,
]

neue_liste = input_liste[::2]

gesamtsumme = sum(neue_liste)

print("Jedes zweite Element:", neue_liste)
print("Summe der neuen Liste:", gesamtsumme)
