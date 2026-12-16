"""
Kapitel 03 – Grundlagen: Mathe, Vergleiche, In-Place-Operatoren und Text-Operationen.

Zeigt Vergleichsoperatoren (ergeben immer bool), Kurzformen (+=, -=, *=, /=),
automatische float-Aufwertung, String-Operationen sowie ASCII/Hex-Umwandlung.
"""

# ------------------------------------------------------------------------------
# 1. Vergleichsoperatoren (Ergebnis ist IMMER True oder False)
# ------------------------------------------------------------------------------
x = 8
print("Gleichheit (x == 10):     ", x == 10)  # False
print("Ungleichheit (x != 10):   ", x != 10)  # True
print("Größer als (x > 5):       ", x > 5)    # True
print("Kleiner als (x < 8):      ", x < 8)    # False
print("Größer gleich (x >= 8):   ", x >= 8)   # True
print("Kleiner gleich (x <= 8):  ", x <= 8)   # True

# ------------------------------------------------------------------------------
# 2. In-Place-Operatoren (Kurzformen zum Aktualisieren einer Variable)
# ------------------------------------------------------------------------------
print("\nIn-Place-Operatoren:")
x = x + 1   # Langform: erst Wert holen, + 1 rechnen, wieder speichern
x += 1      # Kurzform: macht exakt dasselbe!
print("Nach +1 und += 1:", x)

x -= 1      # Kurzform für: x = x - 1
x *= 2      # Kurzform für: x = x * 2
x /= 2      # Kurzform für: x = x / 2 (Division macht aus x einen float!)
print("Nach -= 1, *= 2, /= 2:", x, type(x))

# ------------------------------------------------------------------------------
# 3. Besonderheiten: Division & float-Aufwertung
# ------------------------------------------------------------------------------
# Normale Division (/) ergibt IMMER float – auch bei glattem Ergebnis:
print("\nTyp von 10 / 3:", type(10 / 3))
# Division durch 0 ist verboten: 1 / 0 -> ZeroDivisionError

# Sobald irgendwo in einer Rechnung ein float steckt, wird das Gesamtergebnis float:
ergebnis = 1 + 2 * 3 / 4 * 100 - 12 + 2.0
print("Mit float in der Rechnung:", ergebnis, type(ergebnis))
print("Zurück als Ganzzahl int():", int(ergebnis))

# ------------------------------------------------------------------------------
# 4. Was geht mit Text (str) und Zahlen – und was nicht?
# ------------------------------------------------------------------------------
zahl = 3
text = "Hallo"

print("\nText-Operationen:")
print("String-Verkettung (+):", text + " " + text)  # Geht!
print("String-Wiederholung (*):", text * zahl)      # Geht! (nur mit int)
# Nicht erlaubt (führen zu TypeError):
# text + zahl      -> Text + Zahl geht nicht
# text * 1.1       -> Text * Kommazahl geht nicht
# text / zahl      -> Text teilen geht nicht

# ------------------------------------------------------------------------------
# 5. Lexikografischer Vergleich, ASCII-Code (ord) und Hexadezimal (hex)
# ------------------------------------------------------------------------------
# Texte werden alphabetisch anhand ihrer ASCII-Zahlen verglichen ("h" > "a"):
print('\n"hallo" > "apfel":', "hallo" > "apfel")
print('ASCII-Nummer von "c":', ord("c"))        # 99
print('Hex "0xab" als int:', int("0xab", 16))   # 171
print("int 171 als Hex:", hex(171))             # 0xab
