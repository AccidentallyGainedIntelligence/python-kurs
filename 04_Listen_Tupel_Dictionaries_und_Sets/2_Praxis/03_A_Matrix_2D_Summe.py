"""Kapitel 04 · Praxis 3: Gesamtsumme einer 2D-Matrix (3x3-Liste) berechnen."""

# 3x3-Matrix als verschachtelte Liste (Zeilen und Spalten)
matrix = [
    [2, 4, 6],
    [8, 10, 12],
    [14, 16, 18],
]

# Zeilensummen per Generatorausdruck bilden und insgesamt aufsummieren
summe = sum(sum(zeile) for zeile in matrix)

print("Matrix:", matrix)
print("Summe aller Zahlen in der Matrix:", summe)
