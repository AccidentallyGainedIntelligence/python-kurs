"""Kapitel 03 · Praxis 2: Temperatur-Umrechnung (°C -> °F) und Speichergrößen (MB vs. MiB)."""

# Grad Celsius in Grad Fahrenheit umrechnen: (C * 9 / 5) + 32
grad_in_celsius = 24.0
grad_in_fahrenheit = round((grad_in_celsius * 9 / 5) + 32, 2)
print(f"{grad_in_celsius} °C entsprechen {grad_in_fahrenheit} °F")

# Speichergröße in KB sowohl dezimal (MB, ÷ 1000) als auch binär (MiB, ÷ 1024) berechnen
speicher_in_KB = 18_250_000
speicher_in_MB = speicher_in_KB / 1000
speicher_in_MiB = speicher_in_KB / 1024

print(f"\nSpeicher: {speicher_in_KB:,} KB".replace(",", "."))
print(f"-> in MB  (÷ 1000): {round(speicher_in_MB, 2)} MB")
print(f"-> in MiB (÷ 1024): {round(speicher_in_MiB, 2)} MiB")
