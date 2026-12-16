"""Kapitel 04 · Theorie 2: Sammlungs-Datentypen, Listen und 2D-/3D-Matrizen."""

# Die vier Sammlungs-Datentypen im Überblick
listen = [1, 1.5, "1", True]
tuples = (1, 1.5, "1", True)
dictionaries = {"Name": "Ben Utzer", "Alter": 25}
sets = {1, 1, 2, 2, 3, 3, "4"}
print("Überblick:", listen, tuples, dictionaries, sets)

# Listen anlegen und per Index verändern (mutable)
leere_liste = []
buchstaben = list("abcd")
liste_mit_rechnungen = [1, 2, 9 / 3]
print("\nLeere Liste:", leere_liste, "| list('abcd'):", buchstaben, "| Rechnungen:", liste_mit_rechnungen)

liste = [1, 1.5, True, False, "Hallo"]
print("Index 1 vor Änderung:", liste[1])
liste[1] = "Spaß"
print("Liste nach Änderung:", liste)

# 2D-Liste (Matrix): Zugriff per matrix[zeile][spalte] und Gesamtsumme
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9],
]
print("\nErste Zeile matrix[0]:", matrix[0])
print("Mitte der Matrix matrix[1][1]:", matrix[1][1])

gesamt = 0
for zeile in matrix:
    gesamt += sum(zeile)
print("Gesamtsumme der 3x3-Matrix:", gesamt)

# 3D-Liste: eine Klammer pro Dimension
liste3d = [
    [[1, 2], [3, 4]],
    [[5, 6], [7, 8]],
]
print("\n3D-Ebene 0:", liste3d[0])
print("3D-Ebene 0, Zeile 0:", liste3d[0][0])
print("3D-Einzelwert [0][0][0]:", liste3d[0][0][0])
