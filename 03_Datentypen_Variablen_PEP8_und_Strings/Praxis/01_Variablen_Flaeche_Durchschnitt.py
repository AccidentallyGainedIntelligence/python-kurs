"""
Kapitel 03 – Praxisaufgabe: Basis-Datentypen, Rechteckfläche und Durchschnitt.

Aufgabe:
- Vier Variablen mit unterschiedlichen Grund-Datentypen anlegen: Zeichenkette (str),
  Ganzzahl (int), Kommazahl (float) und Wahrheitswert (bool).
- Die Fläche eines Rechtecks aus Breite (84.60) und Länge (152.25) berechnen.
- Den arithmetischen Mittelwert aus drei Kommazahlen (2.45, 3.18 und 4.06) bestimmen.
"""

# Teil 1: Vier Grund-Datentypen anlegen und ausgeben
# Praxisbeispiel: Genau diese vier Datentypen stecken in jedem Benutzerprofil einer App –
# Benutzername (str), Alter oder Stückzahl (int), Kontostand oder Messwert (float) und Kontostatus aktiv/gesperrt (bool).
# Jeder Wert in Python hat einen Datentyp, den Python automatisch an der Schreibweise erkennt:
name = "Lukas"             # str (Zeichenkette / Text): steht immer in Anführungszeichen "..."
alter = 31                 # int (Ganzzahl): Zahl ohne Nachkommastellen
grad_in_celsius = 19.5     # float (Kommazahl): in Python immer mit Punkt statt Komma
ist_aktiv = True           # bool (Wahrheitswert): kennt nur True (wahr) oder False (falsch), großgeschrieben

print("=== Basis-Variablen ===")
# Der f-String (f"...") ersetzt jeden Variablennamen in {geschweiften Klammern} durch dessen aktuellen Wert.
print(f"Name: {name} | Alter: {alter} | Temperatur: {grad_in_celsius} °C | Aktiv: {ist_aktiv}")

# Teil 2: Rechteck-Fläche (Breite * Länge)
# Praxisbeispiel: Flächenberechnungen mit float und round(..., 2) nutzen Immobilienportale für
# Wohnflächen, Baumarkt-Apps für den Farbbedarf und CAD-Programme für Grundrisse.
# Beide Maße als Kommazahlen (float) in eigenen Variablen speichern.
breite = 84.60
laenge = 152.25
# breite * laenge multipliziert beide Werte; round(..., 2) rundet das Ergebnis auf 2 Nachkommastellen.
flaeche = round(breite * laenge, 2)
# \n am Anfang sorgt für eine leere Zeile vor der Ausgabe.
print(f"\nFläche ({breite} * {laenge}): {flaeche}")

# Teil 3: Durchschnitt (Mittelwert) von drei Kommazahlen
# Praxisbeispiel: Durchschnittswerte aus mehreren Messpunkten berechnen Wetter-Apps
# (Tagesdurchschnittstemperatur), Lauf-Apps (Durchschnittstempo) und Sensoren in der Gebäudeautomation.
# Mehrfachzuweisung: Drei Variablen erhalten in einer Zeile gleichzeitig ihre Werte (Kommazahlen / float).
z1, z2, z3 = 2.45, 3.18, 4.06
# Klammern erzwingen, dass zuerst addiert wird (Punktrechnung geht sonst vor Strichrechnung).
# Danach teilt / durch 3 und round(..., 2) rundet das Ergebnis auf 2 Nachkommastellen.
durchschnitt = round((z1 + z2 + z3) / 3, 2)
print(f"Durchschnitt von {z1}, {z2}, {z3}: {durchschnitt}")
