"""Kapitel 02 – Praxisaufgabe: Summe von 1 bis n und Paritätsprüfung. (Slim)."""


n = 7

summe = (n * (n + 1)) // 2

print(f"Summe von 1 bis {n}: {summe}")

print(f"Gerade (0) oder ungerade (1) für n={n}:", n % 2)
