"""
Kapitel 01 – Praxisaufgabe: Erste Konsolenausgabe und mehrzeiliges Zeichenmuster.

Aufgabe:
- Einen kurzen Begrüßungstext ("Hallo, Welt!") im Terminal ausgeben.
- Anschließend ein mehrzeiliges Zeichenmuster mit sauber ausgerichteten
  Leerzeichen Zeile für Zeile auf der Konsole darstellen.
"""

# Teil 1: Klassische erste Konsolenausgabe
# Praxisbeispiel: Kommandozeilen-Programme (z. B. Installationsskripte oder Server-Logs)
# geben Statusmeldungen Zeile für Zeile über print() im Terminal aus.
# print(...) gibt den Text in den Anführungszeichen (eine Zeichenkette / str) auf dem Bildschirm aus.
# Nach jedem print()-Aufruf springt Python automatisch in die nächste Zeile.
print("Hallo, Welt!")

# Ein leeres print() ohne Text erzeugt genau eine leere Zeile als optische Trennung.
print()  # Leerzeile als Trennung

# Teil 2: Zeichenmuster Zeile für Zeile ausgeben
# Praxisbeispiel: Exakte Leerzeichen in mehrzeiliger Textausgabe nutzt man bei Startbannern
# im Terminal, Kassenbons aus Bondruckern oder tabellarischen Server-Berichten.
# Jeder print()-Aufruf druckt genau eine Zeile des Musters.
# Leerzeichen innerhalb der Anführungszeichen werden exakt mitausgegeben, damit das Muster ausgerichtet bleibt.
print("    /\\")
print("   /  \\")
print("  /____\\")
print("  | [] |")
print("  |____|")
