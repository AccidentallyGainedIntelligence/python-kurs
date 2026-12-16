"""Kapitel 04 · Praxis 5: Echo-Ausgabe einer Benutzereingabe mit * und .strip()."""

# Text über input() einlesen
text = input("Welches Wort soll als Echo wiederholt werden? ")

# Mit Leerzeichen 3-mal wiederholen und überflüssiges Schluss-Leerzeichen entfernen
print(((text + " ") * 3).strip())
