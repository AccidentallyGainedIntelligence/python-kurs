"""Kapitel 09 – Zusatzprojekt: „Vier gewinnt“ (Connect 4) für zwei Personen.

Aufgabenstellung:
Baue ein rundenbasiertes „Vier gewinnt“-Spiel für zwei Personen auf der Konsole:
1. Ein Raster aus 6 Zeilen und 7 Spalten darstellen
2. Beide Spielenden im Wechsel nach einer Spalte fragen und den jeweiligen
   Spielstein (`X` oder `O`) bis auf das unterste freie Feld fallen lassen
3. Das aktualisierte Spielfeld nach jedem Zug ausgeben
4. Nach jedem Zug prüfen, ob vier eigene Steine waagerecht, senkrecht oder
   diagonal aneinandergrenzen
5. Bei Sieg oder komplett gefülltem Brett das Ergebnis melden und das Spiel beenden.

Beispiele (automatisch prüfbar per Doctest):
>>> feld = erstelle_spielfeld()
>>> len(feld), len(feld[0])
(6, 7)
>>> [wirf_stein(feld, s, "X") for s in (0, 1, 2, 3)]
[True, True, True, True]
>>> pruefe_gewinn(feld, "X")
True
>>> pruefe_gewinn(feld, "O")
False
>>> feld_diag = erstelle_spielfeld()
>>> _ = wirf_stein(feld_diag, 0, "X")
>>> _ = [wirf_stein(feld_diag, 1, s) for s in ("O", "X")]
>>> _ = [wirf_stein(feld_diag, 2, s) for s in ("O", "O", "X")]
>>> _ = [wirf_stein(feld_diag, 3, s) for s in ("O", "O", "O", "X")]
>>> pruefe_gewinn(feld_diag, "X")
True
"""

ZEILEN = 6
SPALTEN = 7
LEER = "."


def erstelle_spielfeld() -> list[list[str]]:
    """Legt ein leeres 6x7-Spielfeld an (Zeile 0 ist oben, Zeile 5 ist unten)."""
    return [[LEER for _ in range(SPALTEN)] for _ in range(ZEILEN)]


def zeige_spielfeld(feld: list[list[str]]) -> None:
    """Gibt das aktuelle Spielfeld mit Spaltennummern 1 bis 7 übersichtlich aus."""
    print("\n  " + " ".join(str(s + 1) for s in range(SPALTEN)))
    print("  " + "-" * (SPALTEN * 2 - 1))
    for zeile in feld:
        print("| " + " ".join(zeile) + " |")
    print("  " + "-" * (SPALTEN * 2 - 1))


def wirf_stein(feld: list[list[str]], spalte: int, stein: str) -> bool:
    """Lässt `stein` in `spalte` (0..6) nach unten fallen. Gibt False zurück, wenn voll."""
    if not (0 <= spalte < SPALTEN):
        return False
    # Von ganz unten (Zeile 5) nach oben (Zeile 0) das erste freie Feld suchen
    for zeile in range(ZEILEN - 1, -1, -1):
        if feld[zeile][spalte] == LEER:
            feld[zeile][spalte] = stein
            return True
    return False


def pruefe_gewinn(feld: list[list[str]], stein: str) -> bool:
    """Prüft alle vier Richtungen (waagerecht, senkrecht, beide Diagonalen) auf 4 in Reihe."""
    richtungen = [
        (0, 1),   # waagerecht nach rechts
        (1, 0),   # senkrecht nach unten
        (1, 1),   # diagonal nach rechts unten
        (1, -1),  # diagonal nach links unten
    ]
    for z in range(ZEILEN):
        for s in range(SPALTEN):
            if feld[z][s] != stein:
                continue
            for dz, ds in richtungen:
                end_z = z + 3 * dz
                end_s = s + 3 * ds
                if not (0 <= end_z < ZEILEN and 0 <= end_s < SPALTEN):
                    continue
                if all(feld[z + k * dz][s + k * ds] == stein for k in range(4)):
                    return True
    return False


def ist_feld_voll(feld: list[list[str]]) -> bool:
    """Prüft, ob in der obersten Zeile kein einziges Feld mehr frei ist."""
    return all(feld[0][s] != LEER for s in range(SPALTEN))


def spiele_vier_gewinnt() -> None:
    """Startet die interaktive 2-Spieler-Partie im Terminal."""
    feld = erstelle_spielfeld()
    aktueller_stein = "X"
    print("=== Vier gewinnt (Connect 4) ===")
    print("Wähle abwechselnd eine Spalte von 1 bis 7 (oder 'q' zum Beenden).")

    while True:
        zeige_spielfeld(feld)
        eingabe = input(f"Spieler {aktueller_stein}, Spalte (1-7): ").strip().lower()
        if eingabe == "q":
            print("Spiel beendet.")
            break
        if not eingabe.isdigit():
            print("Bitte eine ganze Zahl von 1 bis 7 eingeben.")
            continue

        spalte_idx = int(eingabe) - 1
        if not wirf_stein(feld, spalte_idx, aktueller_stein):
            print("Diese Spalte ist ungültig oder schon voll. Bitte eine andere wählen.")
            continue

        if pruefe_gewinn(feld, aktueller_stein):
            zeige_spielfeld(feld)
            print(f"Herzlichen Glückwunsch! Spieler {aktueller_stein} hat gewonnen!")
            break

        if ist_feld_voll(feld):
            zeige_spielfeld(feld)
            print("Unentschieden! Das Spielfeld ist komplett voll.")
            break

        aktueller_stein = "O" if aktueller_stein == "X" else "X"


if __name__ == "__main__":
    import doctest

    doctest.testmod(verbose=False)
    spiele_vier_gewinnt()
