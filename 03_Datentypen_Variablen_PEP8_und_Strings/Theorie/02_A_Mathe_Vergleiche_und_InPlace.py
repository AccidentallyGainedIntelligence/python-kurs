"""Kapitel 03 · Theorie 2: Vergleiche, In-Place-Operatoren, float-Aufwertung und Text-Operationen."""

# Vergleichsoperatoren (liefern immer bool)
x = 8
print("Gleichheit (x == 10):     ", x == 10)
print("Ungleichheit (x != 10):   ", x != 10)
print("Größer als (x > 5):       ", x > 5)
print("Kleiner als (x < 8):      ", x < 8)
print("Größer gleich (x >= 8):   ", x >= 8)
print("Kleiner gleich (x <= 8):  ", x <= 8)

# In-Place-Operatoren zum Aktualisieren einer Variable
print("\nIn-Place-Operatoren:")
x = x + 1
x += 1
print("Nach +1 und += 1:", x)

x -= 1
x *= 2
x /= 2
print("Nach -= 1, *= 2, /= 2:", x, type(x))

# Division und automatische float-Aufwertung
print("\nTyp von 10 / 3:", type(10 / 3))
ergebnis = 1 + 2 * 3 / 4 * 100 - 12 + 2.0
print("Mit float in der Rechnung:", ergebnis, type(ergebnis))
print("Zurück als Ganzzahl int():", int(ergebnis))

# Erlaubte String-Operationen (+ und *)
zahl = 3
text = "Hallo"
print("\nText-Operationen:")
print("String-Verkettung (+):", text + " " + text)
print("String-Wiederholung (*):", text * zahl)

# Lexikografischer Vergleich, ASCII-Code (ord) und Hexadezimal (hex)
print('\n"hallo" > "apfel":', "hallo" > "apfel")
print('ASCII-Nummer von "c":', ord("c"))
print('Hex "0xab" als int:', int("0xab", 16))
print("int 171 als Hex:", hex(171))
