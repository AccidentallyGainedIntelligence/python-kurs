"""Kapitel 02 – Praxisaufgabe: Variablentausch und letzte Ziffer einer Ganzzahl. (Slim)."""


a = 9
b = 23
print(f"Vorher:  a = {a}, b = {b}")

a, b = b, a
print(f"Nachher: a = {a}, b = {b}")

c = 4827
letzte_ziffer = c % 10
print(f"Letzte Ziffer von {c}: {letzte_ziffer}")
