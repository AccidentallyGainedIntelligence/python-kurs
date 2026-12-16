"""Kapitel 01 · Theorie 1: Konsolenausgaben mit print() und erste Variablen."""

# Einfache Textausgabe im Terminal
print("Hallo")

# Variablen wechseln ihren Datentyp in Python dynamisch
x = 10
x = "Hallo"
print(x)

x = 1.5
print(x)

# Mehrere Werte ausgeben: Standard-Leerzeichen, eigenes Trennzeichen (sep) und Zeilenende (end)
print(x, 1, "Text")
print(x, 1, "Text", sep="-")

print("Hallo", end=" ")
print("Welt")
