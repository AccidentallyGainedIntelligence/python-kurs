"""Kapitel 06 – Praxisaufgabe: Primzahlprüfung für eine einzelne Ganzzahl. (Slim)."""


eingabe = input("Bitte eine ganze Zahl eingeben: ").strip()

try:
    zahl = int(eingabe)
except ValueError:
    print("Ungültige Eingabe – bitte eine ganze Zahl eingeben.")
else:
    if zahl < 2:
        ist_prim = False
    else:
        ist_prim = True
        for teiler in range(2, int(zahl ** 0.5) + 1):
            if zahl % teiler == 0:
                ist_prim = False
                break

    if ist_prim:
        print(f"{zahl} ist eine Primzahl.")
    else:
        print(f"{zahl} ist KEINE Primzahl.")
