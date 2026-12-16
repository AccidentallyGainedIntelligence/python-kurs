"""Kapitel 02 · Praxis 1: Gaußsche Summenformel (1 bis n) und Paritätsprüfung."""

n = 7

# Gaußsche Summenformel mit Ganzzahldivision (//)
summe = (n * (n + 1)) // 2
print(f"Summe von 1 bis {n}: {summe}")

# Paritätsprüfung über Modulo 2: 0 = gerade, 1 = ungerade
print(f"Gerade (0) oder ungerade (1) für n={n}:", n % 2)
