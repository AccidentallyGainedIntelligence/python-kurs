"""Kapitel 05 – Vertiefung: Zahlenpyramide mit variabler Zeilenanzahl. (Slim)."""


zeilen = int(input("Anzahl der Zeilen: "))

for i in range(1, zeilen + 1):
    print(str(i) * i)
