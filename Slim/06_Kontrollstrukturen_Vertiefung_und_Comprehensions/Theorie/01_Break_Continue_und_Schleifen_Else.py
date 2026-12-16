"""Kapitel 06 – Grundlagen: break, continue und Schleifen-else. (Slim)."""


zahlen = [1, 2, 3, 4, 5]
print("1) break bei zahl == 3:")
for zahl in zahlen:
    if zahl == 3:
        break
    print(zahl)

print("\n2) continue bei geraden Zahlen (nur ungerade ausgeben):")
for zahl in zahlen:
    if zahl % 2 == 0:
        continue
    print(zahl)

print("\n3) Schleifen-else ohne break:")
x = 0
while x < 2:
    print(x)
    x += 1
else:
    print("Schleife regulär beendet.")

print("\n4) Schleifen-else mit break:")
x = 0
while x < 2:
    print(x)
    x += 1
    if x == 2:
        break
else:
    print("Diese Zeile erscheint wegen break nicht.")
