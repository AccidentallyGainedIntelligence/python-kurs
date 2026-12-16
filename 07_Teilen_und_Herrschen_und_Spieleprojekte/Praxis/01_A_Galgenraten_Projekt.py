"""Kapitel 07 – Praxisprojekt 1: Konsolenspiel Galgenraten (Teilen und Herrschen)."""

import random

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
    anzeige = [b if b in korrekt_geraten else "_" for b in gesuchtes_wort]
    return " ".join(anzeige)


def spiele_galgenraten(wort=None):
    """Startet eine vollständige Runde Galgenraten."""
    # Teilproblem 1: Spielstart und Startvariablen initialisieren
    gesuchtes_wort = (wort or random.choice(WORTLISTE)).lower()
    korrekt_geraten = []
    inkorrekt_geraten = []
    max_fehler = len(GALGEN_STUFEN) - 1

    print("=== GALGENRATEN (IT-Edition) ===")

    # Teilproblem 2: Eingaben einlesen, prüfen und auswerten
    while True:
        fehler = len(inkorrekt_geraten)
        verbleibend = max_fehler - fehler

        print(GALGEN_STUFEN[fehler])
        print("Wort:", zeige_fortschritt(gesuchtes_wort, korrekt_geraten))
        print(f"Fehlversuche übrig: {verbleibend} | Falsch geraten: {', '.join(inkorrekt_geraten) or '-'}")

        eingabe = input("Rate einen Buchstaben oder das ganze Wort: ").strip().lower()

        if not eingabe:
            print("Keine Eingabe – bitte mindestens einen Buchstaben eintippen.\n")
            continue

        # Fall A: Vollständiges Wort geraten
        if len(eingabe) > 1:
            if eingabe == gesuchtes_wort:
                print(f"Volltreffer! Du hast das Wort '{gesuchtes_wort}' erraten!")
                break
            else:
                print(f"'{eingabe}' ist leider nicht das gesuchte Wort.\n")
                inkorrekt_geraten.append(eingabe)
        else:
            # Fall B: Einzelnen Buchstaben prüfen
            if not eingabe.isalpha():
                print("Bitte nur Buchstaben eingeben (keine Zahlen oder Sonderzeichen).\n")
                continue

            if eingabe in korrekt_geraten or eingabe in inkorrekt_geraten:
                print(f"Der Buchstabe '{eingabe}' wurde bereits geraten.\n")
                continue

            if eingabe in gesuchtes_wort:
                print(f"Stark! '{eingabe}' ist im Wort enthalten.\n")
                korrekt_geraten.append(eingabe)
            else:
                print(f"Leider falsch: '{eingabe}' kommt nicht vor.\n")
                inkorrekt_geraten.append(eingabe)

        # Teilproblem 3: Sieg- oder Niederlage-Bedingung prüfen
        if all(buchstabe in korrekt_geraten for buchstabe in gesuchtes_wort):
            print("Wort:", zeige_fortschritt(gesuchtes_wort, korrekt_geraten))
            print(f"Gewonnen! Das gesuchte Wort war '{gesuchtes_wort}'.")
            break

        if len(inkorrekt_geraten) >= max_fehler:
            print(GALGEN_STUFEN[max_fehler])
            print(f"Verloren! Keine Versuche mehr übrig. Das Wort war '{gesuchtes_wort}'.")
            break


if __name__ == "__main__":
    spiele_galgenraten()
