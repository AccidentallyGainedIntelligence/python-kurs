"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 05 · THEORIE 2
  Wiederholungen mit for-Schleifen und Zahlenbereichen via range()
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Verstehen, wie eine for-Schleife automatisch jedes Element einer Liste
     oder Zeichenkette der Reihe nach abarbeitet.
  2. Mit range() gezielte Zahlenbereiche erzeugen und die exklusive Obergrenze
     sicher anwenden.
  3. Über Indexpositionen zwei zusammengehörige Listen parallel auslesen.

Stell dir vor, wir haben eine Einkaufsliste, eine Teilnehmerliste oder einen
Text und wollen für jeden einzelnen Eintrag genau dieselbe Aktion ausführen.
Statt denselben print()-Befehl zigmal zu kopieren, übernimmt eine for-Schleife
die Wiederholung für uns.

So wandert die Schleifenvariable Schritt für Schritt durch eine Liste:

  fruechte = ["Apfel", "Banane", "Kirsche"]
                 ▲        ▲          ▲
              Runde 1  Runde 2    Runde 3

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  for        │ Schlüsselwort für eine Zähl- bzw. Iterationsschleife: Führt den
             │ eingerückten Block genau einmal pro Element einer Sequenz aus.

  Iterieren  │ Fachbegriff für das schrittweise Durchlaufen einer Sammlung
             │ (z. B. Liste, String oder Zahlenbereich) Element für Element.

  range()    │ Eingebaute Funktion, die eine Zahlenfolge erzeugt: range(1, 6)
             │ liefert 1, 2, 3, 4, 5 – der Endwert (stop) zählt nicht mit.

  len()      │ Liefert die Länge (Anzahl der Elemente) einer Liste oder eines
             │ Strings, z. B. len(["Max", "Lisa", "Tom"]) ergibt 3.

  Index      │ Die Positionsnummer eines Elements in einer Liste. Python zählt
             │ immer ab 0 (Index 0 = erstes Element, Index 1 = zweites Element).

  end=" "    │ Optionaler Parameter von print(): Setzt statt eines Zeilen-
             │ umbruchs ein Leerzeichen hinter jede Ausgabe.
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR STARTEN MIT DEM DIREKTEN DURCHLAUF ÜBER EINE LISTE
# ──────────────────────────────────────────────────────────────────────────────
#  In der einfachsten Form holen wir uns jedes Element direkt aus der Liste.
#  Die Variable "frucht" nimmt in jeder Runde automatisch den nächsten Eintrag
#  an – wir müssen uns um keinen Zähler selbst kümmern.

fruechte = ["Apfel", "Banane", "Kirsche"]
for frucht in fruechte:
    print("Frucht:", frucht)


# ──────────────────────────────────────────────────────────────────────────────
#  2 · JETZT ERZEUGEN WIR ZAHLENBEREICHE MIT range()
# ──────────────────────────────────────────────────────────────────────────────
#  Oft brauchen wir einfach eine feste Folge von Zahlen. Mit range(1, 6)
#  starten wir bei 1 und stoppen genau vor 6:
#
#    range(1, 6)  ──▶  1, 2, 3, 4, 5   (6 ist exklusiv!)
#
#  Durch end=" " landen alle Zahlen nebeneinander in einer Zeile; das leere
#  print() danach schließt die Zeile sauber ab.

print("\nZahlen von 1 bis 5:")
for zahl in range(1, 6):
    print(zahl, end=" ")
print()


# ──────────────────────────────────────────────────────────────────────────────
#  3 · ZWEI LISTEN PARALLEL ÜBER IHRE INDEXPOSITION AUSLESEN
# ──────────────────────────────────────────────────────────────────────────────
#  Manchmal gehören zwei getrennte Listen positionsweise zusammen – etwa
#  Vornamen und Nachnamen. Mit range(len(vornamen)) erzeugen wir die Indizes
#  0, 1 und 2 und greifen in beiden Listen gleichzeitig auf dieselbe Stelle zu:
#
#    Index 0: vornamen[0] ("Max")  + nachnamen[0] ("Mustermann")
#    Index 1: vornamen[1] ("Lisa") + nachnamen[1] ("Müller")
#    Index 2: vornamen[2] ("Tom")  + nachnamen[2] ("Schmidt")

vornamen = ["Max", "Lisa", "Tom"]
nachnamen = ["Mustermann", "Müller", "Schmidt"]

print("\nZwei Listen über Index kombinieren:")
for i in range(len(vornamen)):
    print(f"Index {i}: {vornamen[i]} {nachnamen[i]}")


# ──────────────────────────────────────────────────────────────────────────────
#  4 · AUCH EIN STRING IST EINE SEQUENZ – BUCHSTABE FÜR BUCHSTABE
# ──────────────────────────────────────────────────────────────────────────────
#  Nicht nur Listen lassen sich durchlaufen: Auch ein Text (String) besteht
#  aus einzelnen Zeichen, die unsere for-Schleife der Reihe nach abarbeitet.

wort = "Python"
print("\nBuchstaben einzeln:")
for zeichen in wort:
    print("-", zeichen)


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Einsatz der for-Schleife (Iteration):
#     Eine for-Schleife eignet sich immer dann, wenn über eine bekannte Sequenz
#     (Liste, String, Tupel) oder eine vorab bekannte Anzahl an Durchläufen
#     iteriert werden soll.
#
#  2. Parameter von range():
#     range(stop) startet bei 0; range(start, stop) startet bei start;
#     range(start, stop, step) nutzt zusätzlich eine feste Schrittweite. Der
#     Endwert stop ist dabei stets exklusiv (nicht mehr enthalten).
#
#  3. Indexbasierter Zugriff:
#     Die Kombination range(len(liste)) erzeugt alle gültigen Indizes von 0 bis
#     len(liste) - 1 und ermöglicht den parallelen Zugriff auf mehrere Listen.
#
# ══════════════════════════════════════════════════════════════════════════════
