"""
Kapitel 05 – Vertiefung: Zahlenpyramide mit variabler Zeilenanzahl.

Aufgabe:
Eine gewünschte Zeilenzahl einlesen und pro Zeile die jeweilige Zeilennummer
so oft wiederholen, wie die Nummer angibt (Zeile 1: 1, Zeile 2: 22, usw.).
"""

# Praxisbeispiel: Textbasierte Ausgaben und Formatierungen in Kommandozeilen-Tools (CLI-Programmen),
# z. B. Fortschrittsbalken ("#" * fortschritt), Einrückungen in Verzeichnis-Baumansichten oder einfache
# Text-Balkendiagramme in Terminal-Ausgaben und Log-Berichten.

# Gewünschte Höhe (Anzahl der Zeilen) als ganze Zahl einlesen.
zeilen = int(input("Anzahl der Zeilen: "))

# range(1, zeilen + 1) zählt von 1 bis einschließlich 'zeilen' (z. B. 1, 2, 3, 4, 5).
# Der Startwert 1 ist wichtig, weil die erste Zeile mit "1" beginnt und nicht mit "0".
for i in range(1, zeilen + 1):
    # str(i) wandelt die Zahl i in Text um (z. B. 3 -> "3").
    # Der Operator * bei einem String wiederholt diesen Text i-mal: "3" * 3 ergibt "333".
    # (Ohne str() würde i * i rechnen, also 3 * 3 = 9 statt "333".)
    print(str(i) * i)
