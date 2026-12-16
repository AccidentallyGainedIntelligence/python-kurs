"""Kapitel 03 – Grundlagen: Variablen, dynamische Typisierung und PEP 8 (Namensregeln). (Slim)."""


name = "wert"
print(name, type(name))

name = 12
print(name, type(name))

z = 1
z += 1
print("z nach Initialisierung und += 1:", z)

meine_variable = 10
a1 = 1


a, b, c, d = 1, 2, 3, 4
print("Mehrere Variablen:", a, b, c, d)

a, b = b, a
print("Nach dem Tausch (a, b):", a, b)
