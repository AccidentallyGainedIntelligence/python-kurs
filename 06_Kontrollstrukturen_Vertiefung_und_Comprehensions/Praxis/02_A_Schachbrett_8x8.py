"""Kapitel 06 – Praxis 2: 8x8-Schachbrett mit verschachtelten Schleifen ausgeben."""

# 1. Leeres 8x8-Schachbrett anhand von (zeile + spalte) % 2 aufbauen
print("=== 8x8 Schachbrett (ohne Figuren) ===")
for zeile in range(8):
    zeilen_text = ""
    for spalte in range(8):
        if (zeile + spalte) % 2 == 0:
            zeilen_text += "⬜ "
        else:
            zeilen_text += "⬛ "
    print(zeilen_text)

# 2. Erweiterung: 8x8-Schachbrett mit Grundaufstellung der Schachfiguren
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
            feld = "⬜" if (zeile + spalte) % 2 == 0 else "⬛"
        zeilen_text += feld + " "
    print(zeilen_text)
