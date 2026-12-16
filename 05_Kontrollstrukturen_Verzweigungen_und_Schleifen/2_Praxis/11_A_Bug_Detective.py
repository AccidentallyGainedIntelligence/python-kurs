"""Kapitel 05 – Praxis 11: Fehlersuche an einer quadratischen Diagonalen-Matrix."""

groesse = 5

# Korrektur 1: Jede Zeile als eigene, unabhängige Liste im Speicher erzeugen
liste = []
for _ in range(groesse):
    zeile = [0] * groesse
    liste.append(zeile)

print("Initialzustand:")
for zeile in liste:
    print(zeile)

# Korrektur 2: Haupt- und Gegendiagonale mit gültigen 0-basierten Indizes setzen
for row in range(groesse):
    liste[row][row] = 1                  # Hauptdiagonale
    liste[row][groesse - row - 1] = 1    # Gegendiagonale

print("\nNach dem Setzen der Diagonalen:")
for zeile in liste:
    print(zeile)

print("\nGesamte Liste:", liste)
