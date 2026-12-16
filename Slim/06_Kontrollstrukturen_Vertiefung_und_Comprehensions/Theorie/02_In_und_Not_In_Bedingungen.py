"""Kapitel 06 – Grundlagen: Bedingungen mit in und not in. (Slim)."""


erlaubte_werte = [1, 2, 3]
wert = 3
print("Ist 3 in [1, 2, 3]?", wert in erlaubte_werte)

liste_1 = [1, 2, 3, 5, 8]
liste_2 = [4, 6, 2, 8, 1]
print("\nGemeinsame Zahlen in beiden Listen:")
for zahl in liste_1:
    if zahl in liste_2:
        print(f"{zahl} ist auch in liste_2")

text = "Hallo Welt"
if "Welt" in text:
    print("\nTeiltext 'Welt' gefunden!")

if 9 not in erlaubte_werte:
    print("9 ist nicht in der Liste enthalten.")
