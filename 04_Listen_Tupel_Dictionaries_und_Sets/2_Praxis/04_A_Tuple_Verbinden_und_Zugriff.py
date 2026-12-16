"""Kapitel 04 · Praxis 4: Tupel verketten (+) und auf verschachtelte Elemente zugreifen."""

# Zwei Tupel mit + zu einem neuen Tupel verbinden
tupel_a = (10, 20)
tupel_b = (30, 40)
verbunden = tupel_a + tupel_b
print("Zusammengeführtes Tupel:", verbunden)

# Verschachtelter Zugriff auf innere Liste [1][1] und inneres Tupel [2][1]
daten_tupel = ("Apfel", [12, 24, 36], (7, 14, 21))
wert_24 = daten_tupel[1][1]
wert_14 = daten_tupel[2][1]

print("Wert 24:", wert_24)
print("Wert 14:", wert_14)
