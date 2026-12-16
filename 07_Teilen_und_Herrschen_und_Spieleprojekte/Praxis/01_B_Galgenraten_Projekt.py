"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 07 · PRAXISPROJEKT 1
  Konsolenspiel Galgenraten nach dem Prinzip "Teilen und Herrschen"
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Ein größeres Programm sauber in drei übersichtliche Teilprobleme zerlegen:
     Initialisierung, Eingabeauswertung und Spielende-Prüfung.
  2. Hilfsfunktionen (zeige_fortschritt) nutzen, damit die Hauptschleife kurz
     und lesbar bleibt.
  3. Alle Kontrollstrukturen aus den vorherigen Kapiteln (while, break,
     continue, in, all(), List Comprehension) in einem echten Spiel verbinden.

Stell dir vor, wir entwickeln ein eigenes Konsolenspiel. Würden wir alles ohne
Struktur in einen einzigen Block schreiben, verlieren wir schnell den Überblick.
Nach dem Prinzip "Teilen und Herrschen" (Divide and Conquer) zerlegen wir das
Spiel daher in drei klare Bausteine:

  ┌─────────────────────┐   ┌───────────────────────┐   ┌────────────────────┐
  │ 1. Initialisierung  │──▶│ 2. Eingabe auswerten  │──▶│ 3. Sieg / Ende?    │
  │ Wort wählen, Listen │   │ Leer? Wort? Buchstabe?│   │ all(...) / max_f   │
  └─────────────────────┘   └──────────▲────────────┘   └─────────┬──────────┘
                                       └────── nächste Runde ─────┘

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  random     │ Standardmodul für Zufallsfunktionen: random.choice(WORTLISTE)
  .choice()  │ wählt zufällig genau ein Wort aus unserer Wortliste aus.

  .isalpha() │ String-Methode: Gibt True zurück, wenn ein Zeichen wirklich ein
             │ Buchstabe ist (weist Ziffern und Sonderzeichen zuverlässig ab).

  all(...)   │ Eingebaute Funktion: Gibt genau dann True zurück, wenn ALLE
             │ geprüften Bedingungen wahr sind (hier: jeder Buchstabe erraten).

  wort=None  │ Optionaler Standardparameter: Ohne Argument wird ein zufälliges
             │ Wort gewählt; zum gezielten Testen können wir ein Wort vorgeben.
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR HOLEN UNS random UND LEGEN WORTPOOL SOWIE ASCII-STUFEN AN
# ──────────────────────────────────────────────────────────────────────────────
#  Alle festen Spieldaten (Wörter und die 7 Galgen-Zeichnungen für 0 bis 6
#  Fehler) stehen übersichtlich als Konstanten ganz oben in der Datei.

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


# ──────────────────────────────────────────────────────────────────────────────
#  2 · HILFSFUNKTION: DEN AKTUELLEN WORTFORTSCHRITT MASKIEREN
# ──────────────────────────────────────────────────────────────────────────────
#  Die List Comprehension ersetzt jeden noch nicht erratenen Buchstaben durch
#  einen Unterstrich "_" und zeigt bereits gefundene Buchstaben klar an.
#  Beispiel für "python" mit ["p", "o"]: "p _ _ _ o _".

def zeige_fortschritt(gesuchtes_wort, korrekt_geraten):
    """Gibt das gesuchte Wort mit erratenen Buchstaben und Unterstrichen '_' aus."""
    anzeige = [b if b in korrekt_geraten else "_" for b in gesuchtes_wort]
    return " ".join(anzeige)


# ──────────────────────────────────────────────────────────────────────────────
#  3 · HAUPTFUNKTION: DIE DREI TEILPROBLEME IM ZUSAMMENSPIEL
# ──────────────────────────────────────────────────────────────────────────────
#  Teilproblem 1: Startwort bestimmen, beide Merklisten leeren, Fehlergrenze.
#  Teilproblem 2: In while True den Stand anzeigen, Eingabe bereinigen und
#                 sauber zwischen leerer Eingabe, ganzem Wort, ungültigem
#                 Zeichen, Wiederholung und neuem Buchstaben unterscheiden.
#  Teilproblem 3: Am Rundenende Sieg (all(...)) oder Niederlage prüfen.

def spiele_galgenraten(wort=None):
    """Startet eine vollständige Runde Galgenraten."""
    gesuchtes_wort = (wort or random.choice(WORTLISTE)).lower()
    korrekt_geraten = []
    inkorrekt_geraten = []
    max_fehler = len(GALGEN_STUFEN) - 1

    print("=== GALGENRATEN (IT-Edition) ===")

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

        if len(eingabe) > 1:
            if eingabe == gesuchtes_wort:
                print(f"Volltreffer! Du hast das Wort '{gesuchtes_wort}' erraten!")
                break
            else:
                print(f"'{eingabe}' ist leider nicht das gesuchte Wort.\n")
                inkorrekt_geraten.append(eingabe)
        else:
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

        if all(buchstabe in korrekt_geraten for buchstabe in gesuchtes_wort):
            print("Wort:", zeige_fortschritt(gesuchtes_wort, korrekt_geraten))
            print(f"Gewonnen! Das gesuchte Wort war '{gesuchtes_wort}'.")
            break

        if len(inkorrekt_geraten) >= max_fehler:
            print(GALGEN_STUFEN[max_fehler])
            print(f"Verloren! Keine Versuche mehr übrig. Das Wort war '{gesuchtes_wort}'.")
            break


# ──────────────────────────────────────────────────────────────────────────────
#  4 · SPIELSTART NUR BEIM DIREKTEN AUSFÜHREN DER DATEI
# ──────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    spiele_galgenraten()


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Prinzip "Teilen und Herrschen" (Dekomposition):
#     Komplexe Aufgaben werden in klar abgegrenzte Teilprobleme und eigene
#     Funktionen zerlegt (hier: Fortschrittsanzeige vs. Spielablauf).
#
#  2. Robuste Benutzereingabe:
#     Mit .strip().lower(), Truthy-Prüfung ("if not eingabe:"), .isalpha() und
#     Duplikatprüfung ("in korrekt_geraten") werden Fehleingaben sauber ohne
#     Strafpunkt über continue abgefangen.
#
#  3. Vollständigkeitsprüfung mit all():
#     all(b in korrekt_geraten for b in gesuchtes_wort) prüft kompakt, ob alle
#     Buchstaben des Zielworts erraten wurden.
#
# ══════════════════════════════════════════════════════════════════════════════
