"""Kapitel 06 – Vertiefung 8: Zahlenbereich mit Ausschlussregeln (continue)."""

print("Zahlen von 1 bis 60 (ohne Vielfache von 4 und ohne Ziffer 7):")

# Vielfache von 4 sowie Zahlen mit der Ziffer '7' per continue überspringen
for zahl in range(1, 61):
    if zahl % 4 == 0 or "7" in str(zahl):
        continue
    print(zahl)
