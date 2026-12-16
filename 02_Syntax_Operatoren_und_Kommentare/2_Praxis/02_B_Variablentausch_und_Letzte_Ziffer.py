"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 02 · PRAXIS 2
  Variablentausch ohne Hilfsvariable und letzte Ziffer mit Modulo 10
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Zwei Variablen in Python elegant in einer einzigen Zeile vertauschen —
     ganz ohne dritte Hilfsvariable.
  2. Mit dem Modulo-Operator (% 10) gezielt die letzte Ziffer (Einerstelle)
     einer mehrstelligen Ganzzahl isolieren.

Stell dir vor, wir sortieren Preise in einem Online-Shop oder prüfen die
Prüfziffer am Ende einer Artikelnummer. In beiden Fällen helfen uns zwei
sehr typische Python-Techniken:

  Gleichzeitiger Tausch:        Letzte Ziffer mit % 10:
  ┌───────┐   ┌───────┐         4827 = 482 * 10 + 7
  │ a = 9 │◄─►│ b = 23│                           ▲
  └───────┘   └───────┘                           └── 4827 % 10 = 7

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  Mehrfach-  │ In Python können wir links und rechts vom = mehrere Werte mit
  zuweisung  │ Komma trennen: Python wertet erst rechts alles aus, dann links.

  % 10       │ Modulo 10 liefert den Rest beim Teilen durch 10 — bei positiven
             │ Ganzzahlen ist das immer exakt die letzte Ziffer (Einerstelle).

  f-String   │ Mit f"..." bauen wir Variablenwerte wie {a} und {b} direkt und
             │ lesbar in unsere Ausgabezeile ein.
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR TAUSCHEN ZWEI VARIABLEN OHNE HILFSVARIABLE
# ──────────────────────────────────────────────────────────────────────────────
#  Zuerst legen wir a = 9 und b = 23 an und geben den Ausgangszustand aus.
#  Danach passiert die Magie in einer einzigen Zeile: Bei "a, b = b, a" liest
#  Python zuerst beide Werte auf der rechten Seite (23 und 9) als Paar ein
#  und weist sie anschließend gleichzeitig a und b zu.

a = 9
b = 23
print(f"Vorher:  a = {a}, b = {b}")

a, b = b, a
print(f"Nachher: a = {a}, b = {b}")


# ──────────────────────────────────────────────────────────────────────────────
#  2 · WIR ISOLIEREN DIE LETZTE ZIFFER MIT MODULO 10
# ──────────────────────────────────────────────────────────────────────────────
#  Jetzt nehmen wir die Zahl 4827. Wenn wir sie durch 10 teilen, passt die 10
#  genau 482-mal hinein — und übrig bleibt exakt die 7. Genau diesen Rest
#  liefert uns der Ausdruck c % 10.

c = 4827
letzte_ziffer = c % 10
print(f"Letzte Ziffer von {c}: {letzte_ziffer}")


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Variablentausch durch Tupel-Entpackung (Tuple Unpacking):
#     Bei a, b = b, a wird zunächst die rechte Seite vollständig als Tupel
#     ausgewertet und danach den Zielvariablen links zugewiesen. Eine
#     temporäre Hilfsvariable entfällt.
#
#  2. Einerstelle mit Modulo 10:
#     Für jede nicht-negative Ganzzahl c liefert c % 10 genau die letzte
#     Dezimalziffer (Einerstelle), was häufig bei Prüfziffern- und
#     Quersummenberechnungen eingesetzt wird.
#
# ══════════════════════════════════════════════════════════════════════════════
