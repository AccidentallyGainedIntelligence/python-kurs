"""
Kapitel 02 – Praxisaufgabe: Arithmetische Operatoren und Alltagsrechnungen.

Aufgabe:
- Alle sieben arithmetischen Operatoren an zwei Beispielzahlen vorführen.
- Einen Punktestand schrittweise mit `+=` erhöhen.
- Den Durchschnitt aus drei Prüfungsnoten runden.
- Eine Anzahl von Tagen in Minuten umrechnen.
"""

# ------------------------------------------------------------------------------
# Teil 1: Alle 7 Operatoren mit x = 14 und y = 3
# Praxisbeispiel: An einer Supermarktkasse berechnet // die Anzahl ganzer Euro-Scheine beim
# Wechselgeld und % den Restbetrag; ** wird bei Zinseszinsrechnern oder Speichergrößen (2 ** 10 = 1024 Bytes) genutzt.
# ------------------------------------------------------------------------------
# Zwei Ganzzahlen (int) in den Variablen x und y speichern.
x = 14
y = 3
print("=== Teil 1: Operatoren ===")
# + addiert beide Zahlen: 14 + 3 ergibt 17 (int).
print("Addition (+):", x + y)
# - subtrahiert y von x: 14 - 3 ergibt 11 (int).
print("Subtraktion (-):", x - y)
# * multipliziert beide Zahlen: 14 * 3 ergibt 42 (int).
print("Multiplikation (*):", x * y)
# / teilt x durch y und liefert in Python immer eine Kommazahl (float): 14 / 3 ergibt ca. 4.6667.
print("Division (/):", x / y)
# // teilt ganzzahlig und schneidet die Nachkommastellen ab: 14 // 3 ergibt 4 (int).
print("Ganzzahlige Division (//):", x // y)
# % (Modulo) liefert den Rest der Division: 3 passt 4-mal in 14 (ergibt 12), Rest ist 2.
print("Modulo (%):", x % y)
# ** berechnet die Potenz (x hoch y): 14 * 14 * 14 ergibt 2744 (int).
print("Potenz (**):", x ** y)

# ------------------------------------------------------------------------------
# Teil 2: Punktestand schrittweise mit += erhöhen
# Praxisbeispiel: Der Operator += zählt in Echtzeit laufende Werte hoch, etwa den
# Warenkorb-Gesamtpreis beim Hinzufügen von Artikeln, Schrittzähler in Fitness-Apps oder Spielpunkte.
# ------------------------------------------------------------------------------
# \n am Anfang der Zeichenkette erzeugt zuerst eine Leerzeile als Abstand zum vorherigen Block.
print("\n=== Teil 2: Punktestand ===")
# Startwert 0 (int) in der Variable punktestand speichern.
punktestand = 0
# += ist die Kurzschreibweise für: punktestand = punktestand + 15 (Wert wird um 15 erhöht).
punktestand += 15
print("Nach +15:", punktestand)
# Den aktuellen Wert (15) um weitere 25 erhöhen: neuer Wert ist 40.
punktestand += 25
print("Nach +25:", punktestand)
# Den aktuellen Wert (40) um weitere 8 erhöhen: neuer Wert ist 48.
punktestand += 8
print("Nach +8:", punktestand)

# ------------------------------------------------------------------------------
# Teil 3: Notendurchschnitt aus drei Prüfungen
# Praxisbeispiel: Mittelwert und round(..., 2) berechnen in Online-Shops die durchschnittliche
# Sternebewertung eines Produkts oder in Banking-Apps die durchschnittlichen Monatsausgaben.
# ------------------------------------------------------------------------------
print("\n=== Teil 3: Notendurchschnitt ===")
# Drei Kommazahlen (float) anlegen. In Python schreibt man Kommazahlen immer mit einem Punkt.
note1 = 2.0
note2 = 1.3
note3 = 2.7
# Klammern sorgen dafür, dass zuerst alle drei Noten addiert werden und erst danach durch 3 geteilt wird.
mittelwert = (note1 + note2 + note3) / 3
# round(wert, 2) rundet eine Kommazahl (float) kaufmännisch auf 2 Nachkommastellen.
print("Notendurchschnitt:", round(mittelwert, 2))

# ------------------------------------------------------------------------------
# Teil 4: Tage in Minuten umrechnen (1 Tag = 24 Std., 1 Std. = 60 Min.)
# Praxisbeispiel: Zeitumrechnungen laufen im Hintergrund bei Kalender-Erinnerungen,
# Sitzungs-Timeouts (z. B. automatischer Logout nach 30 Minuten) und Videostreaming-Laufzeiten.
# ------------------------------------------------------------------------------
print("\n=== Teil 4: Tage in Minuten ===")
# Anzahl der Tage als Ganzzahl (int) festlegen.
tage = 5
# Drei Faktoren nacheinander multiplizieren: 5 * 24 = 120 Stunden, 120 * 60 = 7200 Minuten.
minuten = tage * 24 * 60
# Mit einem f-String (f"...") werden die Variablen {tage} und {minuten} direkt in den Satz eingesetzt.
print(f"{tage} Tage entsprechen genau {minuten} Minuten.")
