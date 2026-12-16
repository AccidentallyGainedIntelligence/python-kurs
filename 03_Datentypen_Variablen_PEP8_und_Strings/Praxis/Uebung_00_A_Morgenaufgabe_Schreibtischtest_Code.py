"""Kapitel 03 · Übung 0: Schreibtischtest (Projektkalkulation) und korrigierte Summenfunktion."""

# Aufgabe 1: Projektkalkulation mit Typverfolgung (int -> float)
grundpreis = 150
anzahl_stunden = 6
rabatt_prozent = 20
teamgroesse = 4

zwischensumme = grundpreis + anzahl_stunden * 50
rabatt_betrag = zwischensumme * rabatt_prozent / 100
endpreis = zwischensumme - rabatt_betrag
anteil_pro_person = endpreis // teamgroesse
rest_euro = endpreis % teamgroesse

print("Zwischensumme:", zwischensumme, f"({type(zwischensumme).__name__})")
print("Rabattbetrag:", rabatt_betrag, f"({type(rabatt_betrag).__name__})")
print("Endpreis:", endpreis, f"({type(endpreis).__name__})")
print("Anteil pro Person:", anteil_pro_person, f"({type(anteil_pro_person).__name__})")
print("Restbetrag:", rest_euro, f"({type(rest_euro).__name__})")


# Aufgabe 2: Korrigierte Summenfunktion (+= statt *=)
def berechne_gesamtbetrag(einzelbetraege):
    gesamtbetrag = 0
    for betrag in einzelbetraege:
        gesamtbetrag += betrag
    return gesamtbetrag


positionen = [35.00, 95.50, 49.50]
print("\nKorrigierter Gesamtbetrag:", berechne_gesamtbetrag(positionen))
