"""
Kapitel 02 – Praxisaufgabe: Summe von 1 bis n und Paritätsprüfung.

Aufgabe:
- Eine Ganzzahl n festlegen (hier n = 7).
- Die Summe aller natürlichen Zahlen von 1 bis n direkt über die Gaußsche
  Summenformel berechnen: n * (n + 1) // 2.
- Über den Rest bei Division durch 2 prüfen, ob n gerade (Rest 0) oder
  ungerade (Rest 1) ist.
"""

# Variable n anlegen und ihr die Ganzzahl (int) 7 zuweisen.
# Das Gleichheitszeichen (=) bedeutet in Python: Wert rechts unter dem Namen links speichern.
n = 7

# Teil 1: Gaußsche Summenformel (1 + 2 + 3 + 4 + 5 + 6 + 7 = 28)
# Praxisbeispiel: Direkte Formeln mit // statt langer Schleifen werden in Spielen (z. B.
# Gesamterfahrungspunkte bis Level n) genutzt; f-Strings formatieren dabei Statusmeldungen und Kassenbons.
# Zuerst werden die inneren Klammern berechnet: (n + 1) ergibt 8, dann 7 * 8 = 56.
# Der Operator // führt eine Ganzzahldivision aus: 56 // 2 ergibt die Ganzzahl (int) 28.
# Ein einfaches / würde stattdessen die Kommazahl (float) 28.0 liefern.
summe = (n * (n + 1)) // 2

# Das kleine f vor den Anführungszeichen macht daraus einen f-String (formatierte Zeichenkette).
# Werte in geschweiften Klammern wie {n} und {summe} werden direkt durch die gespeicherten Variablenwerte ersetzt.
print(f"Summe von 1 bis {n}: {summe}")

# Teil 2: Der Modulo-Operator (%) berechnet den Rest einer Division.
# Praxisbeispiel: Modulo 2 (% 2) steuert in Excel-Tabellen und Webseiten abwechselnde Zeilenfarben
# (Zebrastreifen) oder verteilt Aufgaben abwechselnd auf zwei Server.
# n % 2 teilt n durch 2 und gibt nur den Rest zurück: 0 bei geraden Zahlen, 1 bei ungeraden Zahlen.
# Bei mehreren Argumenten in print(..., ...) trennt Python die Werte automatisch mit einem Leerzeichen.
print(f"Gerade (0) oder ungerade (1) für n={n}:", n % 2)
