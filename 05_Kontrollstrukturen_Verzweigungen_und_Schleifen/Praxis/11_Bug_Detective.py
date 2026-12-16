"""
Kapitel 05 – Praxisaufgabe: Fehlersuche an einer quadratischen Diagonalen-Matrix.

Aufgabe:
Eine 5x5-Matrix aus Nullen anlegen und sowohl die Hauptdiagonale als auch die
Gegendiagonale mit Einsen füllen. Typische Fallstricke dabei sind:
1. [[0] * groesse] * groesse erzeugt nur mehrere Verweise auf dieselbe innere Liste.
2. liste[groesse - column][row] führt bei column == 0 zu einem IndexError.
"""

# Praxisbeispiel: Typischer Referenz-Fehler beim Aufbau von Tabellen, 2D-Spielfeldern (z. B. Schachbrett,
# Tic-Tac-Toe), Sitzplänen (Kino/Flugzeug) oder Pixel-Matrizen: Wenn mehrere Zeilen auf dasselbe Listenobjekt
# im Speicher verweisen, ändert ein Eintrag in Zeile 1 versehentlich gleichzeitig alle anderen Zeilen mit.
# Der zweite Fehler (IndexError) ist ein klassischer Off-by-One-Fehler (um 1 verschobener Index) beim Zugriff
# auf die letzte Spalte oder Zeile einer 0-basierten Datenstruktur.

# Seitenlänge der quadratischen Matrix (5 Zeilen und 5 Spalten -> Indizes 0, 1, 2, 3, 4).
groesse = 5

# --- Korrektur 1: Jede Zeile als eigene, unabhängige Liste im Speicher anlegen ---
# Warum war der fehlerhafte Ansatz "liste = [[0] * groesse] * groesse" problematisch?
# Bei * groesse auf eine Liste von Listen kopiert Python nicht die innere Liste, sondern legt
# fünf Referenzen (Verweise) auf exakt dasselbe innere Listenobjekt an.
# Ändert man dann liste[0][0] = 1, erscheint die 1 gleichzeitig in allen fünf Zeilen an Spalte 0.
# Durch die Schleife wird bei jedem Durchlauf eine neue, eigene Liste [0, 0, 0, 0, 0] erzeugt.
liste = []
# Der Unterstrich _ ist eine Konvention für eine Schleifenvariable, deren Wert im Schleifenkörper nicht gebraucht wird.
for _ in range(groesse):
    zeile = [0] * groesse
    liste.append(zeile)

# Ausgangszustand (5x5 Nullen) zeilenweise ausgeben, damit die Matrix gut lesbar ist.
print("Initialzustand:")
for zeile in liste:
    print(zeile)

# --- Korrektur 2: Hauptdiagonale und Gegendiagonale mit gültigen 0-basierten Indizes setzen ---
# Warum war "liste[groesse - column][row]" fehlerhaft?
# Bei groesse = 5 sind die gültigen Indizes nur 0, 1, 2, 3, 4. Für column = 0 ergibt groesse - column = 5,
# und Index 5 existiert nicht -> Python bricht mit einem IndexError ab.
# Korrekt ist "groesse - row - 1", also 4 - row (ergibt für row = 0, 1, 2, 3, 4 die Spalten 4, 3, 2, 1, 0).
for row in range(groesse):
    # Hauptdiagonale (von oben links nach unten rechts): (0,0), (1,1), (2,2), (3,3), (4,4).
    liste[row][row] = 1                  # Hauptdiagonale
    # Gegendiagonale (von oben rechts nach unten links): (0,4), (1,3), (2,2), (3,1), (4,0).
    liste[row][groesse - row - 1] = 1    # Gegendiagonale

# Ergebnis wieder zeilenweise als 5x5-Raster ausgeben.
print("\nNach dem Setzen der Diagonalen:")
for zeile in liste:
    print(zeile)

# Rohdarstellung der verschachtelten Liste (Liste aus 5 Zeilen-Listen) in einer Zeile.
print("\nGesamte Liste:", liste)
