"""Kapitel 05 – Grundlagen: while-Schleifen, break und continue. (Slim)."""


zaehler = 5
print("Countdown:")
while zaehler > 0:
    print(zaehler, end=" ")
    zaehler -= 1
print("Start!")

print("\nUngerade Zahlen von 1 bis 10 (mit continue):")
for zahl in range(1, 11):
    if zahl % 2 == 0:
        continue
    print(zahl, end=" ")
print()

zahlen = [4, 8, 15, 16, 23, 42]
gesucht = 16

print("\nSuche mit break:")
for z in zahlen:
    if z == gesucht:
        print(f"Gefunden: {z} – Schleife wird beendet.")
        break
    print(f"Geprüft: {z}")
