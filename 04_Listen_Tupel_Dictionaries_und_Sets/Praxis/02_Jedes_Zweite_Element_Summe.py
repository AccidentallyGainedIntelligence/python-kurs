"""
Kapitel 04 – Praxisaufgabe: Jedes zweite Listenelement auswählen und aufsummieren.

Aufgabe:
Aus einer vorgegebenen Zahlenliste per Slicing nur jedes zweite Element in eine
neue Liste übernehmen und anschließend die Gesamtsumme dieser Auswahl mit sum()
berechnen.
"""

# Beispiel-Liste mit 20 ganzen Zahlen (Indizes 0 bis 19).
input_liste = [
    14, 63, 28, 91, 35, 12, 47, 84, 52, 19,
    66, 8, 31, 75, 44, 27, 59, 82, 16, 70,
]

# Slicing mit [start:stop:step]:
# start ist leer (beginnt automatisch bei Index 0), stop ist leer (läuft bis zum Listenende),
# step ist 2 (springt immer um 2 Positionen weiter: Index 0, 2, 4, 6, ...).
# So entsteht eine neue Liste mit jedem zweiten Element aus input_liste.
# Praxisbeispiel: Bei Sensordaten (z. B. Temperatur- oder Puls-Messwerten pro Sekunde) reduziert Slicing mit Schrittweite die Datenmenge (Downsampling), oder es filtert abwechselnd gespeicherte Messkanäle.
neue_liste = input_liste[::2]

# Die eingebaute Funktion sum(...) addiert alle Zahlen in einer Liste und gibt die Gesamtsumme zurück.
# Praxisbeispiel: In Banking-Apps, Kassenprogrammen oder Fitness-Trackern berechnet sum() die Gesamtausgaben im Monat oder die gesamten Schritte einer Woche.
gesamtsumme = sum(neue_liste)

# Gibt zuerst die gefilterte Liste und danach die berechnete Summe aus.
print("Jedes zweite Element:", neue_liste)
print("Summe der neuen Liste:", gesamtsumme)
