"""Kapitel 06 – Theorie 2: Bedingungen mit in und not in."""

# 1. Mitgliedschaft in einer Liste prüfen
erlaubte_werte = [1, 2, 3]
wert = 3
print("Ist 3 in [1, 2, 3]?", wert in erlaubte_werte)

# 2. Schnittmenge zweier Listen mit for und in ermitteln
liste_1 = [1, 2, 3, 5, 8]
liste_2 = [4, 6, 2, 8, 1]
print("\nGemeinsame Zahlen in beiden Listen:")
for zahl in liste_1:
    if zahl in liste_2:
        print(f"{zahl} ist auch in liste_2")

# 3. Teiltext-Suche in einem String mit in
text = "Hallo Welt"
if "Welt" in text:
    print("\nTeiltext 'Welt' gefunden!")

# 4. Negierte Mitgliedschaftsprüfung mit not in
if 9 not in erlaubte_werte:
    print("9 ist nicht in der Liste enthalten.")
