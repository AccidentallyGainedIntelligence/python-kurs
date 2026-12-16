"""Kapitel 03 · Theorie 3: NoneType und der besondere Wert None."""

# Variable explizit ohne Wert initialisieren
x = None
print("Wert:", x, "| Typ:", type(x))

# Identitäts- und Wertvergleiche mit None (empfohlen: is None)
print("x is None: ", x is None)
print("x == None: ", x == None)
print("x == False:", x == False)
print("x == 0:    ", x == 0)
print('x == "":   ', x == "")
