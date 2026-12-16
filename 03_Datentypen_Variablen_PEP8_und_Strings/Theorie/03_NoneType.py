"""
Kapitel 03 – Grundlagen: NoneType (der Wert None = "absichtlich nichts").

None wird benutzt, wenn eine Variable zwar existieren soll, aber ausdrücklich
noch KEINEN Wert hat (entspricht "null" in Sprachen wie Java oder C).
"""

# Variable explizit mit "nichts" initialisieren
x = None
print("Wert:", x, "| Typ:", type(x))

# Nur None ist gleich None – NICHT False, NICHT 0 und NICHT leerer Text ""!
print("x is None: ", x is None)   # True  (empfohlene Schreibweise in Python)
print("x == None: ", x == None)   # True
print("x == False:", x == False)  # False
print("x == 0:    ", x == 0)      # False
print('x == "":   ', x == "")     # False

# Mit None darf man NICHT rechnen (würde einen TypeError auslösen):
# print(x * 1)  # Fehler!
