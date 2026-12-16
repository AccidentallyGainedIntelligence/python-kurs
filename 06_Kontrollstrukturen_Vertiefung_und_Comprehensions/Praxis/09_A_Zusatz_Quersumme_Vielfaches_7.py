"""Kapitel 06 – Vertiefung 9: Zahlen mit durch 7 teilbarer Quersumme (10 bis 500)."""

# Variante 1: Klassische verschachtelte for-Schleife für Quersumme und Filter
ergebnis_lang = []
for zahl in range(10, 501):
    quersumme = 0
    for ziffer in str(zahl):
        quersumme += int(ziffer)

    if quersumme % 7 == 0:
        ergebnis_lang.append(zahl)

# Variante 2: Kompakte List Comprehension mit sum() und Generatorausdruck
ergebnis_kurz = [
    zahl
    for zahl in range(10, 501)
    if sum(int(ziffer) for ziffer in str(zahl)) % 7 == 0
]

# Beide Ergebnisse vergleichen und Stichproben ausgeben
print("Anzahl Treffer (Langform):", len(ergebnis_lang))
print("Anzahl Treffer (Kurzform):", len(ergebnis_kurz))
print("Beide Listen identisch?:", ergebnis_lang == ergebnis_kurz)
print("Erste 15 Treffer:", ergebnis_kurz[:15])
print("Letzte 10 Treffer:", ergebnis_kurz[-10:])
