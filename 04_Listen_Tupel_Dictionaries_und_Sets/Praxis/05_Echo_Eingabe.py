"""
Kapitel 04 – Praxisaufgabe: Echo-Ausgabe mit Benutzereingabe.

Aufgabe:
Einen beliebigen Text über input() einlesen und ihn mit Leerzeichen getrennt
dreimal hintereinander in der Konsole ausgeben.
"""

# input(...) liest die Benutzereingabe aus der Konsole als String (Zeichenkette) ein.
text = input("Welches Wort soll als Echo wiederholt werden? ")

# text + " " hängt ein Leerzeichen an den Text an, damit die Wiederholungen getrennt stehen.
# Der Multiplikations-Operator (* 3) bei Strings wiederholt die Zeichenkette genau dreimal.
# .strip() entfernt das überschüssige Leerzeichen ganz am Ende der letzten Wiederholung.
# Praxisbeispiel: String-Wiederholung mit * wird in Konsolenprogrammen und Berichten genutzt, um Trennlinien (z. B. "-" * 40), Fortschrittsbalken ("#" * 10) oder Einrückungen automatisch zu erzeugen.
print(((text + " ") * 3).strip())
