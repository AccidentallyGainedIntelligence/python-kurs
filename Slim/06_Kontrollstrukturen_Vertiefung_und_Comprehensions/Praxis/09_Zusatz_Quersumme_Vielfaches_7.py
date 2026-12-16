"""Kapitel 06 – Vertiefung: Zahlen mit durch 7 teilbarer Quersumme (10 bis 500). (Slim)."""


ergebnis_lang = []
for zahl in range(10, 501):
    quersumme = 0
    for ziffer in str(zahl):
        quersumme += int(ziffer)

    if quersumme % 7 == 0:
        ergebnis_lang.append(zahl)

ergebnis_kurz = [
    zahl
    for zahl in range(10, 501)
    if sum(int(ziffer) for ziffer in str(zahl)) % 7 == 0
]

print("Anzahl Treffer (Langform):", len(ergebnis_lang))
print("Anzahl Treffer (Kurzform):", len(ergebnis_kurz))
print("Beide Listen identisch?:", ergebnis_lang == ergebnis_kurz)
print("Erste 15 Treffer:", ergebnis_kurz[:15])
print("Letzte 10 Treffer:", ergebnis_kurz[-10:])
