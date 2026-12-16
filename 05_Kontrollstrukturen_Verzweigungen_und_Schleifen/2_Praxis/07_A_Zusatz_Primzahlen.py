"""Kapitel 05 – Vertiefung 7: Alle Primzahlen bis zu einer Obergrenze finden."""

grenze = int(input("Bis zu welcher Zahl sollen Primzahlen gesucht werden? "))

# Lösung 1: Optimierte Teilersuche bis zur Quadratwurzel mit break
primzahlen = []
for zahl in range(2, grenze + 1):
    ist_prim = True
    for teiler in range(2, int(zahl ** 0.5) + 1):
        if zahl % teiler == 0:
            ist_prim = False
            break
    if ist_prim:
        primzahlen.append(zahl)

print(f"Primzahlen bis {grenze}:", primzahlen)

# Lösung 2 (Alternative): Vollständige Teilersuche bis zahl - 1 ohne break
print(f"\nAlternative – Primzahlen bis {grenze}:")
for zahl in range(2, grenze + 1):
    ist_prim = True
    for i in range(2, int(zahl)):
        if zahl % i == 0:
            ist_prim = False
    if ist_prim:
        print(zahl)
