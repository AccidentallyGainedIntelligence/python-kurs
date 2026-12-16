"""Kapitel 06 – Theorie 1: break, continue und Schleifen-else."""

zahlen = [1, 2, 3, 4, 5]

# 1. break: Schleife sofort komplett verlassen
print("1) break bei zahl == 3:")
for zahl in zahlen:
    if zahl == 3:
        break
    print(zahl)

# 2. continue: nur den laufenden Durchlauf überspringen
print("\n2) continue bei geraden Zahlen (nur ungerade ausgeben):")
for zahl in zahlen:
    if zahl % 2 == 0:
        continue
    print(zahl)

# 3. Schleifen-else ohne break: else wird regulär ausgeführt
print("\n3) Schleifen-else ohne break:")
x = 0
while x < 2:
    print(x)
    x += 1
else:
    print("Schleife regulär beendet.")

# 4. Schleifen-else mit break: else wird übersprungen
print("\n4) Schleifen-else mit break:")
x = 0
while x < 2:
    print(x)
    x += 1
    if x == 2:
        break
else:
    print("Diese Zeile erscheint wegen break nicht.")
