"""Kapitel 06 – Vertiefung: Truthy-Werte zählen und Falsy-Werte herausfiltern. (Slim)."""


data = [0, "", None, "Python", 2.71, [], {}, [10, 20], False, True, set()]

anzahl_truthy = 0
print("Gefundene truthy-Elemente:")
for element in data:
    if element:
        print(f" - {repr(element)} (Typ: {type(element).__name__})")
        anzahl_truthy += 1

print("Anzahl aller truthy-Werte:", anzahl_truthy)

bereinigte_daten = [element for element in data if element]
print("Bereinigte Liste (nur truthy):", bereinigte_daten)
