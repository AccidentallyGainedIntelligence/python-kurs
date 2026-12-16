"""Kapitel 02 · Theorie 3: Arithmetische Operatoren, Sekunden-Umrechnung und Rangfolge."""

# Die 7 arithmetischen Operatoren
x = 19
y = 35

print("Addition (+):", x + y)
print("Subtraktion (-):", y - x)
print("Multiplikation (*):", x * y)
print("Division (/):", x / y)
print("20 / 10 ergibt auch float:", 20 / 10)
print("Ganzzahldivision (19 // 35):", x // y)
print("Ganzzahldivision (20 // 10):", 20 // 10)
print("Potenzierung (19 ** 2):", x ** 2)
print("Modulo (35 % 19):", y % x)

# Praxisbeispiel: Sekunden in Stunden, Minuten und Restsekunden umrechnen
SEKUNDEN_PRO_STUNDE = 3600
SEKUNDEN_PRO_MINUTE = 60

gesamt_sekunden = 95420

stunden = gesamt_sekunden // SEKUNDEN_PRO_STUNDE
rest_sekunden = gesamt_sekunden - (stunden * SEKUNDEN_PRO_STUNDE)
minuten = rest_sekunden // SEKUNDEN_PRO_MINUTE
sekunden = rest_sekunden % SEKUNDEN_PRO_MINUTE

print(f"\n{gesamt_sekunden} Sekunden = {stunden} Std., {minuten} Min., {sekunden} Sek.")

# Operatorenrangfolge (Klammer -> Potenz von rechts nach links -> Punkt -> Strich)
ergebnis = 4 ** 2 ** 4 + (2 + 3) * 3 + (7 // 3) + 4 ** 2
print("\nOperatorenrangfolge Ergebnis:", ergebnis)
