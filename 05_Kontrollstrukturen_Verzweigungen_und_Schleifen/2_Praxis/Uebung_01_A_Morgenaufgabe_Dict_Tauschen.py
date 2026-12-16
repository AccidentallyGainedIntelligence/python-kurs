"""Kapitel 05 – Übung 1: Schlüssel und Werte in einem Dictionary vertauschen."""

d = {"x": 10, "y": 20, "z": 30}

# Lösung 1: Klassische for-Schleife über d.items()
vertauscht = {}
for schluessel, wert in d.items():
    vertauscht[wert] = schluessel

print("Original:  ", d)
print("Vertauscht:", vertauscht)

# Lösung 2: Kompakte Alternative als Dictionary Comprehension
vertauscht_kurz = {wert: schluessel for schluessel, wert in d.items()}
print("Kurzform:  ", vertauscht_kurz)
