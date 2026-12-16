"""Kapitel 04 · Praxis 6: 8x8-Schachbrett als 2D-Liste mit Dictionary-Koordinaten und Zug-Eingabe."""

# Zuordnung der Spaltenbuchstaben (a-h) auf Listen-Indizes (0-7)
columns = {"a": 0, "b": 1, "c": 2, "d": 3, "e": 4, "f": 5, "g": 6, "h": 7}


def leeres_feld(zeile, spalte):
    """Gibt je nach Schachmuster ein helles (⬜) oder dunkles (⬛) Feld zurück."""
    return "⬜" if (zeile + spalte) % 2 == 0 else "⬛"


# 8x8-Schachbrett als 2D-Liste (Zeile 0 = Reihe 8, Zeile 7 = Reihe 1)
brett = [
    ["♜", "♞", "♝", "♛", "♚", "♝", "♞", "♜"],
    ["♟︎"] * 8,
    [leeres_feld(2, s) for s in range(8)],
    [leeres_feld(3, s) for s in range(8)],
    [leeres_feld(4, s) for s in range(8)],
    [leeres_feld(5, s) for s in range(8)],
    ["♙"] * 8,
    ["♖", "♘", "♗", "♕", "♔", "♗", "♘", "♖"],
]


def brett_anzeigen():
    """Gibt das komplette 8x8-Schachbrett mit Spalten (a-h) und Reihen (8-1) aus."""
    print("  a  b  c  d  e  f  g  h")
    for zeile_index in range(8):
        reihe_nummer = 8 - zeile_index
        zeilen_text = " ".join(f"{feld:<2}" for feld in brett[zeile_index])
        print(f"{reihe_nummer} {zeilen_text}")


def feld_zu_koordinaten(feld_name):
    """Wandelt z. B. 'e2' in (zeile=6, spalte=4) für unsere 2D-Liste um."""
    spalte = columns[feld_name[0].lower()]
    zeile = 8 - int(feld_name[1])
    return zeile, spalte


# Startbrett anzeigen, Zug einlesen, Figur umsetzen und neues Brett ausgeben
brett_anzeigen()

start = input("\nWelche Figur willst du bewegen? (z. B. e2): ").strip()
ziel = input("Wohin soll sie ziehen? (z. B. e4): ").strip()

start_z, start_s = feld_zu_koordinaten(start)
ziel_z, ziel_s = feld_zu_koordinaten(ziel)

figur = brett[start_z][start_s]
brett[ziel_z][ziel_s] = figur
brett[start_z][start_s] = leeres_feld(start_z, start_s)

print("\nNeues Schachbrett:")
brett_anzeigen()
