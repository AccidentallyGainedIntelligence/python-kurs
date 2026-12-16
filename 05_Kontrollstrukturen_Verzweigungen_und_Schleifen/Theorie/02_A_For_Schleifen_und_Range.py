"""Kapitel 05 – Theorie 2: for-Schleifen und range()."""

# 1. Direkt über die Elemente einer Liste iterieren
fruechte = ["Apfel", "Banane", "Kirsche"]
for frucht in fruechte:
    print("Frucht:", frucht)

# 2. Zahlenbereich mit range(start, stop) durchlaufen (stop ist exklusiv)
print("\nZahlen von 1 bis 5:")
for zahl in range(1, 6):
    print(zahl, end=" ")
print()

# 3. Zwei Listen parallel über ihre Indexposition auslesen
vornamen = ["Max", "Lisa", "Tom"]
nachnamen = ["Mustermann", "Müller", "Schmidt"]

print("\nZwei Listen über Index kombinieren:")
for i in range(len(vornamen)):
    print(f"Index {i}: {vornamen[i]} {nachnamen[i]}")

# 4. Zeichen für Zeichen über einen String iterieren
wort = "Python"
print("\nBuchstaben einzeln:")
for zeichen in wort:
    print("-", zeichen)
