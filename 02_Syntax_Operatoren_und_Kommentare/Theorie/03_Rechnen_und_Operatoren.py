"""
Kapitel 02 – Grundlagen: Rechnen mit Python, Operatoren und Praxisbeispiel (Sekunden).

Zeigt alle 7 arithmetischen Operatoren, die Sekunden-Umrechnung und die
Operatorenrangfolge (Klammer vor Potenz vor Punkt vor Strich).
"""

# ------------------------------------------------------------------------------
# 1. Die 7 arithmetischen Operatoren
# ------------------------------------------------------------------------------
x = 19
y = 35

print("Addition (+):", x + y)
print("Subtraktion (-):", y - x)
print("Multiplikation (*):", x * y)
print("Division (/):", x / y)              # Ergebnis ist IMMER float (Kommazahl)
print("20 / 10 ergibt auch float:", 20 / 10)

# Python-spezifisch: Ganzzahldivision (//) schneidet Nachkommastellen ab (rundet NICHT)
print("Ganzzahldivision (19 // 35):", x // y)
print("Ganzzahldivision (20 // 10):", 20 // 10)

# Potenzierung (** = "hoch")
print("Potenzierung (19 ** 2):", x ** 2)

# Modulo (% = Rest der Division): 19 passt 1-mal in 35, Rest = 35 - 19 = 16
print("Modulo (35 % 19):", y % x)

# ------------------------------------------------------------------------------
# 2. Praxisbeispiel: Sekunden in Stunden, Minuten und Restsekunden umrechnen
# ------------------------------------------------------------------------------
# Konstanten (feste Werte, die sich nicht ändern) schreibt man groß:
SEKUNDEN_PRO_STUNDE = 3600
SEKUNDEN_PRO_MINUTE = 60

gesamt_sekunden = 95420

stunden = gesamt_sekunden // SEKUNDEN_PRO_STUNDE
rest_sekunden = gesamt_sekunden - (stunden * SEKUNDEN_PRO_STUNDE)
minuten = rest_sekunden // SEKUNDEN_PRO_MINUTE
sekunden = rest_sekunden % SEKUNDEN_PRO_MINUTE

print(f"\n{gesamt_sekunden} Sekunden = {stunden} Std., {minuten} Min., {sekunden} Sek.")

# ------------------------------------------------------------------------------
# 3. Operatorenrangfolge (Klammer -> Potenz -> Punkt -> Strich)
# ------------------------------------------------------------------------------
# Achtung bei Potenzen: ** wird von RECHTS nach LINKS gerechnet!
# 4 ** 2 ** 4 = 4 ** (2 ** 4) = 4 ** 16 = 4.294.967.296
ergebnis = 4 ** 2 ** 4 + (2 + 3) * 3 + (7 // 3) + 4 ** 2
print("\nOperatorenrangfolge Ergebnis:", ergebnis)
