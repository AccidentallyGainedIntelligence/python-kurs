"""
Kapitel 03 – Übung: Ausführbare Prüfung zum Schreibtischtest und zur Fehleranalyse.
"""

# --- Aufgabe 1: Projektkalkulation (Trace-Prüfung) ---
# Praxisbeispiel: Genau solche mehrstufigen Berechnungen (Grundpreis + Stundensatz, Rabattabzug,
# Aufteilung pro Person) laufen im Hintergrund jeder Rechnungssoftware, bei Handwerker-Angeboten
# oder in Apps zum Aufteilen gemeinsamer Ausgaben.
# Vier Ausgangswerte als Ganzzahlen (int) in Variablen speichern.
grundpreis = 150
anzahl_stunden = 6
rabatt_prozent = 20
teamgroesse = 4

# Punktrechnung geht vor Strichrechnung: zuerst 6 * 50 = 300, dann 150 + 300 = 450 (int).
zwischensumme = grundpreis + anzahl_stunden * 50
# Zuerst 450 * 20 = 9000, dann geteilt durch 100 ergibt 90.0.
# Wichtig: Der einfache Divisionsoperator / erzeugt in Python immer eine Kommazahl (float).
rabatt_betrag = zwischensumme * rabatt_prozent / 100
# Ganzzahl (450) minus Kommazahl (90.0) ergibt automatisch eine Kommazahl (float): 360.0.
endpreis = zwischensumme - rabatt_betrag
# Ganzzahldivision // mit einer Kommazahl (360.0 // 4) schneidet Nachkommastellen ab,
# behält aber den Datentyp Kommazahl (float): Ergebnis ist 90.0.
anteil_pro_person = endpreis // teamgroesse
# Modulo (%) berechnet den Divisionsrest: 360.0 ist ohne Rest durch 4 teilbar, Ergebnis ist 0.0 (float).
rest_euro = endpreis % teamgroesse

# type(wert).__name__ gibt den Namen des Datentyps als Text aus (z. B. "int" oder "float").
# So lässt sich direkt prüfen, ab welchem Rechenschritt ein Wert von int zu float wechselt.
print("Zwischensumme:", zwischensumme, f"({type(zwischensumme).__name__})")
print("Rabattbetrag:", rabatt_betrag, f"({type(rabatt_betrag).__name__})")
print("Endpreis:", endpreis, f"({type(endpreis).__name__})")
print("Anteil pro Person:", anteil_pro_person, f"({type(anteil_pro_person).__name__})")
print("Restbetrag:", rest_euro, f"({type(rest_euro).__name__})")


# --- Aufgabe 2: Korrigierte Summenfunktion ---
# Praxisbeispiel: Eine Funktion, die alle Einzelposten einer Liste aufsummiert, ist der Kern
# jeder Warenkorb-Kasse im Online-Shop und jeder Monatsabrechnung in der Buchhaltung.
# Mit "def" wird eine wiederverwendbare Funktion definiert.
# Sie erwartet eine Liste von Zahlen als Eingabewert (Parameter "einzelbetraege").
def berechne_gesamtbetrag(einzelbetraege):
    # Startwert 0 für die laufende Summe festlegen.
    gesamtbetrag = 0
    # Die for-Schleife geht alle Zahlen in der Liste einzelbetraege der Reihe nach durch.
    # In jedem Durchlauf enthält die Variable betrag den jeweils aktuellen Listenwert.
    for betrag in einzelbetraege:
        # += addiert den aktuellen betrag zum bisherigen gesamtbetrag hinzu.
        gesamtbetrag += betrag  # Korrektur: + statt *
    # return gibt das fertige Endergebnis an die Stelle zurück, an der die Funktion aufgerufen wurde.
    return gesamtbetrag


# Eine Liste (list) wird in eckigen Klammern [...] geschrieben und fasst mehrere Kommazahlen (float) zusammen.
positionen = [35.00, 95.50, 49.50]
# Funktionsaufruf: berechne_gesamtbetrag(positionen) rechnet die Summe aus und print() gibt 180.0 aus.
print("\nKorrigierter Gesamtbetrag:", berechne_gesamtbetrag(positionen))  # 180.0
