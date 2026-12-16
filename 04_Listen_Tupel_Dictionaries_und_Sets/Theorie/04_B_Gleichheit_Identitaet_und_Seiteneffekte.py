"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 04 · THEORIE 4
  Gleichheit (==) vs. Identität (is) und Seiteneffekte bei Listen
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Die vier Bestandteile jeder Python-Variable kennen: Name, Wert, Datentyp
     (type) und Speicheradresse (id).
  2. Den Unterschied zwischen Wertgleichheit (==) und Objektidentität (is)
     sofort erkennen.
  3. Verstehen, wie Seiteneffekte durch gemeinsame Referenzen entstehen — und
     sie mit list(), .copy() oder [:] sicher verhindern.

Stell dir vor, wir arbeiten mit zwei Listen, die exakt dieselben Zahlen
enthalten. Entscheidend ist, ob sie an zwei getrennten Orten im Speicher
liegen oder ob zwei Variablennamen heimlich auf dieselbe Liste zeigen:

  Fall A (zwei getrennte Objekte):       Fall B (Alias / Seiteneffekt!):
  liste1 ──► [1, 1.5, ...] (id A)        liste1 ──┐
  liste2 ──► [1, 1.5, ...] (id B)                 ├──► [None, 1.5, ...] (id A)
  == ist True,  is ist False             alias  ──┘    is ist True!

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  == vs. is  │ == prüft, ob der INHALT gleich ist; is prüft, ob beide Namen
             │ exakt dasselbe Objekt (dieselbe Speicheradresse) meinen.

  id()       │ Eingebaute Funktion, die die eindeutige Speicher-Kennnummer
             │ eines Python-Objekts zurückgibt (mit hex(id()) hexadezimal).

  Referenz   │ Ein Verweis auf ein Objekt im Speicher. Bei "alias = liste1"
             │ wird nur dieser Verweis kopiert, nicht die Liste selbst.

  Seiteneffekt│ Eine unbeabsichtigte Mit-Änderung an einer anderen Variable,
             │ weil beide auf dasselbe veränderbare (mutable) Objekt zeigen.
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR VERGLEICHEN GLEICHHEIT (==) UND IDENTITÄT (is)
# ──────────────────────────────────────────────────────────────────────────────
#  liste1 und liste2 enthalten dieselben Werte, wurden aber zweimal neu
#  erstellt. Deshalb ist == wahr (gleicher Inhalt), is aber falsch (zwei
#  verschiedene Objekte im Speicher).

liste1 = [1, 1.5, True, False, "Hallo"]
liste2 = [1, 1.5, True, False, "Hallo"]

print("Gleicher Inhalt (==):", liste1 == liste2)
print("Selbes Objekt im Speicher (is):", liste1 is liste2)
print("Typ:", type(liste1))
print("Speicheradresse id():", id(liste1), "| Hex:", hex(id(liste1)))


# ──────────────────────────────────────────────────────────────────────────────
#  2 · WIR PROVOZIEREN DEN KLASSISCHEN SEITENEFFEKT
# ──────────────────────────────────────────────────────────────────────────────
#  Mit "alias = liste1" zeigen beide Namen auf dieselbe Speicheradresse.
#  Sobald wir liste1[0] auf None setzen, ändert sich alias sofort mit!

alias = liste1
print("\nliste1 is alias:", liste1 is alias)
liste1[0] = None
print("Nach liste1[0] = None -> alias hat sich mitverändert:", alias)


# ──────────────────────────────────────────────────────────────────────────────
#  3 · WIR VERMEIDEN SEITENEFFEKTE MIT DREI ECHTEN KOPIEN
# ──────────────────────────────────────────────────────────────────────────────
#  Alle drei Wege — list(basis), basis.copy() und basis[:] — erzeugen jeweils
#  eine eigenständige Liste im Speicher. Ändern wir danach basis[0] auf 9999,
#  bleiben alle drei Kopien völlig unberührt.

basis = [1, 1.5, True, False, "Hallo"]
kopie_list = list(basis)
kopie_copy = basis.copy()
kopie_slice = basis[:]

basis[0] = 9999
print("\nGeänderte Basis:", basis)
print("kopie_list  (unverändert):", kopie_list)
print("kopie_copy  (unverändert):", kopie_copy)
print("kopie_slice (unverändert):", kopie_slice)


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Vier Eigenschaften einer Variable/Referenz:
#     Jedes Objekt besitzt Name (Bezeichner), Wert, Datentyp (type()) und
#     eindeutige Identität/Speicheradresse (id()).
#
#  2. Wertgleichheit (==) vs. Objektidentität (is):
#     a == b vergleicht die Werte; a is b prüft id(a) == id(b) (Identität im
#     Arbeitsspeicher).
#
#  3. Seiteneffekte bei veränderbaren (mutable) Objekten:
#     Eine Zuweisung b = a kopiert bei Listen und Dictionaries nur die Referenz.
#     Unabhängige flache Kopien entstehen mit a.copy(), list(a) oder a[:].
#
# ══════════════════════════════════════════════════════════════════════════════
