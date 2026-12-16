"""
Kapitel 06 – Grundlagen: List Comprehensions.

Kernpunkte:
- Kompakte Schreibweise, um aus einer vorhandenen Sequenz eine neue Liste zu bauen.
- Grundform: [ausdruck for element in sequenz]
- Mit Filter: [ausdruck for element in sequenz if bedingung]
"""

# Praxisbeispiel: Wie im Online-Shop beim Anwenden eines Rabatts oder Filters
# auf eine Preisliste, um direkt eine neue Liste mit gefilterten Endpreisen zu erzeugen.

zahlen = [1, 2, 3, 4, 5, 6]

# --- 1. Alle Zahlen verdoppeln (Langform vs. List Comprehension) ---
doppelt_lang = []
for zahl in zahlen:
    doppelt_lang.append(zahl * 2)

# Gleiche Logik in einer einzigen Zeile als List Comprehension
doppelt_kurz = [zahl * 2 for zahl in zahlen]

print("Verdoppelt (Langform):", doppelt_lang)
print("Verdoppelt (Kurzform):", doppelt_kurz)

# --- 2. Mit if-Filter: nur gerade Zahlen quadrieren ---
# Praxisbeispiel: Nur aktive Benutzer oder nur Bestellungen über 50 Euro herausfiltern.
gerade_quadrate = [zahl ** 2 for zahl in zahlen if zahl % 2 == 0]
print("Quadrate gerader Zahlen:", gerade_quadrate)
