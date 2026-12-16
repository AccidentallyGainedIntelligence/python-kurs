class Bankkonto:
    # Ein Bankkonto hat einen Inhaber, Kontonummer und Kontostand
    def __init__(self, inhaber, kontonummer):
        self.inhaber = inhaber             # public
        self._kontonummer = kontonummer    # protected (Konvention)
        self.__kontostand = 0.0            # private

    # einzahlen() ruft die private Methode __betrag_pruefen() auf
    # das funktioniert, weil der Aufruf aus derselben Klasse kommt
    def einzahlen(self, betrag):
        if self.__betrag_pruefen(betrag):
            self.__kontostand += betrag

    def get_kontostand(self):
        return self.__kontostand

    # __betrag_pruefen ist als Private markiert
    def __betrag_pruefen(self, betrag):
        return betrag > 0

# Konto anlegen und Geld einzahlen
konto = Bankkonto("Max", "123456")
konto.einzahlen(500)


print(konto.inhaber)
print(konto._kontonummer)
# print(konto.__kontostand) # man kann nicht direkt auf __kontostand zugreifen

print(konto.get_kontostand())

konto.einzahlen(-100)
print(konto.get_kontostand())

# die private Methode kann nicht von außen aufgerufen werden
# konto.__betrag_pruefen(100) # name mangling
print(konto._Bankkonto__kontostand)