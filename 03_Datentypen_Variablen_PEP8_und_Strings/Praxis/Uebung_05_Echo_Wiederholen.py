"""
Kapitel 03 – Übung: Eine Zeichenkette mehrfach wiederholen.

Aufgabe:
Eine Variable mit einem kurzen Wort (hier "ping") belegen und dieses Wort
viermal direkt hintereinander in derselben Zeile ausgeben.
"""

# "Initialisieren" bedeutet, einer Variable direkt beim Anlegen ihren ersten Wert zuzuweisen.
# Hier wird die Zeichenkette (str) "ping" in der Variable wort gespeichert.
wort = "ping"

# Der Operator * wiederholt eine Zeichenkette (str) so oft wie die angegebene Ganzzahl (int).
# Praxisbeispiel: Zeichenketten mit * zu vervielfachen nutzt man für Trennlinien auf Kassenbons
# ("=" * 32), Fortschrittsbalken im Terminal ("#" * 20) oder Einrückungen in Baumansichten ("  " * tiefe).
# wort * 4 erzeugt also die neue Zeichenkette "pingpingpingping" und print() gibt sie aus.
print(wort * 4)

# Tipp: Mit Leerzeichen zwischen den Wörtern wäre es: print((wort + " ") * 4)
