"""Kapitel 06 – Praxis 6: Primzahlprüfung für eine einzelne Ganzzahl."""

eingabe = input("Bitte eine ganze Zahl eingeben: ").strip()

# Eingabe per try/except absichern; Berechnung folgt nur im fehlerfreien else-Zweig
try:
    zahl = int(eingabe)
except ValueError:
    print("Ungültige Eingabe – bitte eine ganze Zahl eingeben.")
else:
    if zahl < 2:
        ist_prim = False
    else:
        ist_prim = True
        # Teiler bis einschließlich der Quadratwurzel prüfen und beim ersten Fund abbrechen
        for teiler in range(2, int(zahl ** 0.5) + 1):
            if zahl % teiler == 0:
                ist_prim = False
                break

    if ist_prim:
        print(f"{zahl} ist eine Primzahl.")
    else:
        print(f"{zahl} ist KEINE Primzahl.")
