"""Kapitel 05 – Übung 3: Quadranten-Zuordnung im 10x10-Koordinatensystem."""


def finde_quadrant(x: int, y: int) -> str:
    # 1. Bereichsprüfung: Liegt der Punkt im gültigen 10x10-Feld?
    if not (0 <= x <= 10 and 0 <= y <= 10):
        return "Außerhalb des 10x10-Feldes"

    # 2. Sonderfall Mittelpunkt zuerst abfangen
    if x == 5 and y == 5:
        return "Mitte"

    # 3. Vier Quadranten mit eindeutigen Grenzregeln (5 zählt nach oben/rechts)
    if x < 5 and y >= 5:
        return "Quadrant 1 (Oben Links)"
    if x >= 5 and y >= 5:
        return "Quadrant 2 (Oben Rechts)"
    if x < 5 and y < 5:
        return "Quadrant 3 (Unten Links)"

    return "Quadrant 4 (Unten Rechts)"


# Einzelner Beispiel-Testfall
x = 3
y = 8
print(f"Punkt ({x}, {y}) -> {finde_quadrant(x, y)}")

# Systematische Prüfung aller Quadranten und Grenzwerte
testpunkte = [
    (2, 8),
    (8, 7),
    (2, 3),
    (8, 2),
    (5, 5),
    (5, 3),
    (3, 5),
]
print("\nAlle Testfälle:")
for px, py in testpunkte:
    print(f"  ({px:2d}, {py:2d}) -> {finde_quadrant(px, py)}")
