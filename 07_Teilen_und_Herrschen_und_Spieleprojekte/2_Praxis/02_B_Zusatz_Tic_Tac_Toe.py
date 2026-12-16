"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 07 · ZUSATZPROJEKT 2
  Rundenbasiertes Tic-Tac-Toe für zwei Personen sauber modular aufbauen
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Ein 3×3-Spielfeld kompakt als flache 9-Elemente-Liste modellieren und
     menschenfreundliche Feldnummern (1–9) sauber auf Indizes (0–8) umrechnen.
  2. Alle 8 möglichen Gewinnlinien als Tupel-Liste ablegen und mit einer
     eigenen Funktion hat_gewonnen() prüfen.
  3. Dreistufige Eingabevalidierung (Zahl? Bereich 1–9? Feld noch frei?) sowie
     Spielerwechsel und Unentschieden-Erkennung sauber umsetzen.

Stell dir vor, wir programmieren eine kleine 2-Spieler-Brettspiel-App.
Damit Spielfeld-Anzeige, Gewinnprüfung und Spielschleife sich nicht in die
Quere kommen, bekommt jede Aufgabe ihre eigene kleine Funktion.

So entsprechen sich Anzeige (1–9) und interne Listen-Indizes (0–8):

  Anzeige für Spielende:       Interne Indizes (feld_nr - 1):
   1 │ 2 │ 3                    0 │ 1 │ 2
  ───┼───┼───                  ───┼───┼───
   4 │ 5 │ 6                    3 │ 4 │ 5
  ───┼───┼───                  ───┼───┼───
   7 │ 8 │ 9                    6 │ 7 │ 8

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  GEWINN_    │ Konstante Liste aus 8 Dreier-Tupeln: 3 Zeilen, 3 Spalten und
  LINIEN     │ 2 Diagonalen. Jedes Tupel (a, b, c) beschreibt eine Sieg-Reihe.

  range(0,9,3)│ Erzeugt die Zeilen-Startindizes 0, 3 und 6 in 3er-Schritten,
              │ um das flache 9er-Array sauber als 3×3-Raster anzuzeigen.

  index =    │ Umrechnung von 1-basierter Benutzereingabe (1..9) auf den
  feld_nr - 1│ 0-basierten Listenindex in Python (0..8).

  Bedingter  │ "O" if aktueller_spieler == "X" else "X" schaltet nach jedem
  Ausdruck   │ gültigen Zug kompakt zwischen beiden Spielenden um.
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR DEFINIEREN ALLE 8 GEWINNLINIEN ALS KONSTANTE TUPEL-LISTE
# ──────────────────────────────────────────────────────────────────────────────

GEWINN_LINIEN = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),  # 3 waagerechte Zeilen
    (0, 3, 6), (1, 4, 7), (2, 5, 8),  # 3 senkrechte Spalten
    (0, 4, 8), (2, 4, 6),             # 2 Diagonalen
]


# ──────────────────────────────────────────────────────────────────────────────
#  2 · HILFSFUNKTIONEN FÜR ANZEIGE UND GEWINNPRÜFUNG
# ──────────────────────────────────────────────────────────────────────────────
#  zeige_brett() gibt immer drei Felder nebeneinander aus und zeichnet zwischen
#  den Reihen eine Trennlinie (nur bei start < 6, also nicht unter der letzten
#  Reihe). hat_gewonnen() entpackt jede Gewinnlinie in a, b, c und prüft, ob
#  alle drei Felder dem aktuellen Spieler gehören.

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


# ──────────────────────────────────────────────────────────────────────────────
#  3 · HAUPTSCHLEIFE: VALIDIEREN, SETZEN, PRÜFEN UND WECHSELN
# ──────────────────────────────────────────────────────────────────────────────
#  Unsere List Comprehension [str(i) for i in range(1, 10)] baut das Startbrett
#  ["1", "2", ..., "9"]. In jeder Runde sichern wir die Eingabe dreifach ab:
#  1. Ist es überhaupt eine ganze Zahl (try/except)?
#  2. Liegt sie zwischen 1 und 9?
#  3. Ist das Zielfeld noch frei (nicht "X" oder "O")?
#  Danach setzen wir die Markierung, prüfen Sieg oder Unentschieden (9 Züge)
#  und wechseln zum nächsten Spieler.

def spiele_tic_tac_toe():
    """Startet eine komplette Partie Tic-Tac-Toe für zwei Spielende."""
    brett = [str(i) for i in range(1, 10)]
    aktueller_spieler = "X"
    zuege = 0

    print("=== TIC-TAC-TOE (2 Spielende) ===")
    zeige_brett(brett)

    while True:
        eingabe = input(f"Spieler {aktueller_spieler}, wähle ein freies Feld (1-9): ").strip()

        try:
            feld_nr = int(eingabe)
        except ValueError:
            print("Ungültige Eingabe – bitte eine Zahl von 1 bis 9 eingeben.")
            continue

        if not (1 <= feld_nr <= 9):
            print("Feldnummer außerhalb des Bereichs – bitte 1 bis 9 wählen.")
            continue

        index = feld_nr - 1

        if brett[index] in ("X", "O"):
            print(f"Feld {feld_nr} ist bereits belegt – bitte ein anderes Feld wählen.")
            continue

        brett[index] = aktueller_spieler
        zuege += 1
        zeige_brett(brett)

        if hat_gewonnen(brett, aktueller_spieler):
            print(f"Glückwunsch! Spieler {aktueller_spieler} hat gewonnen!")
            break

        if zuege == 9:
            print("Unentschieden! Alle Felder sind belegt.")
            break

        aktueller_spieler = "O" if aktueller_spieler == "X" else "X"


# ──────────────────────────────────────────────────────────────────────────────
#  4 · SPIELSTART NUR BEIM DIREKTEN AUSFÜHREN DER DATEI
# ──────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    spiele_tic_tac_toe()


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Datengetriebene Gewinnprüfung:
#     Das Auslagern der 8 Gewinnlinien in eine Datenstruktur (GEWINN_LINIEN)
#     macht hat_gewonnen() kurz, übersichtlich und leicht erweiterbar.
#
#  2. Mehrstufige Eingabevalidierung mit continue:
#     Typprüfung (try/except), Bereichsprüfung (1 <= feld_nr <= 9) und
#     Zustandsprüfung (Feld frei?) verhindern fehlerhafte Spielzustände.
#
#  3. Trennung von Darstellung, Logik und Steuerung:
#     zeige_brett(), hat_gewonnen() und spiele_tic_tac_toe() trennen Anzeige,
#     Regelprüfung und Spielablauf sauber in eigenständige Funktionen.
#
# ══════════════════════════════════════════════════════════════════════════════
