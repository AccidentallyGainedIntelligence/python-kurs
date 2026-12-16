"""Kapitel 06 – Vertiefung: Zahlenbereich mit Ausschlussregeln (continue). (Slim)."""


print("Zahlen von 1 bis 60 (ohne Vielfache von 4 und ohne Ziffer 7):")
for zahl in range(1, 61):
    if zahl % 4 == 0 or "7" in str(zahl):
        continue
    print(zahl)
