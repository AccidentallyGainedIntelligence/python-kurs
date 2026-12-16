# Artikel kennt nur seinen Namen und Preis und weiß nichts vom Warenkorb
class Artikel:
    def __init__(self, name: str, preis: float):
        self.name = name
        self.preis = preis


# Warenkorb merkt sich seine Artikel
class Warenkorb:
    def __init__(self):
        self.positionen: list[Artikel] = []  # gerichtete Assoziation 1 -> 0..*

    def hinzufuegen(self, artikel: Artikel):
        self.positionen.append(artikel)

    # Preise der Artikel im Warenkorb aufsummieren
    def summe(self) -> float:
        return sum(a.preis for a in self.positionen)

# Warenkorb anlegen und mit Artikeln füllen
korb = Warenkorb()
korb.hinzufuegen(Artikel("Buch", 29.90))
korb.hinzufuegen(Artikel("Stift", 1.50))

# Gesamtpreis berechnen
print(korb.summe())  # 31.4