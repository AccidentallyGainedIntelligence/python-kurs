"""
Kapitel 03 – Praxisaufgabe: Temperatur-Umrechnung (Celsius in Fahrenheit) und Speichergrößen.

Aufgabe:
- Eine Temperatur in Grad Celsius in Grad Fahrenheit umrechnen.
- Eine Speichergröße in Kilobyte sowohl dezimal (MB, Basis 1000) als auch
  binär (MiB, Basis 1024) umrechnen und gerundet ausgeben.

IDE-Tipp:
In VS Code lässt sich eine Variable überall gleichzeitig umbenennen, indem man
den Cursor auf den Namen setzt und F2 drückt (oder Rechtsklick -> „Rename Symbol“).
"""

# ------------------------------------------------------------------------------
# Teil 1: Grad Celsius in Grad Fahrenheit umrechnen
# Formel: Fahrenheit = (Celsius * 9 / 5) + 32
# Praxisbeispiel: Einheitenumrechnungen laufen in Wetter-Apps, Smart-Home-Thermostaten und
# Bordcomputern im Auto, sobald Benutzer zwischen °C und °F umschalten.
# ------------------------------------------------------------------------------
# Ausgangstemperatur als Kommazahl (float) mit Punkt statt Komma speichern.
grad_in_celsius = 24.0
# Zuerst wird (grad_in_celsius * 9 / 5) berechnet, dann 32 addiert.
# round(..., 2) rundet das Ergebnis auf 2 Nachkommastellen.
grad_in_fahrenheit = round((grad_in_celsius * 9 / 5) + 32, 2)
# Der f-String (f"...") setzt beide Zahlenwerte direkt in den Ausgabetext ein.
print(f"{grad_in_celsius} °C entsprechen {grad_in_fahrenheit} °F")

# ------------------------------------------------------------------------------
# Teil 2: Speicher umrechnen (dezimal MB vs. binär MiB)
# - MB  (Megabyte, Dezimal / 1000er-System):   1 MB  = 1000 KB
# - MiB (Mebibyte, Binär / 1024er-System):     1 MiB = 1024 KiB
# Praxisbeispiel: Genau dieser Unterschied (1000 vs. 1024) erklärt, warum eine neu gekaufte
# 1-TB-Festplatte (dezimal) unter Windows im Explorer nur rund 931 GiB (binär) anzeigt.
# ------------------------------------------------------------------------------
# Unterstriche in großen Zahlen (18_250_000) sind in Python eine reine Lesehilfe für Menschen.
# Python ignoriert sie beim Rechnen und speichert ganz normal die Ganzzahl (int) 18250000.
speicher_in_KB = 18_250_000

# Einfache Division (/) liefert immer eine Kommazahl (float):
# Dezimal (Basis 1000) für Megabyte (MB), binär (Basis 1024) für Mebibyte (MiB).
speicher_in_MB = speicher_in_KB / 1000
speicher_in_MiB = speicher_in_KB / 1024

# {speicher_in_KB:,} formatiert die Zahl mit englischen Tausender-Kommas ("14,500,000").
# .replace(",", ".") tauscht danach jedes Komma gegen einen deutschen Tausender-Punkt ("14.500.000").
print(f"\nSpeicher: {speicher_in_KB:,} KB".replace(",", "."))
# Beide umgerechneten Werte mit round(..., 2) auf 2 Nachkommastellen gerundet ausgeben.
print(f"-> in MB  (÷ 1000): {round(speicher_in_MB, 2)} MB")
print(f"-> in MiB (÷ 1024): {round(speicher_in_MiB, 2)} MiB")
