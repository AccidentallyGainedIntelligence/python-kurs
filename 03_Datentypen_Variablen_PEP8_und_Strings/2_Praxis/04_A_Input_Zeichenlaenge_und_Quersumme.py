"""Kapitel 03 · Praxis 4: Benutzereingabe (input), Zeichenlänge und Quersumme."""

# Beliebigen Text einlesen und Zeichenanzahl bestimmen
eingabe = input("Bitte gib ein beliebiges Wort oder einen Satz ein: ")
print(f"Deine Eingabe hat genau {len(eingabe)} Zeichen.")

# Vierstellige Zahl bereinigen, prüfen und Quersumme berechnen
zahl_text = input("\nBitte gib eine 4-stellige Zahl ein (z. B. 4725): ").strip()

if len(zahl_text) == 4 and zahl_text.isdigit():
    z1 = int(zahl_text[0])
    z2 = int(zahl_text[1])
    z3 = int(zahl_text[2])
    z4 = int(zahl_text[3])
    quersumme = z1 + z2 + z3 + z4
    print(f"Quersumme von {zahl_text}: {quersumme} ({z1} + {z2} + {z3} + {z4})")
else:
    print("Bitte genau 4 Ziffern ohne Leerzeichen eingeben (z. B. 4725)!")
