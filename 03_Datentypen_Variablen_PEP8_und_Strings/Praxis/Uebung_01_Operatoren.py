"""
Kapitel 03 – Übung: Ganzzahldivision (//), Rest (%) und Potenz (**).

Aufgabe:
Zwei Ganzzahlen (hier a = 23 und b = 5) in Variablen speichern und damit
Ganzzahldivision, Divisionsrest (Modulo) sowie Potenzierung berechnen.
"""

# Zwei Ganzzahlen (int) in den Variablen a und b speichern.
# Das Gleichheitszeichen (=) weist den Wert rechts dem Variablennamen links zu.
a = 23
b = 5

# // ist die Ganzzahldivision: Sie teilt 23 durch 5 und schneidet die Nachkommastellen ab.
# Praxisbeispiel: Ganzzahldivision (//) und Rest (%) berechnen an der Kasse das Wechselgeld
# (volle Scheine und Restbetrag), im Lager volle Kartons plus Reststücke oder im Videostreaming
# volle Minuten und Restsekunden.
# 5 passt genau 4-mal in 23, daher ist das Ergebnis die Ganzzahl (int) 4.
# print(..., ...) gibt zuerst die Beschriftung (str) und direkt dahinter mit Leerzeichen das Ergebnis aus.
print("Ganzzahldivision (23 // 5):", a // b)

# % ist der Modulo-Operator: Er berechnet den Rest der Division 23 durch 5.
# 4 * 5 ergibt 20, bis zur 23 bleibt genau der Rest 3 (int) übrig.
print("Rest (23 % 5):", a % b)

# ** ist der Potenz-Operator ("hoch"): a ** b berechnet 23 hoch 5 = 6436343 (int).
# Praxisbeispiel: Der Potenz-Operator (**) wird in Zinseszinsrechnern, Wachstumsmodellen und bei
# binären Speichergrößen (z. B. 2 ** 10 = 1024 Bytes) verwendet.
print("Potenz (23 ** 5):", a ** b)
