"""Kapitel 05 – Vertiefung 9: Münzwechsel mit möglichst wenigen Münzen."""

# Geldbetrag einlesen und zur Vermeidung von Rundungsfehlern in ganze Cent umrechnen
betrag = float(input("Geldbetrag in Euro (z. B. 2.85): "))
rest_cent = round(betrag * 100)

# Lösung 1: Greedy-Aufteilung über eine absteigend sortierte Tupel-Liste
muenzen = [
    ("2 €", 200),
    ("1 €", 100),
    ("50 c", 50),
    ("20 c", 20),
    ("10 c", 10),
    ("5 c", 5),
]

print(f"Münzaufteilung für {betrag:.2f} €:")
for name, wert in muenzen:
    anzahl = rest_cent // wert
    if anzahl > 0:
        print(f" - {anzahl}x {name}")
        rest_cent %= wert

if rest_cent > 0:
    print(f"Restbetrag (kleiner als 5 c): {rest_cent} c")

# Lösung 2 (Alternative): Stückzahlen zuerst in einem Dictionary sammeln
cent_betrag = int(round(betrag * 100))
muenzen_alt = [200, 100, 50, 20, 10, 5]
ausgabe = {}

for muenze in muenzen_alt:
    anzahl = cent_betrag // muenze
    if anzahl > 0:
        ausgabe[muenze] = anzahl
        cent_betrag -= anzahl * muenze

print("\nAlternative – Münzausgabe mit möglichst wenigen Münzen:")
for muenze in muenzen_alt:
    if muenze in ausgabe:
        if muenze >= 100:
            print(f"{ausgabe[muenze]} × {muenze // 100}€")
        else:
            print(f"{ausgabe[muenze]} × {muenze}c")
