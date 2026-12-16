"""
Kapitel 07 – Praxisprojekt 1: Konsolenspiel „Galgenraten“.

Aufgabenstellung:
Baue ein eigenständiges Galgenraten-Spiel für die Konsole und gliedere die
Programmlogik nach dem Teilen-und-Herrschen-Prinzip in drei klare Abschnitte:
- Teilproblem 1: Spielstart vorbereiten (Wort aus einem Pool bestimmen,
  Treffer- und Fehlversuchslisten sowie Fehlergrenze anlegen)
- Teilproblem 2: Benutzereingaben auswerten (leere Eingaben, vollständige
  Wörter, bereits geprüfte Buchstaben und neue Einzelbuchstaben unterscheiden)
- Teilproblem 3: Spielende feststellen (Sieg oder Niederlage) und den
  aktuellen Fortschritt inklusive ASCII-Grafik anzeigen.
"""

import random

# Praxisbeispiel: Wie ein kleines Konsolen- oder Quizspiel, bei dem der Programmablauf
# nach dem Teilen-und-Herrschen-Prinzip in drei klare Abschnitte (Start, Runde, Endprüfung)
# zerlegt wird.

# Wortpool aus IT- und Python-Begriffen (Liste, kein externes Modul nötig)
WORTLISTE = [
    "python",
    "schleife",
    "variable",
    "funktion",
    "dictionary",
    "algorithmus",
    "datenbank",
    "netzwerk",
    "kommentar",
    "bedingung",
]

# Liste aus mehrzeiligen Strings: Visuelle Stufen je nach Anzahl der Fehler (0 bis 6)
GALGEN_STUFEN = [
    """
     +---+
         |
         |
         |
        ===
    """,
    """
     +---+
     O   |
         |
         |
        ===
    """,
    """
     +---+
     O   |
     |   |
         |
        ===
    """,
    """
     +---+
     O   |
    /|   |
         |
        ===
    """,
    """
     +---+
     O   |
    /|\\  |
         |
        ===
    """,
    """
     +---+
     O   |
    /|\\  |
    /    |
        ===
    """,
    """
     +---+
     O   |
    /|\\  |
    / \\  |
        ===
    """,
]


def zeige_fortschritt(gesuchtes_wort, korrekt_geraten):
    """Gibt das gesuchte Wort mit erratenen Buchstaben und Unterstrichen '_' aus."""
    # List Comprehension: Zeigt den Buchstaben, wenn er erraten wurde, sonst '_'
    anzeige = [b if b in korrekt_geraten else "_" for b in gesuchtes_wort]
    return " ".join(anzeige)


def spiele_galgenraten(wort=None):
    """Startet eine vollständige Runde Galgenraten."""
    # --- Teilproblem 1: Initialisierung ---
    # Normalisierung mit .lower(), damit 'P' und 'p' gleich behandelt werden
    gesuchtes_wort = (wort or random.choice(WORTLISTE)).lower()
    korrekt_geraten = []
    inkorrekt_geraten = []
    max_fehler = len(GALGEN_STUFEN) - 1  # 6 erlaubte Fehlversuche

    print("=== GALGENRATEN (IT-Edition) ===")

    # --- Teilproblem 2 & 3: Spielschleife mit break und continue ---
    while True:
        fehler = len(inkorrekt_geraten)
        verbleibend = max_fehler - fehler

        print(GALGEN_STUFEN[fehler])
        print("Wort:", zeige_fortschritt(gesuchtes_wort, korrekt_geraten))
        print(f"Fehlversuche übrig: {verbleibend} | Falsch geraten: {', '.join(inkorrekt_geraten) or '-'}")

        # Eingabe abholen und mit .strip().lower() bereinigen
        eingabe = input("Rate einen Buchstaben oder das ganze Wort: ").strip().lower()

        # Truthy/Falsy-Prüfung: Leere Eingabe abfangen
        if not eingabe:
            print("Keine Eingabe – bitte mindestens einen Buchstaben eintippen.\n")
            continue

        # Fall A: Nutzer rät ein ganzes Wort (len() > 1)
        if len(eingabe) > 1:
            if eingabe == gesuchtes_wort:
                print(f"Volltreffer! Du hast das Wort '{gesuchtes_wort}' erraten!")
                break
            else:
                print(f"'{eingabe}' ist leider nicht das gesuchte Wort.\n")
                inkorrekt_geraten.append(eingabe)
        else:
            # Fall B: Genau ein Zeichen -> prüfen, ob es ein Buchstabe ist
            if not eingabe.isalpha():
                print("Bitte nur Buchstaben eingeben (keine Zahlen oder Sonderzeichen).\n")
                continue

            # Operator 'in': Doppelte Eingaben verhindern
            if eingabe in korrekt_geraten or eingabe in inkorrekt_geraten:
                print(f"Der Buchstabe '{eingabe}' wurde bereits geraten.\n")
                continue

            # Prüfen, ob der Buchstabe im gesuchten Wort vorkommt
            if eingabe in gesuchtes_wort:
                print(f"Stark! '{eingabe}' ist im Wort enthalten.\n")
                korrekt_geraten.append(eingabe)
            else:
                print(f"Leider falsch: '{eingabe}' kommt nicht vor.\n")
                inkorrekt_geraten.append(eingabe)

        # --- Teilproblem 3: Spielzustand prüfen ---
        # Gewonnen, wenn jeder Buchstabe des Wortes in korrekt_geraten liegt
        if all(buchstabe in korrekt_geraten for buchstabe in gesuchtes_wort):
            print("Wort:", zeige_fortschritt(gesuchtes_wort, korrekt_geraten))
            print(f"Gewonnen! Das gesuchte Wort war '{gesuchtes_wort}'.")
            break

        # Verloren, wenn alle Leben aufgebraucht sind
        if len(inkorrekt_geraten) >= max_fehler:
            print(GALGEN_STUFEN[max_fehler])
            print(f"Verloren! Keine Versuche mehr übrig. Das Wort war '{gesuchtes_wort}'.")
            break


if __name__ == "__main__":
    spiele_galgenraten()
