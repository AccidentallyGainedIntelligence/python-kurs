"""Kapitel 06 – Vertiefung 7: Truthy-Werte zählen und Falsy-Werte herausfiltern."""

data = [0, "", None, "Python", 2.71, [], {}, [10, 20], False, True, set()]

# Schritt 1 & 2: Alle truthy-Elemente mit ihrem Datentyp ausgeben und zählen
anzahl_truthy = 0
print("Gefundene truthy-Elemente:")
for element in data:
    if element:
        print(f" - {repr(element)} (Typ: {type(element).__name__})")
        anzahl_truthy += 1

print("Anzahl aller truthy-Werte:", anzahl_truthy)

# Schritt 3: Alle falsy-Werte per List Comprehension aus der Liste entfernen
bereinigte_daten = [element for element in data if element]
print("Bereinigte Liste (nur truthy):", bereinigte_daten)
