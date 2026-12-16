"""Kapitel 05 – Grundlagen: for-Schleifen und range(). (Slim)."""


fruechte = ["Apfel", "Banane", "Kirsche"]
for frucht in fruechte:
    print("Frucht:", frucht)

print("\nZahlen von 1 bis 5:")
for zahl in range(1, 6):
    print(zahl, end=" ")
print()

vornamen = ["Max", "Lisa", "Tom"]
nachnamen = ["Mustermann", "Müller", "Schmidt"]

print("\nZwei Listen über Index kombinieren:")
for i in range(len(vornamen)):
    print(f"Index {i}: {vornamen[i]} {nachnamen[i]}")

wort = "Python"
print("\nBuchstaben einzeln:")
for zeichen in wort:
    print("-", zeichen)
