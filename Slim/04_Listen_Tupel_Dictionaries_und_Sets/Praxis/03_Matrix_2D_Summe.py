"""Kapitel 04 – Praxisaufgabe: Gesamtsumme einer 2D-Matrix berechnen. (Slim)."""


matrix = [
    [2, 4, 6],
    [8, 10, 12],
    [14, 16, 18],
]

summe = sum(sum(zeile) for zeile in matrix)

print("Matrix:", matrix)
print("Summe aller Zahlen in der Matrix:", summe)
