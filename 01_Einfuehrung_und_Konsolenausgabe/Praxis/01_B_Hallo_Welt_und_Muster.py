r"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 01 · PRAXIS 1
  Erste Konsolenausgabe und mehrzeiliges Zeichenmuster
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Einen kurzen Begrüßungstext ("Hallo, Welt!") mit print() im Terminal
     ausgeben.
  2. Mit einem leeren print()-Aufruf gezielt eine Leerzeile erzeugen.
  3. Ein mehrzeiliges Zeichenmuster mit exakt gesetzten Leerzeichen und
     maskiertem Backslash (\\) sauber ausgerichtet darstellen.

Stell dir vor, wir schreiben ein kleines Terminal-Werkzeug oder ein
Start-Skript für einen Server. Bevor die eigentliche Arbeit beginnt, soll das
Programm kurz grüßen und ein sauber ausgerichtetes Startbanner anzeigen:

  print("Hallo, Welt!")   ──►  Begrüßung in Zeile 1
  print()                 ──►  Leerzeile als ruhiger Abstand
  print("    /\\")        ──►  Erste Zeile des mehrzeiligen Musters

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  print()    │ Eingebaute Funktion zur Konsolenausgabe: Gibt übergebene Werte
             │ aus und springt danach automatisch in die nächste Zeile.

  str        │ Kurz für "String" (Zeichenkette) — Text in Anführungszeichen,
             │ bei dem auch jedes Leerzeichen exakt mitgespeichert wird.

  Escape     │ Sonderzeichen-Schreibweise mit Backslash (\): Da ein einzelner
  (\\)       │ Backslash Spezialbefehle einleitet, schreiben wir \\ für einen
             │ echten sichtbaren Schrägstrich nach links.
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR STARTEN MIT DER KLASSISCHEN BEGRÜSSUNG UND EINER LEERZEILE
# ──────────────────────────────────────────────────────────────────────────────
#  Zuerst geben wir "Hallo, Welt!" im Terminal aus. Danach rufen wir print()
#  ganz ohne Inhalt auf — das erzeugt genau eine saubere Leerzeile als
#  Abstand zum folgenden Zeichenmuster.

print("Hallo, Welt!")

print()


# ──────────────────────────────────────────────────────────────────────────────
#  2 · WIR ZEICHNEN EIN MEHRZEILIGES MUSTER ZEILE FÜR ZEILE
# ──────────────────────────────────────────────────────────────────────────────
#  Jeder print()-Aufruf druckt exakt eine Zeile. Alle Leerzeichen innerhalb
#  der Anführungszeichen werden unverändert übernommen, damit die Kanten
#  untereinander genau auf einer Linie bleiben.
#  Wichtig: Ein doppelter Backslash (\\) im Code erscheint im Terminal als
#  genau ein sichtbarer Backslash (\):
#
#      Im Code:     "    /\\"      ──►  Im Terminal:     /\
#      Im Code:     "   /  \\"     ──►  Im Terminal:    /  \

print("    /\\")
print("   /  \\")
print("  /____\\")
print("  | [] |")
print("  |____|")


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Zeilenumbruch durch print():
#     Jeder Aufruf von print() beendet die Ausgabe standardmäßig mit einem
#     Zeilenumbruch; ein leerer Aufruf print() erzeugt genau eine Leerzeile.
#
#  2. Leerzeichen in Zeichenketten (str):
#     Alle Zeichen innerhalb von Anführungszeichen — einschließlich führender
#     Leerzeichen — sind Bestandteil der Zeichenkette und werden exakt so
#     ausgegeben.
#
#  3. Maskierung von Sonderzeichen (Escape-Sequenzen):
#     Der Backslash (\) leitet Escape-Sequenzen ein (z. B. \n für Zeilenumbruch).
#     Soll ein Backslash selbst ausgegeben werden, muss er als \\ maskiert
#     werden.
#
# ══════════════════════════════════════════════════════════════════════════════
