"""Kapitel 03 – Grundlagen: Mathe, Vergleiche, In-Place-Operatoren und Text-Operationen. (Slim)."""


x = 8
print("Gleichheit (x == 10):     ", x == 10)
print("Ungleichheit (x != 10):   ", x != 10)
print("Größer als (x > 5):       ", x > 5)
print("Kleiner als (x < 8):      ", x < 8)
print("Größer gleich (x >= 8):   ", x >= 8)
print("Kleiner gleich (x <= 8):  ", x <= 8)

print("\nIn-Place-Operatoren:")
x = x + 1
x += 1
print("Nach +1 und += 1:", x)

x -= 1
x *= 2
x /= 2
print("Nach -= 1, *= 2, /= 2:", x, type(x))

print("\nTyp von 10 / 3:", type(10 / 3))

ergebnis = 1 + 2 * 3 / 4 * 100 - 12 + 2.0
print("Mit float in der Rechnung:", ergebnis, type(ergebnis))
print("Zurück als Ganzzahl int():", int(ergebnis))

zahl = 3
text = "Hallo"

print("\nText-Operationen:")
print("String-Verkettung (+):", text + " " + text)
print("String-Wiederholung (*):", text * zahl)

print('\n"hallo" > "apfel":', "hallo" > "apfel")
print('ASCII-Nummer von "c":', ord("c"))
print('Hex "0xab" als int:', int("0xab", 16))
print("int 171 als Hex:", hex(171))
