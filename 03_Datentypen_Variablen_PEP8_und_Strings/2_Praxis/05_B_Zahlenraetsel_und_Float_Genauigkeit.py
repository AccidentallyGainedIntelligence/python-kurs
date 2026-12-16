"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 03 · PRAXIS 5
  Zahlenrätsel mit In-Place-Operatoren und Fließkomma-Genauigkeit
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Einen Rechenablauf schrittweise über In-Place-Operatoren (+=, /=, -=)
     nachvollziehen und erkennen, ab welchem Schritt ein float entsteht.
  2. Verstehen, warum 0.1 + 0.2 + 0.3 im Computer 0.6000000000000001 ergibt.
  3. Wissen, wie man Fließkomma-Abweichungen in der Praxis mit round() oder
     ganzzahliger Cent-Rechnung beherrscht.

Stell dir vor, wir addieren in einer Kassen-App drei Beträge (0.10 €, 0.20 €,
0.30 €) und plötzlich taucht an der 16. Nachkommastelle eine 1 auf. Dahinter
steckt kein Python-Fehler, sondern die binäre Zahlendarstellung im Computer:

  Im Dezimalsystem:  1 / 3  =  0.33333333...  (unendlich lang!)
  Im Binärsystem:    0.1    =  0.000110011... (ebenfalls unendlich lang!)
  ───────────────────────────────────────────────────────────────────────
  Folge: Beim Runden im Speicher bleibt ein winziger Rest (IEEE 754).

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  +=, /=, -= │ Kombinierte Zuweisungsoperatoren: Sie verändern den aktuellen
             │ Wert einer Variable direkt in derselben Variable.

  IEEE 754   │ Weltweiter Standard, nach dem Computer Gleitkommazahlen (float)
             │ intern aus Einsen und Nullen (Binärsystem) speichern.

  round()    │ Rundet ein float-Ergebnis für saubere Ausgaben gezielt auf die
             │ gewünschte Anzahl Nachkommastellen (hier 2).
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR LÖSEN DAS ZAHLENRÄTSEL SCHRITT FÜR SCHRITT
# ──────────────────────────────────────────────────────────────────────────────
#  Egal welche Startzahl wir wählen — mathematisch kürzt sie sich am Ende
#  immer vollständig heraus: ((x * 2) + 10) / 2 - x = x + 5 - x = 5.
#  Beachte: Durch "/= 2" wird ergebnis automatisch zu einer Gleitkommazahl
#  (float), weshalb am Ende immer 5.0 statt 5 erscheint.

startzahl = 27
ergebnis = startzahl * 2
ergebnis += 10
ergebnis /= 2
ergebnis -= startzahl
print(f"Zahlenrätsel mit Startzahl {startzahl} -> Ergebnis: {ergebnis} (immer 5.0!)")


# ──────────────────────────────────────────────────────────────────────────────
#  2 · WIR SEHEN DIE BINÄRE FLIESSKOMMA-UNGENAUIGKEIT LIVE
# ──────────────────────────────────────────────────────────────────────────────
#  Beim direkten Addieren von 0.1 + 0.2 + 0.3 zeigt sich der winzige binäre
#  Rundungsfehler. In Online-Shops oder Banking-Systemen rechnet man deshalb
#  entweder in ganzen Cent (int), mit dem Modul Decimal oder rundet sauber mit
#  round(..., 2).

print("\n0.1 + 0.2 + 0.3 =", 0.1 + 0.2 + 0.3)
print("Sauber gerundet mit round(..., 2):", round(0.1 + 0.2 + 0.3, 2))


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Typwechsel durch Division (/=):
#     Sobald eine Ganzzahl mit / oder /= dividiert wird, wechselt ihr Datentyp
#     zu float und bleibt auch bei anschließender Subtraktion (-=) ein float.
#
#  2. Fließkomma-Darstellung (IEEE 754):
#     Dezimalbrüche wie 0.1 oder 0.2 sind im Dualsystem periodisch und können
#     mit endlicher Bit-Anzahl nur angenähert werden.
#
#  3. Praxisregel für Geldbeträge:
#     Gleitkommazahlen sollten nicht mit == auf exakte Gleichheit geprüft
#     werden; für exakte Beträge nutzt man ganzzahlige Cent-Werte (int), das
#     Modul decimal.Decimal oder gezielte Rundung mit round().
#
# ══════════════════════════════════════════════════════════════════════════════
