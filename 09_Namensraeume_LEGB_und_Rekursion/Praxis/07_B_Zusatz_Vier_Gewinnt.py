"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 09 · ZUSATZPROJEKT
  „Vier gewinnt“ (Connect 4): Ein vollständiges 2D-Konsolenspiel modular bauen
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Ein 6x7-Spielfeld sauber als verschachtelte Liste (`list[list[str]]`)
     erstellen und ohne Referenz-Fallen verwalten.
  2. Schwerkraft-Logik (`wirf_stein`) und eine elegante Richtungsvektor-Prüfung
     (`pruefe_gewinn`) für alle 4 Gewinnrichtungen umsetzen.
  3. Spiellogik und Eingabeschleife sauber in kleine, testbare Funktionen
     trennen.

Aufgabenstellung:
Baue ein rundenbasiertes „Vier gewinnt“-Spiel für zwei Personen auf der Konsole:
1. Ein Raster aus 6 Zeilen und 7 Spalten darstellen
2. Beide Spielenden im Wechsel nach einer Spalte fragen und den jeweiligen
   Spielstein (`X` oder `O`) bis auf das unterste freie Feld fallen lassen
3. Das aktualisierte Spielfeld nach jedem Zug ausgeben
4. Nach jedem Zug prüfen, ob vier eigene Steine waagerecht, senkrecht oder
   diagonal aneinandergrenzen
5. Bei Sieg oder komplett gefülltem Brett das Ergebnis melden und das Spiel beenden.

So liegt das 6x7-Raster im Speicher und so prüfen wir die vier Richtungen:

    Spalte 0 1 2 3 4 5 6
  Zeile 0: . . . . . . .    ◄── oberste Zeile (ist_feld_voll prüft nur hier!)
  ...
  Zeile 5: X X X X . . .    ◄── unterste Zeile (wirf_stein sucht von unten!)

  Richtungsvektoren (dz, ds): (0, 1) rechts, (1, 0) runter, (1, 1) & (1, -1) diagonal

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  2D-Liste   │ Eine Liste von Listen (`feld[zeile][spalte]`), die das Spielfeld
             │ wie eine Tabelle aus Zeilen und Spalten abbildet.

  Konstante  │ Großgeschriebene Modul-Werte (`ZEILEN`, `SPALTEN`, `LEER`), die
             │ zentrale Regeln an genau einer Stelle lesbar festlegen.

  all(...)   │ Eingebaute Funktion, die genau dann `True` liefert, wenn alle
             │ geprüften Einzelbedingungen wahr sind (hier alle 4 Felder).

  continue   │ Springt in einer Schleife sofort zum nächsten Durchlauf weiter,
             │ ohne den restlichen Schleifenkörper abzuarbeiten.

Automatische Beispieltests (Doctests):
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


# ──────────────────────────────────────────────────────────────────────────────
#  1 · SPIELFELD ANLEGEN UND ÜBERSICHTLICH ANZEIGEN
# ──────────────────────────────────────────────────────────────────────────────
#  Wichtig: Mit `[[LEER for _ in range(SPALTEN)] for _ in range(ZEILEN)]` erhält
#  jede Zeile eine eigene Liste im Speicher – anders als bei `[[LEER] * 7] * 6`,
#  wo alle Zeilen dieselbe Referenz teilen würden!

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


# ──────────────────────────────────────────────────────────────────────────────
#  2 · SCHWERKRAFT-LOGIK: STEIN BIS AUF DAS UNTERSTE FREIE FELD FALLEN LASSEN
# ──────────────────────────────────────────────────────────────────────────────
#  Wir durchlaufen die gewünschte Spalte rückwärts von `ZEILEN - 1` (Zeile 5)
#  bis `0`. Sobald wir ein leeres Feld (`.`) treffen, setzen wir dort den Stein
#  und melden `True` zurück.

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


# ──────────────────────────────────────────────────────────────────────────────
#  3 · GEWINNPRÜFUNG ÜBER RICHTUNGSVEKTOREN UND UNENTSCHIEDEN-CHECK
# ──────────────────────────────────────────────────────────────────────────────
#  Statt vier getrennte Schleifenblöcke zu kopieren, beschreiben wir alle vier
#  Richtungen als kleine Schritt-Paare `(dz, ds)`. Bevor wir prüfen, testen wir
#  kurz, ob das vierte Feld (`z + 3*dz`, `s + 3*ds`) noch innerhalb des Bretts liegt.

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


# ──────────────────────────────────────────────────────────────────────────────
#  4 · INTERAKTIVE SPIELSCHLEIFE FÜR ZWEI PERSONEN
# ──────────────────────────────────────────────────────────────────────────────
#  Die Hauptschleife verbindet alle Bausteine: Brett zeigen, Eingabe prüfen,
#  Stein werfen, auf Gewinn oder Unentschieden prüfen und den Spieler wechseln.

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


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Saubere 2D-Initialisierung ohne Referenz-Falle:
#     Verschachtelte Listen niemals mit `[[LEER] * SPALTEN] * ZEILEN` anlegen,
#     sondern per List Comprehension, damit jede Zeile ein eigenes Objekt bleibt.
#
#  2. Datengetriebene Richtungsprüfung:
#     Eine Liste aus Richtungsvektoren `[(0,1), (1,0), (1,1), (1,-1)]` ersetzt
#     vier nahezu identische Schleifen und verhindert Copy-Paste-Fehler.
#
#  3. Trennung von Spiellogik und Benutzereingabe:
#     Weil `wirf_stein`, `pruefe_gewinn` und `ist_feld_voll` ohne `input()`
#     arbeiten, lassen sie sich automatisch per Doctest prüfen.
#
# ══════════════════════════════════════════════════════════════════════════════
