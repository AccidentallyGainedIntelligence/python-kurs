"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 06 · THEORIE 1
  Schleifen präzise steuern mit break, continue und dem Schleifen-else
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Den genauen Unterschied zwischen sofortigem Abbruch (break) und
     Überspringen einer einzelnen Runde (continue) vertiefen.
  2. Die besondere Python-Funktion "Schleifen-else" verstehen: Sie läuft
     ausschließlich dann, wenn die Schleife regulär OHNE break endet.

Stell dir vor, wir suchen eine Kundennummer in einer Datenbank oder importieren
eine Tabelle Zeile für Zeile. Mal wollen wir eine fehlerhafte Zeile einfach
überspringen (continue), mal sofort nach dem ersten Fund abbrechen (break) –
und nur wenn gar kein Treffer kam, eine "Nicht gefunden"-Meldung ausgeben.

Genau dafür gibt es das Schleifen-else in Python:

  Schleife endet REGULÄR (kein break)   ──▶  else-Block WIRD ausgeführt
  Schleife endet VORZEITIG (per break)  ──▶  else-Block wird ÜBERSPRUNGEN

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  break      │ Beendet die umgebende Schleife auf der Stelle und verhindert
             │ gleichzeitig, dass ein angehängter else-Block ausgeführt wird.

  continue   │ Bricht nur den aktuellen Durchlauf ab und springt direkt zurück
             │ zum Schleifenkopf für das nächste Element.

  Schleifen- │ Ein else-Block direkt hinter einer for- oder while-Schleife
  else       │ (gleiche Einrückung wie for/while): läuft nur ohne break.
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR BRECHEN EINE SCHLEIFE MIT break BEI zahl == 3 AB
# ──────────────────────────────────────────────────────────────────────────────
#  Sobald zahl den Wert 3 erreicht, steigt Python sofort aus der gesamten
#  for-Schleife aus. Die Werte 3, 4 und 5 werden daher nicht mehr ausgegeben.

zahlen = [1, 2, 3, 4, 5]
print("1) break bei zahl == 3:")
for zahl in zahlen:
    if zahl == 3:
        break
    print(zahl)


# ──────────────────────────────────────────────────────────────────────────────
#  2 · MIT continue ÜBERSPRINGEN WIR NUR DIE GERADEN ZAHLEN
# ──────────────────────────────────────────────────────────────────────────────
#  Im Gegensatz zu break läuft die Schleife weiter: Jede gerade Zahl
#  (zahl % 2 == 0) überspringt lediglich das print(zahl) dieser Runde.

print("\n2) continue bei geraden Zahlen (nur ungerade ausgeben):")
for zahl in zahlen:
    if zahl % 2 == 0:
        continue
    print(zahl)


# ──────────────────────────────────────────────────────────────────────────────
#  3 · JETZT TESTEN WIR DAS SCHLEIFEN-else – EINMAL OHNE UND EINMAL MIT break
# ──────────────────────────────────────────────────────────────────────────────
#  Im ersten Beispiel endet die while-Schleife ganz normal, weil x < 2 bei x = 2
#  False wird -> der else-Block erscheint. Im zweiten Beispiel greift vorher
#  ein break -> der else-Block wird komplett übersprungen.

print("\n3) Schleifen-else ohne break:")
x = 0
while x < 2:
    print(x)
    x += 1
else:
    print("Schleife regulär beendet.")

print("\n4) Schleifen-else mit break:")
x = 0
while x < 2:
    print(x)
    x += 1
    if x == 2:
        break
else:
    print("Diese Zeile erscheint wegen break nicht.")


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Bedeutung von Schleifen-else ("no-break"):
#     Ein else-Zweig an for oder while wird genau dann ausgeführt, wenn die
#     Schleife vollständig durchlaufen wurde, ohne durch break abzubrechen.
#
#  2. Typischer Praxiseinsatz:
#     Schleifen-else ersetzt oft eine zusätzliche boolesche Flag-Variable wie
#     "gefunden = False" bei Suchschleifen und Primzahlprüfungen.
#
#  3. Einrückung beachten:
#     Das else gehört zur Schleife (gleiche Spalte wie for/while), nicht zum
#     inneren if – eine falsche Einrückung verändert die gesamte Programmlogik.
#
# ══════════════════════════════════════════════════════════════════════════════
