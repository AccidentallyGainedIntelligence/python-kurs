r"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 02 · PRAXIS 4
  Arithmetische Operatoren und typische Alltagsrechnungen
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Alle sieben arithmetischen Operatoren an einem konkreten Zahlenpaar
     anwenden und ihre Ergebnisse vergleichen.
  2. Einen laufenden Punktestand mit dem kombinierten Zuweisungsoperator +=
     schrittweise hochzählen.
  3. Einen Durchschnitt mit round() runden und Tage in Minuten umrechnen.

Stell dir vor, wir programmieren kleine Rechenbausteine, die in fast jeder
App vorkommen — vom Wechselgeld-Rechner über einen Spiel-Punktestand bis zur
Notenauswertung und Zeitumrechnung:

  ┌──────────────────┬──────────────────┬──────────────────┬──────────────────┐
  │ 7 Operatoren     │ Punktestand +=   │ Durchschnitt     │ Tage -> Minuten  │
  │ 14 und 3         │ 0 -> 15 -> 40->48│ round(..., 2)    │ 5 * 24 * 60      │
  └──────────────────┴──────────────────┴──────────────────┴──────────────────┘

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  // und %   │ Ganzzahldivision (//) liefert die vollen Anteile (14 // 3 = 4),
             │ Modulo (%) liefert den verbleibenden Rest (14 % 3 = 2).

  +=         │ Kombinierter Zuweisungsoperator (In-Place-Addition): Die Zeile
             │ "punktestand += 15" ist kurz für "punktestand = punktestand + 15".

  float      │ Gleitkommazahl (Kommazahl), in Python immer mit Dezimalpunkt
             │ geschrieben (z. B. 2.0, 1.3, 2.7).

  round()    │ Eingebaute Funktion zum Runden einer Gleitkommazahl auf eine
             │ gewünschte Anzahl von Nachkommastellen, z. B. round(wert, 2).
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR RECHNEN ALLE 7 OPERATOREN MIT x = 14 UND y = 3 DURCH
# ──────────────────────────────────────────────────────────────────────────────
#  Achte darauf, wie sich die drei Divisions-Verwandten unterscheiden:
#  14 / 3 liefert eine Kommazahl, 14 // 3 liefert 4 (volle Dreier-Pakete)
#  und 14 % 3 liefert 2 (was übrig bleibt).

x = 14
y = 3
print("=== Teil 1: Operatoren ===")
print("Addition (+):", x + y)
print("Subtraktion (-):", x - y)
print("Multiplikation (*):", x * y)
print("Division (/):", x / y)
print("Ganzzahlige Division (//):", x // y)
print("Modulo (%):", x % y)
print("Potenz (**):", x ** y)


# ──────────────────────────────────────────────────────────────────────────────
#  2 · WIR ERHÖHEN EINEN PUNKTESTAND SCHRITTWEISE MIT +=
# ──────────────────────────────────────────────────────────────────────────────
#  Statt immer "punktestand = punktestand + ..." zu tippen, nutzen wir +=.
#  So zählen wir unseren Startwert 0 schrittweise auf 15, dann 40 und schließlich
#  48 hoch:
#
#      0  ──(+15)──►  15  ──(+25)──►  40  ──(+8)──►  48

print("\n=== Teil 2: Punktestand ===")
punktestand = 0
punktestand += 15
print("Nach +15:", punktestand)
punktestand += 25
print("Nach +25:", punktestand)
punktestand += 8
print("Nach +8:", punktestand)


# ──────────────────────────────────────────────────────────────────────────────
#  3 · WIR BERECHNEN UND RUNDEN EINEN NOTENDURCHSCHNITT
# ──────────────────────────────────────────────────────────────────────────────
#  Die Klammern um (note1 + note2 + note3) sind unverzichtbar: Ohne Klammern
#  würde Python wegen Punkt-vor-Strich zuerst nur note3 durch 3 teilen!
#  Danach rundet round(mittelwert, 2) das Ergebnis sauber auf zwei Stellen.

print("\n=== Teil 3: Notendurchschnitt ===")
note1 = 2.0
note2 = 1.3
note3 = 2.7
mittelwert = (note1 + note2 + note3) / 3
print("Notendurchschnitt:", round(mittelwert, 2))


# ──────────────────────────────────────────────────────────────────────────────
#  4 · WIR RECHNEN TAGE IN MINUTEN UM
# ──────────────────────────────────────────────────────────────────────────────
#  Ein Tag hat 24 Stunden, jede Stunde hat 60 Minuten. Durch die Multiplikation
#  5 * 24 * 60 erhalten wir 7200 Minuten und bauen das Ergebnis in einen
#  gut lesbaren f-String ein.

print("\n=== Teil 4: Tage in Minuten ===")
tage = 5
minuten = tage * 24 * 60
print(f"{tage} Tage entsprechen genau {minuten} Minuten.")


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Kombinierte Zuweisungsoperatoren:
#     Operatoren wie +=, -= oder *= verändern den Wert einer bestehenden
#     Variable kompakt auf Basis ihres aktuellen Inhalts (x += a entspricht
#     x = x + a).
#
#  2. Klammerung bei Mittelwerten:
#     Da Division (/) Vorrang vor Addition (+) hat, muss die Summe im Zähler
#     immer geklammert werden: (a + b + c) / 3.
#
#  3. Runden mit round(zahl, stellen):
#     Die eingebaute Funktion round() rundet Gleitkommazahlen auf die angegebene
#     Anzahl Nachkommastellen (bei exakt .5 nach dem Bankiersrunden zur
#     nächsten geraden Ziffer).
#
# ══════════════════════════════════════════════════════════════════════════════
