"""
Kapitel 04 – Vertiefung: 8x8-Schachbrett mit Unicode-Figuren und Zug-Eingabe.

Aufgabe:
- Ein 8x8-Schachbrett als 2D-Liste (Liste von Listen) mit der klassischen
  Startaufstellung aufbauen.
- Start- und Zielfeld per Eingabe abfragen (z. B. "d2" nach "d4").
- Die gewählte Figur ohne Zugregel-Prüfung umsetzen und das aktualisierte
  Brett anzeigen.
"""

# Ein Dictionary (Wörterbuch mit Schlüssel-Wert-Paaren in geschweiften Klammern {...})
# ordnet jedem Spaltenbuchstaben ("a" bis "h") den passenden Listen-Index (0 bis 7) zu.
# Praxisbeispiel: Ein Dictionary übersetzt benutzerfreundliche Eingaben (wie Spalte "e" oder Länderkürzel "DE") direkt in interne Zahlen-Indizes oder Datenwerte.
columns = {"a": 0, "b": 1, "c": 2, "d": 3, "e": 4, "f": 5, "g": 6, "h": 7}


def leeres_feld(zeile, spalte):
    """Gibt je nach Schachmuster ein helles (⬜) oder dunkles (⬛) Feld zurück."""
    # Der Modulo-Operator (%) berechnet den Rest einer Division.
    # (zeile + spalte) % 2 == 0 prüft, ob die Summe aus Zeilen- und Spaltenindex gerade ist.
    # Ist die Summe gerade, gibt die Funktion ein helles Feld zurück, sonst ein dunkles.
    # So wechseln sich helle und dunkle Felder in jeder Zeile und Spalte ab.
    # Praxisbeispiel: Modulo (% 2) wird in Tabellen und Webseiten für abwechselnde Zeilenfarben (Zebrastreifen) sowie für Spielfeld-Raster genutzt.
    return "⬜" if (zeile + spalte) % 2 == 0 else "⬛"


# 8x8-Schachbrett als 2D-Liste (eine Liste aus 8 Zeilen-Listen mit je 8 Feldern).
# Index 0 ist die oberste Reihe (Schachreihe 8, schwarze Grundreihe).
# Index 7 ist die unterste Reihe (Schachreihe 1, weiße Grundreihe).
# Praxisbeispiel: Brettspiele (Schach, Tic-Tac-Toe, Minesweeper) und 2D-Karten in Computerspielen speichern den gesamten Spielzustand in einer solchen 2D-Liste.
brett = [
    # Zeile 0 (Reihe 8): schwarze Offiziere als Liste aus 8 Strings.
    ["♜", "♞", "♝", "♛", "♚", "♝", "♞", "♜"],
    # Zeile 1 (Reihe 7): ["♟︎"] * 8 erstellt eine Liste mit 8 identischen schwarzen Bauern.
    ["♟︎"] * 8,
    # Zeilen 2 bis 5 (Reihen 6 bis 3): List Comprehensions (kompakte Schleifen in eckigen Klammern).
    # range(8) erzeugt die Spaltenindizes 0 bis 7; für jedes Feld wird leeres_feld(...) aufgerufen.
    [leeres_feld(2, s) for s in range(8)],
    [leeres_feld(3, s) for s in range(8)],
    [leeres_feld(4, s) for s in range(8)],
    [leeres_feld(5, s) for s in range(8)],
    # Zeile 6 (Reihe 2): 8 weiße Bauern.
    ["♙"] * 8,
    # Zeile 7 (Reihe 1): weiße Offiziere.
    ["♖", "♘", "♗", "♕", "♔", "♗", "♘", "♖"],
]


def brett_anzeigen():
    """Gibt das komplette 8x8-Schachbrett mit Spalten (a-h) und Reihen (8-1) aus."""
    # Kopfzeile mit den Spaltenbuchstaben über dem Brett ausgeben.
    print("  a  b  c  d  e  f  g  h")
    # Die for-Schleife durchläuft die Zeilenindizes 0 bis 7 (range(8) zählt von 0 bis 7).
    for zeile_index in range(8):
        # Rechnet den Listen-Index in die Schachreihe um: Index 0 entspricht Reihe 8, Index 7 entspricht Reihe 1.
        reihe_nummer = 8 - zeile_index
        # f"{feld:<2}" formatiert jedes Feld linksbündig auf mindestens 2 Zeichen Breite.
        # " ".join(...) fügt alle 8 Felder der aktuellen Zeile mit je einem Leerzeichen dazwischen zu einem String zusammen.
        zeilen_text = " ".join(f"{feld:<2}" for feld in brett[zeile_index])
        # f-String (Format-String) setzt die Reihennummer und den Zeilentext direkt in den Ausgabetext ein.
        print(f"{reihe_nummer} {zeilen_text}")


def feld_zu_koordinaten(feld_name):
    """Wandelt z. B. 'e2' in (zeile=6, spalte=4) für unsere 2D-Liste um."""
    # feld_name[0] ist der erste Buchstabe (z. B. "e"). .lower() macht ihn klein.
    # Das Dictionary columns liefert dazu den passenden Spalten-Index (für "e" den Wert 4).
    # Praxisbeispiel: Ähnlich wandeln Tabellenkalkulationen (wie Excel) Zellangaben wie "E2" intern in Zeilen- und Spaltennummern um.
    spalte = columns[feld_name[0].lower()]
    # feld_name[1] ist die Ziffer als String (z. B. "2"). int(...) wandelt den String in eine ganze Zahl um.
    # 8 - 2 ergibt den Zeilen-Index 6 in der 2D-Liste.
    zeile = 8 - int(feld_name[1])
    # Gibt beide Koordinaten zusammen als Tupel (zeile, spalte) zurück.
    return zeile, spalte


# 1. Startbrett vor dem Zug anzeigen.
brett_anzeigen()

# 2. Start- und Zielfeld vom Benutzer abfragen.
# \n erzeugt einen Zeilenumbruch vor der Frage; .strip() entfernt Leerzeichen am Rand der Eingabe.
start = input("\nWelche Figur willst du bewegen? (z. B. e2): ").strip()
ziel = input("Wohin soll sie ziehen? (z. B. e4): ").strip()

# 3. Eingaben wie "e2" und "e4" in Listen-Indizes (Zeile und Spalte) umrechnen.
# Beim Entpacken (Unpacking) landen die zwei Rückgabewerte direkt in zwei Variablen.
start_z, start_s = feld_zu_koordinaten(start)
ziel_z, ziel_s = feld_zu_koordinaten(ziel)

# Figur am Startfeld aus der 2D-Liste auslesen (erst Zeilen-Index, dann Spalten-Index).
figur = brett[start_z][start_s]
# Die ausgelesene Figur auf das Zielfeld schreiben.
brett[ziel_z][ziel_s] = figur
# Das verlassene Startfeld wieder mit dem passenden leeren Schachfeld (hell oder dunkel) füllen.
brett[start_z][start_s] = leeres_feld(start_z, start_s)

# 4. Aktualisiertes Brett nach dem Zug ausgeben.
print("\nNeues Schachbrett:")
brett_anzeigen()
