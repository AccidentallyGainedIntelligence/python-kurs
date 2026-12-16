# Schueler kennt seinen Namen und seine Kursteilnahmen
class Schueler:
    def __init__(self, name):
        self.name = name
        self.teilnahmen = []

# Kurs kennt seinen Titel und seine Kursteilnehmer
class Kurs:
    def __init__(self, titel):
        self.titel = titel
        self.teilnahmen = []

# Assoziationsklasse verbindet Schueler mit ihren Kursen
class Kursteilnahme:
    def __init__(self, schueler, kurs, note):
        self.schueler = schueler
        self.kurs = kurs
        self.note = note

        # Beziehung auf beiden Seiten hinterlegen
        schueler.teilnahmen.append(self)
        kurs.teilnahmen.append(self)

# zwei Schueler und zwei Kurse anlegen
maxi = Schueler("Max")
anna = Schueler("Anna")

python = Kurs("Python")
uml = Kurs("UML")

# Schueler zu Kursen anmelden
Kursteilnahme(maxi, python, 1.7)
Kursteilnahme(maxi, uml, 2.3)
Kursteilnahme(anna, python, 1.0)

# Bidirektionale Assoziation, Zugriff von beiden Seiten möglich
# 1. Vom Schüler zu seinen Kursen
print(f"Kurse von {maxi.name}:")

for teilnahme in maxi.teilnahmen:
    print(teilnahme.kurs.titel, teilnahme.note)

# 2. Vom Kurs zu seinen Schülern
print(f"Schueler im Kurs {python.titel}:")

for teilnahme in python.teilnahmen:
    print(teilnahme.schueler.name, teilnahme.note)


# 3. Änderungen sind von beiden Seiten aus sichtbar
maxi.teilnahmen[0].note = 1.3
print(python.teilnahmen[0].note)