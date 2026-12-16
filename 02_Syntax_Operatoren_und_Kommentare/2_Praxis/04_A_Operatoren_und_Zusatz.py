"""Kapitel 02 · Praxis 4: Arithmetische Operatoren, Punktestand, Durchschnitt und Zeitumrechnung."""

# Teil 1: Alle 7 arithmetischen Operatoren an x = 14 und y = 3
x = 14
y = 3
print("=== Teil 1: Operatoren ===")
print("Addition (+):", x + y)
print("Subtraktion (-):", x - y)
print("Multiplikation (*):", x * y)
print("Division (/):", x / y)
print("Ganzzahlige Division (//):", x // y)
print("Modulo (%):", x % y)
print("Potenz (**):", x ** y)

# Teil 2: Punktestand schrittweise mit += erhöhen
print("\n=== Teil 2: Punktestand ===")
punktestand = 0
punktestand += 15
print("Nach +15:", punktestand)
punktestand += 25
print("Nach +25:", punktestand)
punktestand += 8
print("Nach +8:", punktestand)

# Teil 3: Notendurchschnitt berechnen und auf 2 Nachkommastellen runden
print("\n=== Teil 3: Notendurchschnitt ===")
note1 = 2.0
note2 = 1.3
note3 = 2.7
mittelwert = (note1 + note2 + note3) / 3
print("Notendurchschnitt:", round(mittelwert, 2))

# Teil 4: Tage in Minuten umrechnen
print("\n=== Teil 4: Tage in Minuten ===")
tage = 5
minuten = tage * 24 * 60
print(f"{tage} Tage entsprechen genau {minuten} Minuten.")
