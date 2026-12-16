"""Kapitel 05 – Praxisaufgabe: Fehlersuche an einer quadratischen Diagonalen-Matrix. (Slim)."""


groesse = 5

liste = []
for _ in range(groesse):
    zeile = [0] * groesse
    liste.append(zeile)

print("Initialzustand:")
for zeile in liste:
    print(zeile)

for row in range(groesse):
    liste[row][row] = 1
    liste[row][groesse - row - 1] = 1

print("\nNach dem Setzen der Diagonalen:")
for zeile in liste:
    print(zeile)

print("\nGesamte Liste:", liste)
