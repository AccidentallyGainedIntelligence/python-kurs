"""
Kapitel 05 – Übung: Quadranten-Zuordnung im 10x10-Koordinatensystem.

Aufgabe:
Für einen Punkt (x, y) in einem 10x10-Koordinatensystem (Wertebereich 0 bis 10
auf beiden Achsen) bestimmen, in welchem der vier Quadranten er liegt:

10
|  1 |  2
|____|____
|  3 |  4
|____|____ 10

Quadrant 1: oben links
Quadrant 2: oben rechts
Quadrant 3: unten links
Quadrant 4: unten rechts

Grenzregeln:
- Ein Wert genau auf der Mittellinie (5) zählt bereits zur oberen bzw. rechten Hälfte.
- Der Mittelpunkt (x = 5 und y = 5) gibt statt eines Quadranten "Mitte" zurück.
"""


# Praxisbeispiel: Klick- oder Berührungserkennung auf einer digitalen Karte, einem Touchscreen-Steuerfeld oder einer
# 2D-Spielfläche – das Programm ermittelt aus den (x, y)-Koordinaten, welcher Bereich angeklickt wurde.
# Auch die Bereichsprüfung (0 bis 10) und klare Grenzregeln (x == 5, y == 5) sind in echten UI-Systemen Pflicht,
# damit Eingaben außerhalb der Fläche abgefangen und Klicks genau auf Trennlinien eindeutig zugeordnet werden.

# Funktion definieren: erwartet zwei ganze Zahlen (int) für x und y und gibt einen Text (str) zurück.
# Die Angaben ": int" und "-> str" sind Typ-Hinweise für bessere Lesbarkeit.
def finde_quadrant(x: int, y: int) -> str:
    # Zuerst prüfen, ob der Punkt überhaupt im gültigen 10x10-Feld (0 bis 10 auf beiden Achsen) liegt.
    # Der verkettete Vergleich "0 <= x <= 10" prüft gleichzeitig "0 <= x und x <= 10".
    # Durch "not (...)" greift der Zweig genau dann, wenn mindestens eine Koordinate außerhalb liegt.
    if not (0 <= x <= 10 and 0 <= y <= 10):
        return "Außerhalb des 10x10-Feldes"

    # Sonderfall zuerst prüfen: Liegt der Punkt genau auf (5, 5), beendet return die Funktion sofort mit "Mitte".
    # Das muss vor den Quadranten-Prüfungen stehen, weil x >= 5 und y >= 5 sonst Quadrant 2 liefern würde.
    if x == 5 and y == 5:
        return "Mitte"

    # Links (x < 5) und oben (y >= 5; Grenze 5 zählt bereits nach oben) -> Quadrant 1.
    if x < 5 and y >= 5:
        return "Quadrant 1 (Oben Links)"

    # Rechts (x >= 5; Grenze 5 zählt bereits nach rechts) und oben (y >= 5) -> Quadrant 2.
    if x >= 5 and y >= 5:
        return "Quadrant 2 (Oben Rechts)"

    # Links (x < 5) und unten (y < 5) -> Quadrant 3.
    if x < 5 and y < 5:
        return "Quadrant 3 (Unten Links)"

    # Alle anderen gültigen Fälle sind bereits abgedeckt; übrig bleibt nur rechts (x >= 5) und unten (y < 5).
    return "Quadrant 4 (Unten Rechts)"


# Beispiel-Testfall:
x = 3
y = 8
# f-String: Ausdrücke in geschweiften Klammern {} werden direkt ausgewertet und in den Text eingesetzt.
print(f"Punkt ({x}, {y}) -> {finde_quadrant(x, y)}")  # Erwartet: Oben Links / Quadrant 1

# Liste aus Tupeln (feste Koordinatenpaare), um alle Quadranten und die Grenzwerte systematisch zu testen:
testpunkte = [
    (2, 8),   # Quadrant 1 (Oben Links)
    (8, 7),   # Quadrant 2 (Oben Rechts)
    (2, 3),   # Quadrant 3 (Unten Links)
    (8, 2),   # Quadrant 4 (Unten Rechts)
    (5, 5),   # Mitte
    (5, 3),   # Grenze x=5 -> rechts, y=3 -> unten -> Quadrant 4
    (3, 5),   # Grenze y=5 -> oben, x=3 -> links -> Quadrant 1
]
print("\nAlle Testfälle:")
# Bei jedem Schleifendurchlauf wird ein Tupel direkt in zwei Variablen (px und py) entpackt.
for px, py in testpunkte:
    # ":2d" formatiert eine ganze Zahl rechtsbündig auf mindestens 2 Zeichen Breite, damit die Spalten bündig stehen.
    print(f"  ({px:2d}, {py:2d}) -> {finde_quadrant(px, py)}")
