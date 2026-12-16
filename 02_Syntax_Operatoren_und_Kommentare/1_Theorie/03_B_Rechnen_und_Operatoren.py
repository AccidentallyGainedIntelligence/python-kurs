r"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 02 · THEORIE 3
  Rechnen mit Python: Alle 7 Operatoren, Zeitumrechnung und Rangfolge
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Alle 7 arithmetischen Operatoren sicher unterscheiden — besonders /, //
     und % (Modulo).
  2. Mit Ganzzahldivision (//) und Modulo (%) eine große Sekundenzahl sauber
     in Stunden, Minuten und Restsekunden zerlegen.
  3. Die Operatorenrangfolge (Klammer vor Potenz vor Punkt vor Strich) inkl.
     Rechts-nach-links-Auswertung bei Potenzen (**) sicher beherrschen.

Stell dir vor, ein Server protokolliert eine Laufzeit von 95.420 Sekunden.
Kein Mensch möchte diese rohe Zahl im Kopf umrechnen — mit Ganzzahldivision
(//) und Restberechnung (%) zerlegt Python sie in Sekundenbruchteilen:

  95420 Sekunden
     │
     ├──►  // 3600   ──►  26 volle Stunden
     │
     └──►  Rest 1820 Sek.
              ├──►  // 60  ──►  30 volle Minuten
              └──►  % 60   ──►  20 Restsekunden

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  Division / │ Normale Division: Liefert in Python IMMER eine Gleitkommazahl
             │ (float) — selbst wenn die Rechnung aufgeht (20 / 10 -> 2.0).

  //         │ Ganzzahldivision (Floor Division): Gibt nur den ganzzahligen
             │ Anteil zurück und schneidet die Nachkommastellen ab.

  % (Modulo) │ Restwert-Operator: Liefert ausschließlich den Rest, der nach
             │ einer ganzzahligen Division übrig bleibt (35 % 19 -> 16).

  **         │ Potenzierungs-Operator ("hoch"): Rechnet z. B. 19 ** 2 = 361
             │ und wird bei Ketten (a ** b ** c) von RECHTS nach LINKS gelesen.

  Konstante  │ Ein fester Wert, der sich im Programm nicht ändert. Nach Python-
             │ Konvention schreiben wir Konstanten komplett in GROSSBUCHSTABEN.

  f-String   │ Eine Zeichenkette mit f vor den Anführungszeichen (f"...{x}"),
             │ die Variablenwerte direkt an den geschweiften Klammern einsetzt.
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR TESTEN ALLE 7 ARITHMETISCHEN OPERATOREN
# ──────────────────────────────────────────────────────────────────────────────
#  Wir starten mit zwei Beispielzahlen (x = 19 und y = 35) und lassen Python
#  alle sieben Rechenarten durchrechnen. Achte besonders auf den Unterschied
#  zwischen normaler Division (/) und Ganzzahldivision (//):

x = 19
y = 35

print("Addition (+):", x + y)
print("Subtraktion (-):", y - x)
print("Multiplikation (*):", x * y)
print("Division (/):", x / y)
print("20 / 10 ergibt auch float:", 20 / 10)

#  Ganzzahldivision (//) schneidet Nachkommastellen ab (sie rundet nicht!):
print("Ganzzahldivision (19 // 35):", x // y)
print("Ganzzahldivision (20 // 10):", 20 // 10)

#  Potenzierung (**) entspricht "hoch", Modulo (%) liefert den Divisionsrest
#  (19 passt 1-mal in 35, übrig bleibt 35 - 19 = 16):
print("Potenzierung (19 ** 2):", x ** 2)
print("Modulo (35 % 19):", y % x)


# ──────────────────────────────────────────────────────────────────────────────
#  2 · PRAXISBEISPIEL: SEKUNDEN IN STUNDEN, MINUTEN UND RESTSEKUNDEN
# ──────────────────────────────────────────────────────────────────────────────
#  Zuerst legen wir die festen Umrechnungsfaktoren als Konstanten in
#  Großbuchstaben an. Danach schälen wir Stück für Stück erst die vollen
#  Stunden, dann die vollen Minuten und zuletzt die übrigen Sekunden heraus.

SEKUNDEN_PRO_STUNDE = 3600
SEKUNDEN_PRO_MINUTE = 60

gesamt_sekunden = 95420

stunden = gesamt_sekunden // SEKUNDEN_PRO_STUNDE
rest_sekunden = gesamt_sekunden - (stunden * SEKUNDEN_PRO_STUNDE)
minuten = rest_sekunden // SEKUNDEN_PRO_MINUTE
sekunden = rest_sekunden % SEKUNDEN_PRO_MINUTE

print(f"\n{gesamt_sekunden} Sekunden = {stunden} Std., {minuten} Min., {sekunden} Sek.")


# ──────────────────────────────────────────────────────────────────────────────
#  3 · OPERATORENRANGFOLGE: KLAMMER VOR POTENZ VOR PUNKT VOR STRICH
# ──────────────────────────────────────────────────────────────────────────────
#  Wichtige Prüfungsfalle bei doppelter Potenzierung: Python wertet ** von
#  RECHTS nach LINKS aus!
#
#      4 ** 2 ** 4   =   4 ** (2 ** 4)   =   4 ** 16   =   4.294.967.296
#
#  Danach folgen Klammern (2 + 3) und (7 // 3), Multiplikation und zuletzt
#  die Additionen.

ergebnis = 4 ** 2 ** 4 + (2 + 3) * 3 + (7 // 3) + 4 ** 2
print("\nOperatorenrangfolge Ergebnis:", ergebnis)


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Division (/) vs. Ganzzahldivision (//):
#     Der Divisionsoperator / liefert stets den Datentyp float. Die
#     Ganzzahldivision // gibt den abgerundeten ganzzahligen Quotienten zurück;
#     der Modulo-Operator % liefert den zugehörigen Divisionsrest.
#
#  2. Operatorenrangfolge (Präzedenz):
#     Klammern () haben höchste Priorität, gefolgt von Potenzierung (**),
#     Punktrechnung (*, /, //, %) und Strichrechnung (+, -).
#
#  3. Assoziativität der Potenzierung:
#     Während Punktrechnung und Strichrechnung linksassoziativ (von links nach
#     rechts) ausgewertet werden, ist ** rechtsassoziativ (a ** b ** c bedeutet
#     a ** (b ** c)).
#
# ══════════════════════════════════════════════════════════════════════════════
