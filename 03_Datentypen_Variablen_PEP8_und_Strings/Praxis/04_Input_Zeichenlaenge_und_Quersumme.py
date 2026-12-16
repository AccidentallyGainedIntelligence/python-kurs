"""
Kapitel 03 – Praxisaufgabe: Benutzereingabe (input), Zeichenlänge und Quersumme.

Aufgabe:
- Einen beliebigen Text über input() einlesen und die Anzahl seiner Zeichen
  mit len() ausgeben.
- Eine vierstellige Zahl (z. B. 4725) einlesen, prüfen und ihre Quersumme
  berechnen (4 + 7 + 2 + 5 = 18).
"""

# Teil 1: Text einlesen und Länge mit len() bestimmen
# Praxisbeispiel: Zeichenlängen-Prüfungen mit len() stecken in jedem Webformular – etwa bei der
# Mindestlänge eines Passworts, beim Zeichenzähler von SMS-Nachrichten oder bei einer Postleitzahl.
# input(...) zeigt die Frage an und wartet, bis eine Eingabe mit Enter bestätigt wird.
# Wichtig: input() liefert das Ergebnis IMMER als Zeichenkette (str) zurück, auch wenn Ziffern eingegeben werden.
eingabe = input("Bitte gib ein beliebiges Wort oder einen Satz ein: ")
# len(eingabe) zählt alle Zeichen der Zeichenkette (inklusive Leerzeichen und Satzzeichen).
print(f"Deine Eingabe hat genau {len(eingabe)} Zeichen.")

# Teil 2: Quersumme einer 4-stelligen Zahl (z. B. "4725" ergibt 4 + 7 + 2 + 5 = 18)
# Praxisbeispiel: Eingaben mit .strip() bereinigen und mit len()/isdigit() prüfen ist Standard bei
# PIN- und TAN-Feldern im Online-Banking sowie bei der Prüfziffer-Berechnung von Kreditkarten oder ISBN-Nummern.
# .strip() entfernt versehentliche Leerzeichen oder Zeilenumbrüche am Anfang und Ende der Eingabe.
zahl_text = input("\nBitte gib eine 4-stellige Zahl ein (z. B. 4725): ").strip()

# if prüft eine Bedingung: Beide Teilbedingungen müssen wegen "and" gleichzeitig wahr (True) sein:
# 1. len(zahl_text) == 4: Die Zeichenkette besteht aus genau 4 Zeichen (== vergleicht auf Gleichheit).
# 2. zahl_text.isdigit(): Alle Zeichen in der Zeichenkette sind reine Ziffern (0 bis 9).
if len(zahl_text) == 4 and zahl_text.isdigit():
    # Über den Index [0] bis [3] greifen wir auf die 1., 2., 3. und 4. Ziffer als Einzelzeichen (str) zu.
    # int(...) wandelt jedes Einzelzeichen in eine echte Ganzzahl (int) um, damit Python damit rechnen kann.
    z1 = int(zahl_text[0])
    z2 = int(zahl_text[1])
    z3 = int(zahl_text[2])
    z4 = int(zahl_text[3])
    # Alle vier einzelnen Ganzzahlen zur Quersumme addieren.
    quersumme = z1 + z2 + z3 + z4
    # Ergebnis und Rechenweg mit einem f-String ausgeben.
    print(f"Quersumme von {zahl_text}: {quersumme} ({z1} + {z2} + {z3} + {z4})")
else:
    # Der else-Zweig wird ausgeführt, wenn die if-Bedingung oben falsch (False) war.
    print("Bitte genau 4 Ziffern ohne Leerzeichen eingeben (z. B. 4725)!")
