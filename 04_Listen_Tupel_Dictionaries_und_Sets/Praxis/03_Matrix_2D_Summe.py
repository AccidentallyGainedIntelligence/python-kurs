"""
Kapitel 04 – Praxisaufgabe: Gesamtsumme einer 2D-Matrix berechnen.

Aufgabe:
Eine 3x3-Zahlenmatrix als verschachtelte Liste (Liste von Listen) anlegen
und die Summe aller enthaltenen Zahlen ermitteln.
"""

# Eine 2D-Liste (verschachtelte Liste) besteht aus einer äußeren Liste,
# deren Elemente wieder eigene Listen sind. Jede innere Liste bildet eine Zeile der 3x3-Matrix:
# matrix[0] ist [2, 4, 6], matrix[1] ist [8, 10, 12], matrix[2] ist [14, 16, 18].
# Praxisbeispiel: 2D-Listen bilden in Programmen Tabellen wie Excel-Arbeitsblätter, Sitzpläne im Kino oder die Pixelraster digitaler Bilder ab (Zeilen und Spalten).
matrix = [
    [2, 4, 6],
    [8, 10, 12],
    [14, 16, 18],
]

# "for zeile in matrix" geht nacheinander jede innere Liste (Zeile) durch.
# Das innere sum(zeile) berechnet die Summe einer einzelnen Zeile (12, dann 30, dann 48).
# Das äußere sum(...) addiert alle diese Zeilensummen zur Gesamtsumme (12 + 30 + 48 = 90).
# Die Schreibweise "sum(zeile) for zeile in matrix" ist ein Generatorausdruck (kompakte Schleife).
# Praxisbeispiel: In einer Umsatz-Tabelle (Zeilen = Filialen, Spalten = Monate) berechnet diese doppelte Summe den Gesamtumsatz über alle Filialen und Monate.
summe = sum(sum(zeile) for zeile in matrix)

# Gibt die gesamte 2D-Liste und danach die Gesamtsumme (90) aus.
print("Matrix:", matrix)
print("Summe aller Zahlen in der Matrix:", summe)  # 90
