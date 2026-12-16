"""
Kapitel 04 – Praxisaufgabe: Tupel verketten und auf verschachtelte Elemente zugreifen.

Aufgabe:
- Zwei getrennte Tupel (10, 20) und (30, 40) zu einem neuen gemeinsamen Tupel verbinden.
- Aus dem verschachtelten Tupel ("Apfel", [12, 24, 36], (7, 14, 21)) gezielt die
  Werte 24 und 14 auslesen und ausgeben.
"""

# Teil 1: Ein Tupel wird mit runden Klammern (...) erzeugt.
# Im Gegensatz zu Listen sind Tupel unveränderbar (immutable): Einzelne Elemente lassen sich nicht überschreiben.
# Praxisbeispiel: Unveränderliche Tupel werden in Programmen für feste Werte genutzt, die sich nicht versehentlich ändern dürfen — z. B. GPS-Koordinaten (Breitengrad, Längengrad), RGB-Farbwerte (255, 128, 0) oder feste Server-Konfigurationen.
tupel_a = (10, 20)
tupel_b = (30, 40)

# Mit dem Plus-Operator (+) werden zwei Tupel zu einem neuen Tupel (10, 20, 30, 40) verbunden.
# tupel_a und tupel_b bleiben dabei unverändert.
verbunden = tupel_a + tupel_b
print("Zusammengeführtes Tupel:", verbunden)

# Teil 2: Ein Tupel kann verschiedene Datentypen gleichzeitig enthalten.
# Hier: Index 0 ist ein String ("Apfel"), Index 1 ist eine Liste ([12, 24, 36]), Index 2 ist ein Tupel ((7, 14, 21)).
daten_tupel = ("Apfel", [12, 24, 36], (7, 14, 21))

# Verschachtelter Zugriff mit zwei Index-Klammern hintereinander:
# daten_tupel[1] liefert die innere Liste [12, 24, 36].
# Das zweite [1] greift in dieser Liste auf Index 1 zu (Python zählt ab 0), also auf den Wert 24.
# Praxisbeispiel: Antworten von Web-Schnittstellen (APIs) oder Datenbankabfragen sind oft verschachtelt (z. B. ein Kundendatensatz mit Bestellliste); über doppelte Indizes liest ein Programm gezielt einen einzelnen Unterwert aus.
wert_24 = daten_tupel[1][1]

# daten_tupel[2] liefert das innere Tupel (7, 14, 21).
# Das zweite [1] greift in diesem Tupel auf Index 1 zu, also auf den Wert 14.
wert_14 = daten_tupel[2][1]

# Gibt die beiden ausgelesenen Werte aus.
print("Wert 24:", wert_24)
print("Wert 14:", wert_14)
