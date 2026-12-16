"""
Kapitel 05 – Grundlagen: while-Schleifen, break und continue.

- while bedingung: wiederholt einen Block, SOLANGE die Bedingung True ist.
  Ideal, wenn vorab nicht feststeht, wie viele Durchläufe nötig sind (z. B. Benutzereingaben).
- break:    beendet die Schleife sofort komplett.
- continue: überspringt den Rest des aktuellen Durchlaufs und startet direkt den nächsten.
"""

# 1. Einfacher Countdown mit while
zaehler = 5
print("Countdown:")
while zaehler > 0:
    print(zaehler, end=" ")
    zaehler -= 1  # wichtig, sonst entsteht eine Endlosschleife!
print("Start!")

# 2. continue: bestimmte Werte überspringen (hier: nur ungerade Zahlen ausgeben)
print("\nUngerade Zahlen von 1 bis 10 (mit continue):")
for zahl in range(1, 11):
    if zahl % 2 == 0:
        continue
    print(zahl, end=" ")
print()

# 3. break: Schleife abbrechen, sobald ein Ziel gefunden wurde
zahlen = [4, 8, 15, 16, 23, 42]
gesucht = 16

print("\nSuche mit break:")
for z in zahlen:
    if z == gesucht:
        print(f"Gefunden: {z} – Schleife wird beendet.")
        break
    print(f"Geprüft: {z}")
