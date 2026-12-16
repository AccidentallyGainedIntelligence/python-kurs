"""Kapitel 06 – Grundlagen: List Comprehensions. (Slim)."""


zahlen = [1, 2, 3, 4, 5, 6]

doppelt_lang = []
for zahl in zahlen:
    doppelt_lang.append(zahl * 2)

doppelt_kurz = [zahl * 2 for zahl in zahlen]

print("Verdoppelt (Langform):", doppelt_lang)
print("Verdoppelt (Kurzform):", doppelt_kurz)

gerade_quadrate = [zahl ** 2 for zahl in zahlen if zahl % 2 == 0]
print("Quadrate gerader Zahlen:", gerade_quadrate)
