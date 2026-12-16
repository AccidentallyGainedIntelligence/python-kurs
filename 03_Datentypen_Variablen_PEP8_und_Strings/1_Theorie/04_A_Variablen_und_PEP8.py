"""Kapitel 03 · Theorie 4: Variablen, dynamische Typisierung und PEP-8-Namensregeln."""

# Initialisierung und dynamischer Typwechsel zur Laufzeit
name = "wert"
print(name, type(name))

name = 12
print(name, type(name))

# In-Place-Operatoren setzen eine vorherige Initialisierung voraus
z = 1
z += 1
print("z nach Initialisierung und += 1:", z)

# Gültige Variablennamen nach PEP 8 (snake_case)
meine_variable = 10
a1 = 1

# Mehrfachzuweisung und direkter Variablentausch
a, b, c, d = 1, 2, 3, 4
print("Mehrere Variablen:", a, b, c, d)

a, b = b, a
print("Nach dem Tausch (a, b):", a, b)
