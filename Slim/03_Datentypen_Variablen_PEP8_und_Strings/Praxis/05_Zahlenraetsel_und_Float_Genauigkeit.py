"""Kapitel 03 – Praxisaufgabe: Zahlenrätsel und Fließkomma-Genauigkeit. (Slim)."""


startzahl = 27
ergebnis = startzahl * 2
ergebnis += 10
ergebnis /= 2
ergebnis -= startzahl
print(f"Zahlenrätsel mit Startzahl {startzahl} -> Ergebnis: {ergebnis} (immer 5.0!)")

print("\n0.1 + 0.2 + 0.3 =", 0.1 + 0.2 + 0.3)
print("Sauber gerundet mit round(..., 2):", round(0.1 + 0.2 + 0.3, 2))
