"""
Kapitel 06 – Grundlagen: break, continue und Schleifen-else.

Kernpunkte:
- break beendet eine Schleife sofort komplett.
- continue überspringt nur den aktuellen Durchlauf und startet den nächsten.
- else an einer Schleife läuft nur dann, wenn die Schleife NICHT durch break abgebrochen wurde.
"""

# --- 1. break: Schleife sofort abbrechen ---
# Praxisbeispiel: Wie ein Suchlauf in einer Kundendatenbank, der sofort stoppt,
# sobald die gesuchte Kundennummer gefunden wurde.
zahlen = [1, 2, 3, 4, 5]
print("1) break bei zahl == 3:")
for zahl in zahlen:
    if zahl == 3:
        # Sofortiger Ausstieg aus der gesamten for-Schleife
        break
    # Wird nur für 1 und 2 ausgeführt
    print(zahl)

# --- 2. continue: nur den aktuellen Durchlauf überspringen ---
# Praxisbeispiel: Wie beim Import einer CSV-Datei, bei dem leere oder fehlerhafte Zeilen
# übersprungen werden, während alle gültigen Zeilen weiterverarbeitet werden.
print("\n2) continue bei geraden Zahlen (nur ungerade ausgeben):")
for zahl in zahlen:
    if zahl % 2 == 0:
        # Gerade Zahl überspringen und direkt mit dem nächsten Wert fortfahren
        continue
    print(zahl)

# --- 3. Schleifen-else: läuft nur ohne break ---
# Praxisbeispiel: Wie eine Benutzer-Suche in einer Liste: Findet die Schleife keinen Treffer
# (kein break ausgelöst), gibt der else-Block die Meldung "Nicht gefunden" aus.
print("\n3) Schleifen-else ohne break:")
x = 0
while x < 2:
    print(x)
    x += 1
else:
    # Wird ausgeführt, weil while normal bei x == 2 endete (ohne break)
    print("Schleife regulär beendet.")

print("\n4) Schleifen-else mit break:")
x = 0
while x < 2:
    print(x)
    x += 1
    if x == 2:
        # Vorzeitiger Abbruch verhindert den else-Block
        break
else:
    print("Diese Zeile erscheint wegen break nicht.")
