# Dokument kennt nur seinen Inhalt, sonst nichts
class Dokument:
    def __init__(self, inhalt):
        self.inhalt = inhalt


class Druckservice:

    # Hier wird das Dokument als Parameter übergeben
    # Dadurch entsteht die Dependency, der Drucker muss das Dokument kennen
    # z.B. wissen, wie er den Inhalt auslesen kann, muss es sich aber
    # nicht merken
    def drucken(self, dokument: Dokument):
        # Der Druckservice druckt das Dokument und merkt es sich nicht
        print(f">>>> drucke: {dokument.inhalt}")

# Dokument und Druckservice anlegen
dokument = Dokument("Hallo Welt!")
drucker = Druckservice()

# Dokument als Parameter an die drucken()-Methode übergeben
# Druckservice druckt den Inhalt, speichert das Dokument aber nicht
drucker.drucken(dokument)