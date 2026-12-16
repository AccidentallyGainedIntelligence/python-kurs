"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 03 · PRAXIS 4
  Benutzereingabe (input), Eingabeprüfung und Quersumme berechnen
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Benutzereingaben über input() einlesen und ihre Zeichenlänge mit len()
     ermitteln.
  2. Eingaben vor der Verarbeitung mit .strip() bereinigen und mit len() sowie
     .isdigit() zuverlässig prüfen (Validierung).
  3. Einzelne Ziffern per Index herauslösen, in int umwandeln und zur
     Quersumme addieren.

Stell dir vor, ein Nutzer tippt eine vierstellige PIN oder Prüfnummer in ein
Formular ein. Bevor wir damit rechnen, müssen wir sicherstellen, dass wirklich
genau vier Ziffern eingegeben wurden:

  Eingabe " 4725 "
     │
     ├──► .strip()              ──► "4725"   (Leerzeichen außen entfernt)
     ├──► len == 4 & isdigit()  ──► True     (gültige 4-stellige Zahl)
     └──► int("4")+int("7")+... ──► 18       (Quersumme)

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  input()    │ Eingebaute Funktion für Tastatureingaben: Sie wartet auf Enter
             │ und liefert das Ergebnis IMMER als Zeichenkette (str) zurück.

  .strip()   │ String-Methode, die versehentliche Leerzeichen oder Umbrüche
             │ am Anfang und Ende einer Eingabe entfernt.

  .isdigit() │ String-Methode, die True liefert, wenn alle Zeichen reine
             │ Ziffern (0 bis 9) sind — sonst False.

  and        │ Logischer Operator ("und"): Die gesamte if-Bedingung ist nur
             │ dann wahr, wenn BEIDE Teilbedingungen gleichzeitig wahr sind.
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR LESEN EINEN TEXT EIN UND ZÄHLEN SEINE ZEICHEN
# ──────────────────────────────────────────────────────────────────────────────
#  input() zeigt unsere Frage im Terminal an und speichert die Antwort als str.
#  len(eingabe) zählt alle enthaltenen Zeichen inklusive Leer- und Satzzeichen.

eingabe = input("Bitte gib ein beliebiges Wort oder einen Satz ein: ")
print(f"Deine Eingabe hat genau {len(eingabe)} Zeichen.")


# ──────────────────────────────────────────────────────────────────────────────
#  2 · WIR PRÜFEN EINE 4-STELLIGE ZAHL UND BERECHNEN IHRE QUERSUMME
# ──────────────────────────────────────────────────────────────────────────────
#  Zuerst hängen wir .strip() direkt an input() an, um versehentliche
#  Leerzeichen abzufangen. Danach prüfen wir zwei Dinge gleichzeitig:
#  Hat die Eingabe genau 4 Zeichen UND bestehen alle Zeichen aus Ziffern?
#  Erst wenn beides stimmt, wandeln wir jede Stelle mit int() um und addieren.

zahl_text = input("\nBitte gib eine 4-stellige Zahl ein (z. B. 4725): ").strip()

if len(zahl_text) == 4 and zahl_text.isdigit():
    z1 = int(zahl_text[0])
    z2 = int(zahl_text[1])
    z3 = int(zahl_text[2])
    z4 = int(zahl_text[3])
    quersumme = z1 + z2 + z3 + z4
    print(f"Quersumme von {zahl_text}: {quersumme} ({z1} + {z2} + {z3} + {z4})")
else:
    print("Bitte genau 4 Ziffern ohne Leerzeichen eingeben (z. B. 4725)!")


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Rückgabetyp von input():
#     Die Funktion input() gibt jede Benutzereingabe unabhängig vom Inhalt
#     stets als Zeichenkette (str) zurück; für Berechnungen ist eine explizite
#     Konvertierung (z. B. int()) erforderlich.
#
#  2. Eingabevalidierung vor der Konvertierung:
#     Durch .strip(), len(...) == 4 und .isdigit() verhindern wir einen
#     Laufzeitfehler (ValueError) bei fehlerhaften Benutzereingaben.
#
#  3. Kontrollstruktur if / else:
#     Die Verzweigung steuert den Programmfluss: Nur bei erfüllter Bedingung
#     wird der if-Block ausgeführt, andernfalls greift der else-Zweig.
#
# ══════════════════════════════════════════════════════════════════════════════
