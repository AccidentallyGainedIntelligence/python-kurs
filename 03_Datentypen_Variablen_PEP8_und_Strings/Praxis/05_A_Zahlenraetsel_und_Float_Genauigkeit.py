"""Kapitel 03 · Praxis 5: Zahlenrätsel und Fließkomma-Genauigkeit (IEEE 754)."""

# Zahlenrätsel: ((x * 2) + 10) / 2 - x ergibt immer 5.0
startzahl = 27
ergebnis = startzahl * 2
ergebnis += 10
ergebnis /= 2
ergebnis -= startzahl
print(f"Zahlenrätsel mit Startzahl {startzahl} -> Ergebnis: {ergebnis} (immer 5.0!)")

# Fließkomma-Ungenauigkeit in Binärdarstellung und Rundung mit round()
print("\n0.1 + 0.2 + 0.3 =", 0.1 + 0.2 + 0.3)
print("Sauber gerundet mit round(..., 2):", round(0.1 + 0.2 + 0.3, 2))
