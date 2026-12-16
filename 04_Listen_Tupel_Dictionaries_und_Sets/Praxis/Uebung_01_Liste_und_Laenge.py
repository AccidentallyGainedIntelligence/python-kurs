"""
Kapitel 04 – Übung: Liste anlegen und Anzahl der Elemente bestimmen.

Aufgabe:
Eine Liste mit vier Farbbezeichnungen anlegen und sowohl die vollständige
Liste als auch deren Länge über len() ausgeben.
"""

# Eine Liste speichert mehrere Werte in einer festen Reihenfolge.
# Eckige Klammern [...] erzeugen eine Liste, Kommas trennen die einzelnen Elemente.
# Die vier Farben sind Strings (Zeichenketten), deshalb stehen sie in Anführungszeichen.
# Praxisbeispiel: In einem Online-Shop werden alle Artikel im Warenkorb oder verfügbare Produktfarben in einer Liste gespeichert.
farben = ["Violett", "Türkis", "Orange", "Grau"]

# print(...) gibt den Text und danach den kompletten Inhalt der Liste in der Konsole aus.
print("Farbenliste:", farben)

# len(farben) zählt, wie viele Elemente sich in der Liste befinden (hier: 4).
# len steht für "length" (Länge).
# Praxisbeispiel: Die Zahl am Warenkorb-Symbol („4 Artikel“) oder die Anzahl ungelesener E-Mails im Posteingang wird mit len() berechnet.
print("Anzahl der Elemente:", len(farben))
