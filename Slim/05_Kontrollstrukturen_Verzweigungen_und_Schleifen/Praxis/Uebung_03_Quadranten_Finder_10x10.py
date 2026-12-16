"""Kapitel 05 – Übung: Quadranten-Zuordnung im 10x10-Koordinatensystem. (Slim)."""


def finde_quadrant(x: int, y: int) -> str:
    if not (0 <= x <= 10 and 0 <= y <= 10):
        return "Außerhalb des 10x10-Feldes"

    if x == 5 and y == 5:
        return "Mitte"

    if x < 5 and y >= 5:
        return "Quadrant 1 (Oben Links)"

    if x >= 5 and y >= 5:
        return "Quadrant 2 (Oben Rechts)"

    if x < 5 and y < 5:
        return "Quadrant 3 (Unten Links)"

    return "Quadrant 4 (Unten Rechts)"


x = 3
y = 8
print(f"Punkt ({x}, {y}) -> {finde_quadrant(x, y)}")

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
