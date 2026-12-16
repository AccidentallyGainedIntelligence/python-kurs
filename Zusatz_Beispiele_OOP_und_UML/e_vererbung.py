# Tier hat einen Namen und kann fressen
class Tier:
    def __init__(self, name):
        self.name = name

    def fressen(self):
        print(f"{self.name} frisst.")


class Hund(Tier): # jeder Hund ist ein Tier, deswegen erbt Hund von Tier
    # Spezialisierung, ein Hund kann bellen (andere Tiere nicht)
    def bellen(self):
        print(f"{self.name} bellt.")

# Hund Bello anlegen und fressen und bellen lassen
hund = Hund("Bello")

hund.fressen()
hund.bellen()

print(isinstance(hund, Tier)) # ist Bello wirklich ein Tier?

# Tier anlegen
tier = Tier("Fabelwesen")

# kann zwar fressen, aber nicht bellen
tier.fressen()
# tier.bellen() # ein Tier kann nicht bellen