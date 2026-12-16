"""
Kapitel 05 – Vertiefung: Münzwechsel mit möglichst wenigen Münzen.

Aufgabe:
Einen Euro-Betrag als Kommazahl (z. B. 2.85) einlesen und mit möglichst
wenigen Münzen (2 €, 1 €, 50 c, 20 c, 10 c, 5 c) aufteilen.
Zur Vermeidung von Float-Rundungsfehlern wird intern in ganzen Cent gerechnet.
"""

# Praxisbeispiel: Wechselgeldberechnung in Fahrkartenautomaten, Parkscheinautomaten, Selbstbedienungskassen
# und Geldautomaten (dort für Banknoten), um Beträge mit möglichst wenigen Münzen oder Scheinen auszugeben.
# Das Umrechnen in ganze Cent statt Euro-Kommazahlen (float) ist Standardpraxis in Kassen-, Buchhaltungs-
# und Online-Shop-Software, damit Rundungsfehler bei Geldbeträgen zuverlässig vermieden werden.

# Geldbetrag als Kommazahl (float) einlesen, z. B. 2.85.
betrag = float(input("Geldbetrag in Euro (z. B. 2.85): "))

# Umrechnung in ganze Cent:
# Kommazahlen (float) haben im Computer kleine Rundungsungenauigkeiten (z. B. 1.34 * 100 kann 134.00000000000003 sein).
# round(...) rundet sauber auf die nächste ganze Cent-Zahl (hier 134).
rest_cent = round(betrag * 100)

# --- Lösung 1: Liste aus Tupeln (Anzeigename, Wert in Cent), von groß nach klein sortiert ---
# Durch die Reihenfolge von der größten zur kleinsten Münze (Greedy-Verfahren / gieriges Verfahren)
# werden automatisch möglichst wenige Münzen verwendet.
muenzen = [
    ("2 €", 200),
    ("1 €", 100),
    ("50 c", 50),
    ("20 c", 20),
    ("10 c", 10),
    ("5 c", 5),
]

# ":.2f" gibt den Betrag immer mit genau 2 Nachkommastellen aus (z. B. 1.3 -> 1.30).
print(f"Münzaufteilung für {betrag:.2f} €:")
# Jedes Tupel wird beim Durchlauf direkt in 'name' (z. B. "2 €") und 'wert' (z. B. 200) entpackt.
for name, wert in muenzen:
    # // ist die Ganzzahldivision: Wie oft passt der Münzwert komplett in rest_cent?
    # Beispiel: 134 // 100 ergibt 1 (also eine 1-€-Münze).
    anzahl = rest_cent // wert
    if anzahl > 0:
        print(f" - {anzahl}x {name}")
        # %= ist die Modulo-Zuweisung (Kurzform für: rest_cent = rest_cent % wert).
        # % berechnet den Divisionsrest, der nach Abzug dieser Münzen noch übrig bleibt.
        # Beispiel: 134 % 100 ergibt 34 Cent Rest.
        rest_cent %= wert

# Falls Cent übrig bleiben, die kleiner als die kleinste verfügbare Münze (5 c) sind (z. B. 4 c):
if rest_cent > 0:
    print(f"Restbetrag (kleiner als 5 c): {rest_cent} c")

# --- Lösung 2 (Alternative): Dictionary statt Tupel-Liste ---
# Unterschied zu Lösung 1:
# - Die Münzwerte stehen nur als Zahlen in einer einfachen Liste (muenzen_alt).
# - Die Ergebnisse werden zuerst in einem Dictionary 'ausgabe' gesammelt (Schlüssel = Münzwert in Cent, Wert = Anzahl).
# - Erst danach folgt eine zweite Schleife für die formatierte Ausgabe.
cent_betrag = int(round(betrag * 100))
muenzen_alt = [200, 100, 50, 20, 10, 5]
ausgabe = {}  # Leeres Dictionary für die berechneten Stückzahlen, z. B. {100: 1, 20: 1, 10: 1}.

for muenze in muenzen_alt:
    # Mit // berechnen, wie viele Münzen dieses Typs in den aktuellen Restbetrag passen.
    anzahl = cent_betrag // muenze
    if anzahl > 0:
        # Neuen Eintrag im Dictionary anlegen: Schlüssel ist der Cent-Wert, Wert ist die Anzahl.
        ausgabe[muenze] = anzahl
        # Bereits abgedeckten Betrag vom Rest abziehen (entspricht cent_betrag %= muenze).
        cent_betrag -= anzahl * muenze

print("\nAlternative – Münzausgabe mit möglichst wenigen Münzen:")
# Alle Münzwerte in der ursprünglichen Reihenfolge durchgehen und prüfen, ob sie im Dictionary vorkommen.
for muenze in muenzen_alt:
    if muenze in ausgabe:
        # Münzen ab 100 Cent werden per Ganzzahldivision (// 100) als Euro angezeigt, kleinere direkt als Cent.
        if muenze >= 100:
            print(f"{ausgabe[muenze]} × {muenze // 100}€")
        else:
            print(f"{ausgabe[muenze]} × {muenze}c")
