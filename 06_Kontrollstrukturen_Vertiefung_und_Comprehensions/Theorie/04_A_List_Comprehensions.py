"""Kapitel 06 – Theorie 4: List Comprehensions mit und ohne Filter."""

zahlen = [1, 2, 3, 4, 5, 6]

# 1. Alle Zahlen verdoppeln: klassische Schleife vs. List Comprehension
doppelt_lang = []
for zahl in zahlen:
    doppelt_lang.append(zahl * 2)

doppelt_kurz = [zahl * 2 for zahl in zahlen]

print("Verdoppelt (Langform):", doppelt_lang)
print("Verdoppelt (Kurzform):", doppelt_kurz)

# 2. List Comprehension mit if-Filter: nur gerade Zahlen quadrieren
gerade_quadrate = [zahl ** 2 for zahl in zahlen if zahl % 2 == 0]
print("Quadrate gerader Zahlen:", gerade_quadrate)
