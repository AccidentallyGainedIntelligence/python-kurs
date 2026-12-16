"""Kapitel 02 · Praxis 2: Variablentausch ohne Hilfsvariable und letzte Ziffer (% 10)."""

# Variablentausch in einer Zeile per Mehrfachzuweisung
a = 9
b = 23
print(f"Vorher:  a = {a}, b = {b}")

a, b = b, a
print(f"Nachher: a = {a}, b = {b}")

# Letzte Ziffer (Einerstelle) einer Ganzzahl über Modulo 10 bestimmen
c = 4827
letzte_ziffer = c % 10
print(f"Letzte Ziffer von {c}: {letzte_ziffer}")
