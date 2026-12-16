"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 06 · PRAXIS 1
  Zahlenratespiel mit sicherer Eingabeprüfung per try/except
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Eine interaktive Spielschleife mit while True und break aufbauen.
  2. Ungültige Texteingaben (z. B. "Hallo") mit try/except ValueError abfangen,
     damit das Programm nicht abstürzt.
  3. Nur gültige Zahlenversuche zählen und hilfreiche Größer-/Kleiner-Hinweise
     ausgeben.

Stell dir vor, wir programmieren ein Eingabefeld an einem Geldautomaten oder
in einem Web-Formular: Wenn jemand aus Versehen Buchstaben statt Ziffern tippt,
darf die Software niemals mit einer roten Fehlermeldung abstürzen. Sie fängt
den Fehler freundlich ab und fragt sofort erneut.

So läuft jede Raterunde ab:

  input() ──▶ int(eingabe) ──(ValueError!)──▶ Warnung + continue (zählt nicht)
                   │ gültige Zahl
                   ▼
             versuche += 1
                   │
       ┌───────────┼───────────┐
       ▼           ▼           ▼
    gleich      kleiner      größer
   (break!)    ("GRÖSSER")  ("KLEINER")

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  try/except │ Fehlerbehandlung in Python: Im try-Block steht riskanter Code
             │ (hier int(eingabe)); tritt ein Fehler auf, fängt except ihn ab.

  ValueError │ Spezifischer Fehlertyp, der entsteht, wenn int() einen Text wie
             │ "Hallo" nicht in eine ganze Zahl umwandeln kann.

  continue   │ Bricht die fehlerhafte Runde sofort ab, sodass "versuche += 1"
             │ übersprungen wird und direkt die nächste Eingabe startet.
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR LEGEN GEHEIMZAHL UND VERSUCHSZÄHLER FEST
# ──────────────────────────────────────────────────────────────────────────────

geheimzahl = 638
versuche = 0

print("Errate die gesuchte dreistellige Zahl (100 bis 999)!")


# ──────────────────────────────────────────────────────────────────────────────
#  2 · UNSERE SPIELSCHLEIFE MIT FEHLERSICHERER EINGABEPRÜFUNG
# ──────────────────────────────────────────────────────────────────────────────
#  Zuerst wandeln wir die Eingabe innerhalb von try/except in eine Ganzzahl um.
#  Scheitert das, meldet except den Fehler und springt mit continue zurück zum
#  Anfang – so wird der Tippfehler nicht als gültiger Versuch gezählt. Erst bei
#  einer echten Zahl erhöhen wir versuche und geben den passenden Hinweis.

while True:
    eingabe = input("Deine Zahl: ").strip()

    try:
        geratene_zahl = int(eingabe)
    except ValueError:
        print("Ungültige Eingabe! Bitte gib eine ganze Zahl ein (keinen Text).")
        continue

    versuche += 1

    if geratene_zahl == geheimzahl:
        print(f"Richtig! Du hast die Zahl {geheimzahl} in {versuche} Versuchen erraten.")
        break
    elif geratene_zahl < geheimzahl:
        print("Falsch – die gesuchte Zahl ist GRÖSSER.")
    else:
        print("Falsch – die gesuchte Zahl ist KLEINER.")


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Spezifische Ausnahmebehandlung (try / except ValueError):
#     Bei der Typumwandlung von Benutzereingaben mit int() sollte gezielt
#     ValueError abgefangen werden, statt ein nacktes "except:" zu nutzen.
#
#  2. continue schützt Folgelogik:
#     Durch continue im except-Zweig bleiben Zähler (versuche += 1) und
#     Vergleichslogik bei ungültigen Eingaben zuverlässig unberührt.
#
#  3. Klare Ausstiegsbedingung bei while True:
#     Eine Endlosschleife benötigt mindestens einen sicher erreichbaren
#     break-Pfad – hier das Erraten der geheimzahl.
#
# ══════════════════════════════════════════════════════════════════════════════
