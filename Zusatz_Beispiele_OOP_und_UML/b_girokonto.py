class Bankkonto:
    def __init__(self, inhaber, kontonummer):
        self.inhaber = inhaber             # public
        self._kontonummer = kontonummer    # protected (Konvention)
        self.__kontostand = 0.0            # private

    def einzahlen(self, betrag):
        if self.__betrag_pruefen(betrag):
            self.__kontostand += betrag

    def get_kontostand(self):
        return self.__kontostand

    def __betrag_pruefen(self, betrag):
        return betrag > 0

    
# Ein Girokont IST EIN Bankkonto (i.e. erbt von Bankkonto)
class Girokonto(Bankkonto):
    def anzeigen(self):
        print(self.inhaber)
        print(self._kontonummer) # _kontonummer ist protected
        print(self.get_kontostand()) # sauberer Aufruf über die öffentliche Methode


girokonto = Girokonto("Anna", "789012")
girokonto.einzahlen(200)
girokonto.anzeigen()

# Direkter Zugriff auf das private Attribut, wird zwar durch Name-Mangling
# erschwert, aber nicht technisch verhindert, wenn man die Namenskonvention
# kennt, kann man trotzdem darauf zugreifen
print(girokonto._Bankkonto__kontostand)