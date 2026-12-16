"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 03 · PRAXIS 1
  Basis-Datentypen, Rechteckfläche und arithmetischer Mittelwert
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Die vier Grund-Datentypen (str, int, float, bool) gezielt anlegen und
     gemeinsam über einen f-String ausgeben.
  2. Die Fläche eines Rechtecks berechnen und mit round() auf zwei Stellen
     runden.
  3. Drei Messwerte per Mehrfachzuweisung speichern und ihren Durchschnitt
     mit korrekter Klammerung ermitteln.

Stell dir vor, wir legen ein kleines Benutzerprofil an und rechnen danach
Raumflächen und Mess-Durchschnitte aus — drei Standardaufgaben, die in fast
jeder Geschäfts- oder Wetter-App täglich laufen:

  ┌──────────────┬───────────┬──────────────────────────┐
  │ Variable     │ Typ       │ Beispielwert             │
  ├──────────────┼───────────┼──────────────────────────┤
  │ name         │ str       │ "Lukas"                  │
  │ alter        │ int       │ 31                       │
  │ grad_...     │ float     │ 19.5                     │
  │ ist_aktiv    │ bool      │ True                     │
  └──────────────┴───────────┴──────────────────────────┘

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  str / int  │ str steht für Zeichenketten in Anführungszeichen ("Lukas"),
             │ int für ganze Zahlen ohne Nachkommastellen (31).

  float      │ Gleitkommazahl — in Python immer mit Dezimalpunkt (19.5),
             │ niemals mit deutschem Komma.

  bool       │ Wahrheitswert (True oder False) — wird großgeschrieben und
             │ eignet sich ideal für Status-Schalter wie ist_aktiv.

  round()    │ Eingebaute Funktion round(wert, 2), um Gleitkommazahlen sauber
             │ auf genau zwei Nachkommastellen zu runden.
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR LEGEN VIER BASIS-VARIABLEN VERSCHIEDENER TYPEN AN
# ──────────────────────────────────────────────────────────────────────────────
#  Python erkennt jeden Datentyp automatisch an seiner Schreibweise. Mit einem
#  f-String setzen wir alle vier Werte übersichtlich in eine einzige Zeile.

name = "Lukas"
alter = 31
grad_in_celsius = 19.5
ist_aktiv = True

print("=== Basis-Variablen ===")
print(f"Name: {name} | Alter: {alter} | Temperatur: {grad_in_celsius} °C | Aktiv: {ist_aktiv}")


# ──────────────────────────────────────────────────────────────────────────────
#  2 · WIR BERECHNEN DIE FLÄCHE EINES RECHTECKS
# ──────────────────────────────────────────────────────────────────────────────
#  Wir multiplizieren Breite mal Länge und runden das Ergebnis mit round(..., 2)
#  auf zwei Nachkommastellen.

breite = 84.60
laenge = 152.25
flaeche = round(breite * laenge, 2)
print(f"\nFläche ({breite} * {laenge}): {flaeche}")


# ──────────────────────────────────────────────────────────────────────────────
#  3 · WIR ERMITTELN DEN DURCHSCHNITT AUS DREI KOMMAZAHLEN
# ──────────────────────────────────────────────────────────────────────────────
#  Per Mehrfachzuweisung legen wir z1, z2 und z3 kompakt in einer Zeile an.
#  Wichtig: Die Klammern um (z1 + z2 + z3) stellen sicher, dass Python erst
#  addiert und erst danach durch 3 teilt.

z1, z2, z3 = 2.45, 3.18, 4.06
durchschnitt = round((z1 + z2 + z3) / 3, 2)
print(f"Durchschnitt von {z1}, {z2}, {z3}: {durchschnitt}")


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Typische Grund-Datentypen im Alltag:
#     Texte als str, Zähler als int, Mess- oder Geldwerte als float und
#     Zustände als bool (True/False).
#
#  2. Punkt-vor-Strich bei Mittelwerten:
#     Der Zähler (z1 + z2 + z3) muss geklammert werden, da der Divisionsoperator
#     (/) eine höhere Priorität als die Addition (+) besitzt.
#
#  3. Gerundete Ausgabe:
#     round(ausdruck, 2) begrenzt Gleitkomma-Ergebnisse zuverlässig auf zwei
#     Nachkommastellen.
#
# ══════════════════════════════════════════════════════════════════════════════
