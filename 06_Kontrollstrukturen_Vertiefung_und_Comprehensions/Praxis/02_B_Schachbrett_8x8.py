"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 06 · PRAXIS 2
  8×8-Schachbrett mit verschachtelten Schleifen und Figurenaufstellung bauen
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Mit zwei verschachtelten for-Schleifen ein zweidimensionales 8×8-Raster
     Zeile für Zeile und Spalte für Spalte aufbauen.
  2. Das elegante Paritätsmuster (zeile + spalte) % 2 nutzen, um helle und
     dunkle Felder automatisch abwechseln zu lassen.
  3. Das Brett um die echte Grundaufstellung der Schachfiguren erweitern.

Stell dir vor, wir zeichnen ein 2D-Spielfeld, einen Kino-Sitzplan oder ein
Pixelraster. Die äußere Schleife wandert von oben nach unten durch alle 8
Zeilen; für jede einzelne Zeile läuft die innere Schleife von links nach rechts
durch alle 8 Spalten.

Warum (zeile + spalte) % 2 immer ein perfektes Schachmuster ergibt:

  spalte:    0    1    2    3
  zeile 0:  0+0  0+1  0+2  0+3  ──▶ gerade, ungerade, gerade, ungerade (⬜ ⬛ ⬜ ⬛)
  zeile 1:  1+0  1+1  1+2  1+3  ──▶ ungerade, gerade, ungerade, gerade (⬛ ⬜ ⬛ ⬜)

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  Verschach- │ Eine Schleife innerhalb einer anderen: Bei 8 Zeilen × 8 Spalten
  telung     │ läuft der innere Block insgesamt genau 64-mal durch.

  Parität    │ Eigenschaft einer Zahl, gerade (% 2 == 0) oder ungerade zu sein.
             │ Bei (zeile + spalte) wechselt die Parität auf jedem Nachbarfeld.

  Bedingter  │ Kurzform von if/else in einer Zeile:
  Ausdruck   │ "⬜" if (zeile + spalte) % 2 == 0 else "⬛".
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR ZEICHNEN ZUERST DAS LEERE 8×8-SCHACHBRETT
# ──────────────────────────────────────────────────────────────────────────────
#  Für jede Zeile starten wir mit einem leeren String "zeilen_text", hängen alle
#  8 Felder der Reihe nach an und geben erst am Ende der inneren Schleife die
#  fertige Zeile komplett mit print() aus.

print("=== 8x8 Schachbrett (ohne Figuren) ===")
for zeile in range(8):
    zeilen_text = ""
    for spalte in range(8):
        if (zeile + spalte) % 2 == 0:
            zeilen_text += "⬜ "
        else:
            zeilen_text += "⬛ "
    print(zeilen_text)


# ──────────────────────────────────────────────────────────────────────────────
#  2 · JETZT SETZEN WIR DIE GRUNDRAUFSTELLUNG DER SCHACHFIGUREN AUF DAS BRETT
# ──────────────────────────────────────────────────────────────────────────────
#  Zeile 0 und 1 gehören Schwarz (Hauptreihe + Bauern), Zeile 6 und 7 gehören
#  Weiß. In den vier mittleren Zeilen (2 bis 5) nutzen wir wieder unsere
#  Paritätsregel – diesmal kompakt als einzeiligen bedingten Ausdruck.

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


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Zweidimensionale Iteration:
#     Bei verschachtelten Schleifen steuert die äußere Schleife die Zeilen und
#     die innere Schleife die Spalten. Die Gesamtzahl der Schritte ist das
#     Produkt beider Längen (8 × 8 = 64).
#
#  2. Schachbrett-Muster über Modulo:
#     Der Ausdruck (zeile + spalte) % 2 wechselt bei jedem Schritt um eine
#     Zeile oder eine Spalte zwischen 0 und 1 und erzeugt ein exaktes Raster.
#
#  3. Zeilenpuffer (Akkumulator):
#     zeilen_text = "" muss zu Beginn jeder äußeren Iteration neu geleert
#     werden, damit sich die Zeilen nicht aneinanderkleben.
#
# ══════════════════════════════════════════════════════════════════════════════
