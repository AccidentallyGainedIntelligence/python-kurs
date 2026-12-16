"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 05 · ÜBUNG 1
  Schlüssel und Werte in einem Dictionary sauber vertauschen
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Mit .items() gleichzeitig über Schlüssel und Werte eines Dictionaries
     iterieren und beide Rollen im neuen Dictionary vertauschen.
  2. Die kompakte Schreibweise als Dictionary Comprehension kennenlernen.

Stell dir vor, wir haben eine Übersetzungstabelle (Deutsch -> Englisch) oder
eine Zuordnung von Benutzername zu Benutzer-ID und möchten plötzlich anders-
herum nachschlagen. Voraussetzung dafür ist, dass alle bisherigen Werte
eindeutig sind, weil Schlüssel in einem Dictionary niemals doppelt vorkommen.

So dreht sich die Zuordnung um:

  Original:     "x" ──▶ 10      "y" ──▶ 20      "z" ──▶ 30
  Vertauscht:    10 ──▶ "x"      20 ──▶ "y"      30 ──▶ "z"

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  Dictionary │ Datentyp (dict) für Schlüssel-Wert-Paare in geschweiften
             │ Klammern: {"x": 10}. Jeder Schlüssel muss eindeutig sein.

  .items()   │ Dictionary-Methode, die alle (Schlüssel, Wert)-Paare liefert,
             │ damit wir sie in einer for-Schleife direkt entpacken können.

  Compre-    │ Kompakte Einzeiler-Schreibweise ({wert: schluessel for ...}),
  hension    │ die ein neues Dictionary direkt aus einer Schleife erzeugt.
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR STARTEN MIT UNSEREM AUSGANGS-DICTIONARY
# ──────────────────────────────────────────────────────────────────────────────

d = {"x": 10, "y": 20, "z": 30}


# ──────────────────────────────────────────────────────────────────────────────
#  2 · LÖSUNG 1: SCHRITTWEISE MIT EINER KLASSISCHEN for-SCHLEIFE
# ──────────────────────────────────────────────────────────────────────────────
#  Wir legen ein leeres Ergebnis-Dictionary an, gehen alle Paare über d.items()
#  durch und tragen den alten Wert als neuen Schlüssel ein.

vertauscht = {}

for schluessel, wert in d.items():
    vertauscht[wert] = schluessel

print("Original:  ", d)
print("Vertauscht:", vertauscht)


# ──────────────────────────────────────────────────────────────────────────────
#  3 · LÖSUNG 2: DIESELBE LOGIK IN EINER ZEILE (DICTIONARY COMPREHENSION)
# ──────────────────────────────────────────────────────────────────────────────
#  Die Dictionary Comprehension macht exakt dasselbe wie die Schleife oben –
#  nur kompakt in einer einzigen Zeile direkt innerhalb der geschweiften Klammern.

vertauscht_kurz = {wert: schluessel for schluessel, wert in d.items()}
print("Kurzform:  ", vertauscht_kurz)


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Eindeutigkeit von Schlüsseln:
#     Beim Invertieren eines Dictionaries müssen die ursprünglichen Werte
#     eindeutig und hashbar (unveränderlich) sein, da doppelte neue Schlüssel
#     ältere Einträge überschreiben würden.
#
#  2. Entpacken mit .items():
#     "for schluessel, wert in d.items():" liefert beide Seiten jedes Eintrags
#     gleichzeitig und erspart einen zusätzlichen Nachschlagezugriff d[k].
#
#  3. Dictionary Comprehension:
#     {k_neu: v_neu for k, v in d.items()} ist die kompakte, pythonische
#     Alternative zur klassischen Aufbauschleife.
#
# ══════════════════════════════════════════════════════════════════════════════
