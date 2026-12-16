"""
Kapitel 05 – Grundlagen: for-Schleifen und range().

Mit einer for-Schleife wird ein Codeblock für jedes Element einer Sequenz
(z. B. Liste, String, Tuple oder Zahlenbereich) einmal ausgeführt.

range(stop)              -> 0, 1, 2, ..., stop - 1
range(start, stop)       -> start, ..., stop - 1
range(start, stop, step) -> in Schrittweite step
"""

# 1. Über eine Liste iterieren
fruechte = ["Apfel", "Banane", "Kirsche"]
for frucht in fruechte:
    print("Frucht:", frucht)

# 2. Über einen Zahlenbereich mit range()
print("\nZahlen von 1 bis 5:")
for zahl in range(1, 6):
    print(zahl, end=" ")
print()

# 3. Zugriff über Indexposition (z. B. um zwei Listen parallel durchzugehen)
vornamen = ["Max", "Lisa", "Tom"]
nachnamen = ["Mustermann", "Müller", "Schmidt"]

print("\nZwei Listen über Index kombinieren:")
for i in range(len(vornamen)):
    print(f"Index {i}: {vornamen[i]} {nachnamen[i]}")

# 4. Über Zeichen eines Strings iterieren
wort = "Python"
print("\nBuchstaben einzeln:")
for zeichen in wort:
    print("-", zeichen)
