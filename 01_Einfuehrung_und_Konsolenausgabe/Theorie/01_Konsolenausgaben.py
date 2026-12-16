"""
Kapitel 01 – Grundlagen: Konsolenausgaben mit print() und erste Variablen.

Python ist eine interpretierte Programmiersprache:
Der Code wird Zeile für Zeile von oben nach unten ausgeführt.
"""

# ------------------------------------------------------------------------------
# 1. Einfache Ausgabe im Terminal
# ------------------------------------------------------------------------------
# "Hallo" allein ist nur ein Text (String) – ohne print() sieht man nichts.
print("Hallo")

# ------------------------------------------------------------------------------
# 2. Variablen können ihren Typ jederzeit wechseln
# ------------------------------------------------------------------------------
x = 10          # Ganzzahl (Integer / int)
x = "Hallo"     # Jetzt ist x plötzlich ein Text (String / str)
print(x)

x = 1.5         # Jetzt ist x eine Kommazahl (Float)
print(x)

# ------------------------------------------------------------------------------
# 3. Mehrere Werte ausgeben: sep (Trennzeichen) und end (Zeilenende)
# ------------------------------------------------------------------------------
# Standardmäßig trennt print() mehrere Werte mit einem Leerzeichen:
print(x, 1, "Text")

# Mit sep="-" (Separator = Trennzeichen) ersetzt du das Leerzeichen durch "-":
print(x, 1, "Text", sep="-")

# Standardmäßig macht print() am Ende automatisch eine neue Zeile (\n).
# Mit end=" " bleibt Python in derselben Zeile und hängt nur ein Leerzeichen an:
print("Hallo", end=" ")
print("Welt")  # Steht direkt hinter "Hallo " in derselben Zeile!
