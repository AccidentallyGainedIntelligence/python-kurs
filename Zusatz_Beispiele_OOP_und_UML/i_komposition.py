# Rechnungsposition hat eine Bezeichnung und einen Preis
class Rechnungsposition:
    def __init__(self, bezeichnung, preis):
        self.bezeichnung = bezeichnung
        self.preis = preis

# Rechung hat eine Nummer und eine Liste von Rechnungspositionen
class Rechnung:
    def __init__(self, nummer):
        self.nummer = nummer
        self._positionen = []

    # position_hinzufuegen erstellt eine Rechnungsposition aus Bezeichung und Preis
    # und hängt sie an die Liste an. 
    # Rechnungspositionen können in diesem Modell nicht ohne Rechnung existieren
    def position_hinzufuegen(self, bezeichnung, preis):
        position = Rechnungsposition(bezeichnung, preis) # hier wird die Rechnungsposition erzeugt
        self._positionen.append(position)

    def gesamtpreis(self):
        return sum(p.preis for p in self._positionen)

# Rechnung erstellen und Positionen über die positionen_einfuegen()-Methode 
# erstellen und einfügen
rechnung = Rechnung(1001)

rechnung.position_hinzufuegen("Tastatur", 50)
rechnung.position_hinzufuegen("Maus", 25)

# Preis berechnen
print(rechnung.gesamtpreis())

# Rechnungspositionen werden mit der Rechnung gelöscht
# -> Komposition
del rechnung 