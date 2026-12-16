"""
Kapitel 03 – Übung: Zwei Wörter mit + und einem Leerzeichen verbinden.

Aufgabe:
Zwei getrennte Zeichenketten (hier "Guten" und "Tag") mithilfe des
Plus-Operators und eines dazwischenliegenden Leerzeichens zu einem
zusammenhängenden Text verketten und ausgeben.
"""

# Zwei Zeichenketten (str) in eigenen Variablen speichern.
wort1 = "Guten"
wort2 = "Tag"

# Der Operator + verbindet bei Zeichenketten (str) die Texte direkt ohne automatisches Leerzeichen.
# Praxisbeispiel: Zwei Textfelder mit einem Leerzeichen dazwischen zu verbinden nutzen Formulare,
# um Vorname und Nachname zu einem vollständigen Namen oder Postleitzahl und Ort zu einer Versandzeile zusammenzusetzen.
# Deshalb wird ein Leerzeichen " " als eigene Zeichenkette dazwischen gesetzt:
# Erst "Guten" + " " ergibt "Guten ", danach + "Tag" ergibt "Guten Tag".
ergebnis = wort1 + " " + wort2

# Den zusammengesetzten Text über die Variable ergebnis auf dem Bildschirm ausgeben.
print(ergebnis)
