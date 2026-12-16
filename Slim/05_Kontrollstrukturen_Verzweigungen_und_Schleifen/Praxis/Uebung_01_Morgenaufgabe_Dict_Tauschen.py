"""Kapitel 05 – Übung: Schlüssel und Werte in einem Dictionary vertauschen. (Slim)."""


d = {"x": 10, "y": 20, "z": 30}

vertauscht = {}

for schluessel, wert in d.items():
    vertauscht[wert] = schluessel

print("Original:  ", d)
print("Vertauscht:", vertauscht)

vertauscht_kurz = {wert: schluessel for schluessel, wert in d.items()}
print("Kurzform:  ", vertauscht_kurz)
