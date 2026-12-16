"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 05 · VERTIEFUNG 9
  Wechselgeld mit möglichst wenigen Münzen berechnen (Greedy-Prinzip)
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Verstehen, warum Geldbeträge im Programm sicher in ganze Cent umgerechnet
     werden, statt direkt mit float-Kommazahlen zu subtrahieren.
  2. Mit Ganzzahldivision (//) und Modulo (%) das gierige (Greedy-)Verfahren
     von der größten zur kleinsten Münze umsetzen.
  3. Zwei Datenstrukturen im Vergleich erleben: direkte Ausgabe per Tupel-Liste
     vs. Zwischenspeicherung in einem Dictionary.

Stell dir vor, ein Fahrkarten- oder Parkscheinautomat muss 2,85 € Wechselgeld
herausgeben. Damit niemand 57 einzelne 5-Cent-Münzen bekommt, prüft der Automat
zuerst die größte verfügbare Münze (2 €), zieht sie ab und arbeitet sich dann
Schritt für Schritt nach unten vor.

So schrumpft der Restbetrag bei 2,85 € (= 285 Cent):

  285 c ──(// 200)──▶ 1× 2 €   │ Rest: 285 % 200 = 85 c
   85 c ──(// 100)──▶ 0× 1 €   │ Rest:  85 c
   85 c ──(//  50)──▶ 1× 50 c  │ Rest:  85 %  50 = 35 c
   35 c ──(//  20)──▶ 1× 20 c  │ Rest:  35 %  20 = 15 c
   15 c ──(//  10)──▶ 1× 10 c  │ Rest:  15 %  10 =  5 c
    5 c ──(//   5)──▶ 1×  5 c  │ Rest:   0 c (fertig!)

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  round()    │ Rundet eine Gleitkommazahl sauber auf die nächste ganze Zahl,
             │ damit z. B. 1.34 * 100 (= 134.00000000000003) exakt 134 ergibt.

  Tupel      │ Ein unveränderliches Paar wie ("2 €", 200). In einer for-Schleife
             │ entpacken wir es direkt in zwei Variablen: for name, wert in ...

  //         │ Ganzzahldivision: Berechnet, wie oft ein Münzwert komplett in
             │ den Restbetrag hineinpasst (z. B. 285 // 200 ergibt 1).

  %=         │ Modulo-Zuweisung: Behält genau den unverteilten Restbetrag
             │ übrig (Kurzform für rest_cent = rest_cent % wert).

  Greedy     │ "Gieriger" Algorithmus: Wählt in jedem Schritt immer die lokal
             │ größte passende Münze, um die Gesamtzahl klein zu halten.
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR LESEN DEN EURO-BETRAG EIN UND RECHNEN IN GANZE CENT UM
# ──────────────────────────────────────────────────────────────────────────────
#  Gleitkommazahlen (float) können binäre Rundungsfehler enthalten. Darum
#  rechnen wir den Betrag gleich zu Beginn mit round(betrag * 100) in ganze
#  Cent um und arbeiten anschließend nur noch mit exakten Ganzzahlen.

betrag = float(input("Geldbetrag in Euro (z. B. 2.85): "))
rest_cent = round(betrag * 100)


# ──────────────────────────────────────────────────────────────────────────────
#  2 · LÖSUNG 1: ABSTEIGENDE TUPEL-LISTE MIT DIREKTER AUSGABE
# ──────────────────────────────────────────────────────────────────────────────
#  Jede Münze besteht aus ihrem Anzeigenamen und ihrem Cent-Wert. Weil die
#  Liste absteigend sortiert ist, greift unsere Schleife automatisch zuerst zu
#  den größten Münzen. Bleiben am Ende weniger als 5 Cent übrig, melden wir den
#  kleinen Restbetrag separat.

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


# ──────────────────────────────────────────────────────────────────────────────
#  3 · LÖSUNG 2 (ALTERNATIVE): ZWISCHENSPEICHERUNG IN EINEM DICTIONARY
# ──────────────────────────────────────────────────────────────────────────────
#  In größeren Programmen trennen wir Berechnung und Anzeige gern sauber.
#  Hier sammeln wir zuerst alle Stückzahlen im Dictionary "ausgabe"
#  (Schlüssel = Cent-Wert, Wert = Stückzahl) und geben sie erst in einer
#  zweiten Schleife formatiert aus.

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


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Geldbeträge als Ganzzahlen (Cent):
#     Gleitkommazahlen (float) verursachen bei Dezimalbrüchen Rundungsfehler.
#     Das Rechnen in kleinster Währungseinheit (int) verhindert diese Fehler.
#
#  2. Zusammenspiel von // und %:
#     Die Ganzzahldivision (//) liefert die Stückzahl, der Modulo-Operator (%)
#     den verbleibenden Restbetrag für die nächstkleinere Einheit.
#
#  3. Trennung von Verarbeitung und Ausgabe:
#     Das Speichern der Ergebnisse in einem Dictionary trennt Logik und
#     Darstellung – ideal, wenn die Daten später weiterverarbeitet werden.
#
# ══════════════════════════════════════════════════════════════════════════════
