"""
Kapitel 06 – Vertiefung: Truthy-Werte zählen und Falsy-Werte herausfiltern.

Aufgabe:
Eine gemischte Liste mit verschiedenen Datentypen auswerten:
data = [0, "", None, "Python", 2.71, [], {}, [10, 20], False, True, set()]
1. Alle Werte ausgeben, die in Python als truthy (wahr) gelten, und ihre Anzahl zählen.
2. Mit einer List Comprehension eine bereinigte Liste ohne falsy-Werte erzeugen.
"""

# Praxisbeispiel: Wie beim Bereinigen von Formular- oder API-Daten vor dem Speichern in
# einer Datenbank: Leere Strings (""), fehlende Felder (None) oder leere Listen ([])
# gelten als falsy und werden in einem Schritt aussortiert.

data = [0, "", None, "Python", 2.71, [], {}, [10, 20], False, True, set()]

# --- Schritt 1 & 2: Alle truthy-Elemente ausgeben und zählen ---
anzahl_truthy = 0
print("Gefundene truthy-Elemente:")
for element in data:
    # In Python prüft "if element:" automatisch, ob das Element truthy ist
    if element:
        print(f" - {repr(element)} (Typ: {type(element).__name__})")
        anzahl_truthy += 1

print("Anzahl aller truthy-Werte:", anzahl_truthy)

# --- Schritt 3: Alle falsy-Werte per List Comprehension entfernen ---
# Behält nur Elemente, für die "if element" wahr (truthy) ist
bereinigte_daten = [element for element in data if element]
print("Bereinigte Liste (nur truthy):", bereinigte_daten)
