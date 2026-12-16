"""
Kapitel 05 – Praxisaufgabe: Vor- und Nachnamen über ihren Listen-Index kombinieren.

Aufgabe:
Zwei gleich lange Listen mit Vornamen und Nachnamen mithilfe einer Schleife
durchlaufen und zu jedem Eintrag den passenden Vor- und Nachnamen anhand
derselben Indexposition gemeinsam ausgeben.
"""

# Praxisbeispiel: Zusammenführen getrennter Spalten aus einer Excel-Tabelle oder einem CSV-Export – z. B. wenn
# Vorname und Nachname in einer Kunden-, Schüler- oder Teilnehmerliste getrennt gespeichert sind und für ein
# Serienschreiben, ein Namensschild oder eine Rechnungsanschrift paarweise zusammengesetzt werden.

# Zwei Listen mit derselben Länge: Die Positionen (Indizes 0, 1, 2, 3) gehören jeweils zusammen.
# Index 0: "Hannah" + "Weber", Index 1: "Jonas" + "Keller", usw.
vorname_liste = ["Hannah", "Jonas", "Miriam", "Lukas"]
nachname_liste = ["Weber", "Keller", "Hofmann", "Bauer"]

# --- Lösung 1: for-Schleife mit range(len(...)) ---
# len(vorname_liste) ergibt 4 (Anzahl der Elemente).
# range(4) erzeugt automatisch die Indexzahlen 0, 1, 2, 3.
# Vorteil der for-Schleife: Sie zählt den Index automatisch hoch und stoppt von selbst am Ende.
for index in range(len(vorname_liste)):
    # Mit dem gleichen Index greifen wir auf den passenden Eintrag in beiden Listen zu.
    print(f"{vorname_liste[index]} {nachname_liste[index]}")

# --- Lösung 2: Alternative mit while-Schleife ---
# Unterschied zur for-Schleife: Bei while müssen wir die Zählvariable selbst anlegen,
# die Abbruchbedingung prüfen und den Zähler am Ende jedes Durchlaufs manuell erhöhen.
zaehler = 0  # Start bei Index 0 (erstes Element einer Python-Liste).
while zaehler < len(vorname_liste):
    # print() mit Komma getrennt gibt beide Werte automatisch mit einem Leerzeichen dazwischen aus.
    print(vorname_liste[zaehler], nachname_liste[zaehler])
    # Wichtig: Zähler um 1 erhöhen, sonst entsteht eine Endlosschleife.
    zaehler += 1

# Leere Zeile zur optischen Trennung ausgeben.
print()