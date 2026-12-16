"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 04 · PRAXIS 6
  8x8-Schachbrett als 2D-Liste mit Dictionary-Mapping und Zug-Eingabe
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Ein 8x8-Spielfeld als 2D-Liste (Liste von Listen) mit List Comprehensions
     und Unicode-Schachfiguren aufbauen.
  2. Schachkoordinaten wie "e2" mithilfe eines Dictionaries (columns) und
     einer Umrechnungsformel in Listen-Indizes (zeile, spalte) übersetzen.
  3. Eine Figur per 2D-Indexzugriff umsetzen und das Startfeld wieder mit der
     passenden Feldfarbe (hell/dunkel) füllen.

Stell dir vor, wir programmieren das Datenmodell für ein Brettspiel. Menschen
denken in "e2" und "e4", Python denkt in Listen-Indizes [zeile][spalte]:

  Schach-Eingabe "e2":
    Spalte "e"  ──►  columns["e"]  ──►  4
    Reihe  "2"  ──►  8 - int("2")  ──►  6
                                        └──►  brett[6][4] (weißer Bauer)

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  Dictionary │ Nachschlagetabelle columns = {"a": 0, ..., "h": 7}, die jeden
  (Mapping)  │ Spaltenbuchstaben sofort in den passenden Index 0 bis 7 wandelt.

  List Comp- │ Kompakte Schreibweise "[leeres_feld(2, s) for s in range(8)]",
  rehension  │ die eine 8-Felder-Reihe in einer einzigen Zeile erzeugt.

  range(8)   │ Erzeugt die Zahlenfolge 0, 1, 2, 3, 4, 5, 6, 7 (genau 8 Indizes).

  Unpacking  │ Entpacken des Rückgabe-Tupels (zeile, spalte) direkt in zwei
             │ getrennte Variablen: start_z, start_s = feld_zu_koordinaten(...).
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR LEGEN SPALTEN-MAPPING UND FELDFARBEN-HILFSFUNKTION AN
# ──────────────────────────────────────────────────────────────────────────────
#  Das Dictionary übersetzt a-h nach 0-7. Und die kleine Funktion leeres_feld()
#  nutzt Modulo (% 2): Ist zeile + spalte gerade, ist das Feld hell (⬜),
#  sonst dunkel (⬛) — genau so entsteht das typische Schachmuster.

columns = {"a": 0, "b": 1, "c": 2, "d": 3, "e": 4, "f": 5, "g": 6, "h": 7}


def leeres_feld(zeile, spalte):
    """Gibt je nach Schachmuster ein helles (⬜) oder dunkles (⬛) Feld zurück."""
    return "⬜" if (zeile + spalte) % 2 == 0 else "⬛"


# ──────────────────────────────────────────────────────────────────────────────
#  2 · WIR BAUEN DAS 8x8-BRETT ALS 2D-LISTE AUF
# ──────────────────────────────────────────────────────────────────────────────
#  Zeile 0 entspricht der obersten Schachreihe 8 (schwarze Figuren), Zeile 7
#  der untersten Reihe 1 (weiße Figuren). Die vier mittleren Reihen füllen wir
#  elegant per List Comprehension mit abwechselnden leeren Feldern.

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


# ──────────────────────────────────────────────────────────────────────────────
#  3 · WIR DEFINIEREN ANZEIGE UND KOORDINATEN-UMRECHNUNG
# ──────────────────────────────────────────────────────────────────────────────
#  brett_anzeigen() gibt Spaltenköpfe und alle 8 Reihen sauber ausgerichtet
#  aus. feld_zu_koordinaten() verwandelt eine Eingabe wie "e2" in das Tupel
#  (zeile, spalte) für unsere 2D-Liste.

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


# ──────────────────────────────────────────────────────────────────────────────
#  4 · WIR FÜHREN EINEN ZUG AUS UND ZEIGEN DAS NEUE BRETT
# ──────────────────────────────────────────────────────────────────────────────
#  Erst zeigen wir die Startaufstellung, lesen Start- und Zielfeld ein, setzen
#  die Figur in der 2D-Liste um und stellen auf dem verlassenen Startfeld die
#  richtige Feldfarbe wieder her.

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


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Kombination von 2D-Liste und Dictionary:
#     Eine 2D-Liste speichert das Spielfeldgitter per [zeile][spalte], während
#     ein Dictionary benutzerfreundliche Buchstaben ("a"-"h") in Spaltenindizes
#     (0-7) übersetzt.
#
#  2. Schachbrettmuster mit Modulo (% 2):
#     (zeile + spalte) % 2 == 0 erzeugt ein regelmäßiges zweifarbiges Raster,
#     das sich nach jedem Zug reproduzierbar wiederherstellen lässt.
#
#  3. Tupel-Rückgabe und Entpacken:
#     return zeile, spalte liefert ein 2-Tupel zurück, das beim Aufruf direkt
#     via start_z, start_s = feld_zu_koordinaten(start) entpackt wird.
#
# ══════════════════════════════════════════════════════════════════════════════
