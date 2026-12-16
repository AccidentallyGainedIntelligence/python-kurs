"""
Kapitel 06 – Praxisaufgabe: 8x8-Schachbrett mit verschachtelten Schleifen ausgeben.

Aufgabe:
Mit zwei verschachtelten Schleifen für Zeilen und Spalten ein 8x8-Schachbrett
aus abwechselnden hellen („⬜“) und dunklen („⬛“) Feldern auf der Konsole
darstellen sowie optional die Grundaufstellung der Schachfiguren anzeigen.
"""

# Praxisbeispiel: Wie beim Zeichnen eines Pixelrasters, einer Excel-Tabelle oder eines
# 2D-Spielfelds (z. B. Schach-App oder Sitzplan im Kino): Die äußere Schleife geht
# Zeile für Zeile nach unten, die innere Schleife Feld für Feld nach rechts.

print("=== 8x8 Schachbrett (ohne Figuren) ===")
for zeile in range(8):
    zeilen_text = ""  # Baut die 8 Felder der aktuellen Zeile zusammen
    for spalte in range(8):
        # Gerade Summe aus Zeile und Spalte -> weißes Feld, ungerade -> schwarzes Feld
        if (zeile + spalte) % 2 == 0:
            zeilen_text += "⬜ "
        else:
            zeilen_text += "⬛ "
    print(zeilen_text)

# --- Optional: Schachbrett mit Grundaufstellung der Figuren ---
# Praxisbeispiel: Wie ein Spielzustand im Speicher einer Brettspiel-App, bei dem
# feste Startreihen (Zeile 0, 1, 6, 7) mit Figuren belegt und die mittleren Zeilen leer sind.
print("\n=== 8x8 Schachbrett (mit Figuren-Grundaufstellung) ===")
schwarze_hauptreihe = ["♜", "♞", "♝", "♛", "♚", "♝", "♞", "♜"]
weisse_hauptreihe = ["♖", "♘", "♗", "♕", "♔", "♗", "♘", "♖"]

for zeile in range(8):
    zeilen_text = ""
    for spalte in range(8):
        if zeile == 0:
            feld = schwarze_hauptreihe[spalte]
        elif zeile == 1:
            feld = "♟"
        elif zeile == 6:
            feld = "♙"
        elif zeile == 7:
            feld = weisse_hauptreihe[spalte]
        else:
            # Leere Mittelfelder abwechselnd weiß und schwarz
            feld = "⬜" if (zeile + spalte) % 2 == 0 else "⬛"
        zeilen_text += feld + " "
    print(zeilen_text)
