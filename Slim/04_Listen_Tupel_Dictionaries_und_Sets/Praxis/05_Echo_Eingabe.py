"""Kapitel 04 – Praxisaufgabe: Echo-Ausgabe mit Benutzereingabe. (Slim)."""


text = input("Welches Wort soll als Echo wiederholt werden? ")

print(((text + " ") * 3).strip())
