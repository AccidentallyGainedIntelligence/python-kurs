"""
Kapitel 07 – Zusatzprojekt: Konsolenbasiertes Tic-Tac-Toe für zwei Personen.

Aufgabenstellung:
Setze ein rundenbasiertes Tic-Tac-Toe-Spiel für zwei Personen in der Konsole um:
- Ein 3x3-Raster mit den wählbaren Positionen 1 bis 9 anzeigen
- Abwechselnd die Markierungen X und O setzen lassen
- Fehleingaben (Text, Zahlen außerhalb von 1 bis 9 oder bereits belegte Felder)
  sauber abfangen
- Nach jedem Zug prüfen, ob eine Reihe, Spalte oder Diagonale gewonnen wurde
  oder das Spiel unentschieden endet.
"""

# Praxisbeispiel: Wie ein rundenbasiertes 2-Spieler-Spiel (Brettspiel-App):
# Ein fester Zustand (Liste mit 9 Feldern), Eingabevalidierung gegen Fehleingaben
# und eine Gewinnprüfung nach jedem Zug.

# Liste aus Tupeln: Alle 8 möglichen Gewinnlinien (Indizes 0 bis 8)
GEWINN_LINIEN = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),  # 3 waagerechte Zeilen
    (0, 3, 6), (1, 4, 7), (2, 5, 8),  # 3 senkrechte Spalten
    (0, 4, 8), (2, 4, 6),             # 2 Diagonalen
]


def zeige_brett(brett):
    """Gibt das 3x3-Spielfeld übersichtlich auf der Konsole aus."""
    print()
    for start in range(0, 9, 3):
        zeile = f" {brett[start]} | {brett[start + 1]} | {brett[start + 2]} "
        print(zeile)
        if start < 6:
            print("---+---+---")
    print()


def hat_gewonnen(brett, spieler):
    """Prüft, ob 'spieler' ('X' oder 'O') eine der 8 Gewinnlinien komplett belegt hat."""
    for a, b, c in GEWINN_LINIEN:
        if brett[a] == spieler and brett[b] == spieler and brett[c] == spieler:
            return True
    return False


def spiele_tic_tac_toe():
    """Startet eine komplette Partie Tic-Tac-Toe für zwei Spielende."""
    # List Comprehension: Startbrett mit den Feldnummern "1" bis "9"
    brett = [str(i) for i in range(1, 10)]
    aktueller_spieler = "X"
    zuege = 0

    print("=== TIC-TAC-TOE (2 Spielende) ===")
    zeige_brett(brett)

    while True:
        eingabe = input(f"Spieler {aktueller_spieler}, wähle ein freies Feld (1-9): ").strip()

        # try / except: Schützt vor Absturz bei Buchstaben statt Zahlen
        try:
            feld_nr = int(eingabe)
        except ValueError:
            print("Ungültige Eingabe – bitte eine Zahl von 1 bis 9 eingeben.")
            continue

        # Bereichsprüfung (1 bis 9)
        if not (1 <= feld_nr <= 9):
            print("Feldnummer außerhalb des Bereichs – bitte 1 bis 9 wählen.")
            continue

        # Umrechnung auf Listen-Index (0 bis 8)
        index = feld_nr - 1

        # Prüfen, ob das Feld bereits durch 'X' oder 'O' belegt ist
        if brett[index] in ("X", "O"):
            print(f"Feld {feld_nr} ist bereits belegt – bitte ein anderes Feld wählen.")
            continue

        # Zug eintragen und Spielfeld aktualisieren
        brett[index] = aktueller_spieler
        zuege += 1
        zeige_brett(brett)

        # Gewinnprüfung
        if hat_gewonnen(brett, aktueller_spieler):
            print(f"Glückwunsch! Spieler {aktueller_spieler} hat gewonnen!")
            break

        # Unentschieden nach 9 Zügen ohne Sieger
        if zuege == 9:
            print("Unentschieden! Alle Felder sind belegt.")
            break

        # Spielerwechsel: aus 'X' wird 'O', aus 'O' wird 'X'
        aktueller_spieler = "O" if aktueller_spieler == "X" else "X"


if __name__ == "__main__":
    spiele_tic_tac_toe()
