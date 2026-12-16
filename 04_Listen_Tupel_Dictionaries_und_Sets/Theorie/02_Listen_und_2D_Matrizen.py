"""
Kapitel 04 – Grundlagen: Sammlungs-Datentypen, Listen (list) und 2D-/3D-Matrizen.

Überblick der vier Sammlungen in Python:
- list       [...]       geordnet, veränderbar (mutable), Duplikate erlaubt
- tuple      (...)       geordnet, unveränderbar (immutable), Duplikate erlaubt
- dict       {k: v}      geordnet (ab Python 3.7), Schlüssel-Wert-Paare
- set        {...}       ungeordnet, keine Duplikate

Zugriff bei Listen erfolgt über den Index:
- erstes Element: Index 0
- letztes Element: Index -1 (oder len(liste) - 1)
"""

# 1. Die vier Sammlungen im Überblick
listen = [1, 1.5, "1", True]
tuples = (1, 1.5, "1", True)
dictionaries = {"Name": "Ben Utzer", "Alter": 25}
sets = {1, 1, 2, 2, 3, 3, "4"}  # Duplikate werden automatisch entfernt
print("Überblick:", listen, tuples, dictionaries, sets)

# 2. Listen erstellen und verändern
leere_liste = []
buchstaben = list("abcd")  # String in Liste aus Einzelzeichen umwandeln
liste_mit_rechnungen = [1, 2, 9 / 3]
print("\nLeere Liste:", leere_liste, "| list('abcd'):", buchstaben, "| Rechnungen:", liste_mit_rechnungen)

liste = [1, 1.5, True, False, "Hallo"]
print("Index 1 vor Änderung:", liste[1])
liste[1] = "Spaß"  # Elemente lassen sich jederzeit ersetzen
print("Liste nach Änderung:", liste)

# 3. 2D-Liste (Matrix / Tabelle: Zeilen und Spalten -> matrix[zeile][spalte])
matrix = [
    [1, 2, 3],  # Zeile 0
    [4, 5, 6],  # Zeile 1
    [7, 8, 9],  # Zeile 2
]
print("\nErste Zeile matrix[0]:", matrix[0])
print("Mitte der Matrix matrix[1][1]:", matrix[1][1])  # 5

gesamt = 0
for zeile in matrix:
    gesamt += sum(zeile)
print("Gesamtsumme der 3x3-Matrix:", gesamt)  # 45

# 4. 3D-Liste (pro Dimension ein Paar eckige Klammern)
liste3d = [
    [[1, 2], [3, 4]],
    [[5, 6], [7, 8]],
]
print("\n3D-Ebene 0:", liste3d[0])
print("3D-Ebene 0, Zeile 0:", liste3d[0][0])
print("3D-Einzelwert [0][0][0]:", liste3d[0][0][0])  # 1
