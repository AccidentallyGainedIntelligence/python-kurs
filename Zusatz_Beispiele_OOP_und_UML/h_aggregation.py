# Spieler kennt seinen Namen
class Spieler:
    def __init__(self, name):
        self.name = name

# Manschaft hat einen Namen und eine Spielerliste
class Mannschaft:
    def __init__(self, name):
        self.name = name
        self.spieler = []

    # hinzufuegen() hängt einen Spieler an die Spielerliste an
    def hinzufuegen(self, spieler):
        self.spieler.append(spieler)

# zwei Spieler und eine Mannschaft anlegen und Spieler hinzufügen
spieler1 = Spieler("Max")
spieler2 = Spieler("Anna")

mannschaft = Mannschaft("FC Python")

mannschaft.hinzufuegen(spieler1)
mannschaft.hinzufuegen(spieler2)

# Was passiert mit den Spielern, wenn wir die Mannschaft löschen?
del mannschaft

# Spieler existieren unabhängig von der Mannschaft weiter
# -> Aggregation
print(spieler1.name)
print(spieler2.name)