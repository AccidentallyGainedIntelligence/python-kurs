"""
Kapitel 06 – Praxisaufgabe: Primzahlprüfung für eine einzelne Ganzzahl.

Aufgabe:
Eine ganze Zahl über input() einlesen, robust auf Zahleneingabe prüfen und
ermitteln, ob es sich um eine Primzahl handelt.
"""

# Praxisbeispiel: Primzahlprüfungen sind die mathematische Grundlage von RSA-Schlüsseln
# für HTTPS-Webseiten, SSH-Zugänge und digitale Signaturen.

eingabe = input("Bitte eine ganze Zahl eingeben: ").strip()

try:
    zahl = int(eingabe)
except ValueError:
    print("Ungültige Eingabe – bitte eine ganze Zahl eingeben.")
else:
    # Zahlen kleiner als 2 (also 1, 0 und negative Zahlen) sind per Definition keine Primzahlen
    if zahl < 2:
        ist_prim = False
    else:
        ist_prim = True
        # Es genügt, Teiler bis einschließlich zur Quadratwurzel (zahl ** 0.5) zu prüfen
        for teiler in range(2, int(zahl ** 0.5) + 1):
            if zahl % teiler == 0:
                ist_prim = False
                break  # Sobald ein Teiler gefunden ist, kann die Prüfung sofort abbrechen

    if ist_prim:
        print(f"{zahl} ist eine Primzahl.")
    else:
        print(f"{zahl} ist KEINE Primzahl.")
