"""Kapitel 04 – Praxisaufgabe: Tupel verketten und auf verschachtelte Elemente zugreifen. (Slim)."""


tupel_a = (10, 20)
tupel_b = (30, 40)

verbunden = tupel_a + tupel_b
print("Zusammengeführtes Tupel:", verbunden)

daten_tupel = ("Apfel", [12, 24, 36], (7, 14, 21))

wert_24 = daten_tupel[1][1]

wert_14 = daten_tupel[2][1]

print("Wert 24:", wert_24)
print("Wert 14:", wert_14)
