"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 04 · THEORIE 6
  Sets (Mengen ohne Duplikate), Mengenoperationen und Frozensets
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Verstehen, wie Sets doppelte Werte automatisch entfernen und warum ein
     leeres Set immer mit set() (niemals {}) erstellt wird.
  2. Duplikate aus einer Liste blitzschnell über list(set(...)) bereinigen.
  3. Die vier klassischen Mengenoperationen (union, intersection, difference,
     symmetric_difference) und das unveränderliche frozenset anwenden.

Stell dir vor, wir vergleichen zwei Kunden- oder E-Mail-Listen: Welche Adressen
kommen in beiden Listen vor, welche nur in der ersten und wie entfernen wir
Doppelte sofort? Genau dafür sind Sets gemacht:

  a = {1, 2, 3}     b = {2, 3, 4}
  ┌──────────────────────────────┬──────────────┐
  │ a.union(b)                   │ {1, 2, 3, 4} │  alle zusammen
  │ a.intersection(b)            │ {2, 3}       │  in beiden enthalten
  │ a.difference(b)              │ {1}          │  nur in a
  │ a.symmetric_difference(b)    │ {1, 4}       │  nur in genau einer Menge
  └──────────────────────────────┴──────────────┘

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  set        │ Ungeordnete, veränderbare Sammlung ohne Duplikate und ohne
             │ Index (mein_set[0] ist nicht erlaubt und wirft einen TypeError).

  {} vs set()│ Leere geschweifte Klammern {} erzeugen IMMER ein leeres
             │ Dictionary (dict) — für ein leeres Set schreiben wir set().

  frozenset  │ Die unveränderliche (immutable) Variante eines Sets: Kein
             │ .add() und kein .remove() möglich (wirft AttributeError).
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR LEGEN EIN SET AN UND TESTEN .add(), .remove() UND {} VS. set()
# ──────────────────────────────────────────────────────────────────────────────
#  Doppelte Einträge wie 1 und 2 verschwinden beim Anlegen automatisch.
#  Achte danach auf die Typprüfung von {} und set() — eine klassische Falle!

mein_set = {1, 1.5, 2, "a", 1, 2}
print("Set ohne Duplikate:", mein_set)

mein_set.add(21)
mein_set.remove(2)
print("Nach add(21) und remove(2):", mein_set)

print("\nTyp von {}:", type({}))
print("Typ von set():", type(set()))


# ──────────────────────────────────────────────────────────────────────────────
#  2 · PRAXIS-TRICK: DUPLIKATE AUS EINER LISTE ENTFERNEN
# ──────────────────────────────────────────────────────────────────────────────
#  Indem wir eine Liste kurz in ein Set und direkt wieder zurück in eine Liste
#  wandeln, verschwinden alle doppelten Werte in einer einzigen Zeile. Da ein
#  Set ungeordnet ist, kann sich die ursprüngliche Reihenfolge dabei ändern.

mit_duplikaten = [1, 2, 2, 3, 4, 5, 5, 6, 7, 8, 9, 0, 5, 4, 3, 2, 1]
ohne_duplikate = list(set(mit_duplikaten))
print("\nListe ohne Duplikate (Reihenfolge kann sich ändern):", ohne_duplikate)


# ──────────────────────────────────────────────────────────────────────────────
#  3 · WIR FÜHREN DIE VIER MENGENOPERATIONEN AUS UND BAUEN EIN FROZENSET
# ──────────────────────────────────────────────────────────────────────────────
#  Mit union, intersection, difference und symmetric_difference vergleichen wir
#  zwei Mengen sauber wie in der Mathematik. Zum Schluss legen wir noch ein
#  frozenset an, das danach nicht mehr verändert werden darf.

a = {1, 2, 3}
b = {2, 3, 4}
print("\nVereinigung (union):               ", a.union(b))
print("Schnittmenge (intersection):       ", a.intersection(b))
print("Differenz (nur in a):              ", a.difference(b))
print("Symmetrische Differenz (nur in 1): ", a.symmetric_difference(b))

mein_frozen = frozenset({1, 2, 3})
print("\nFrozenset:", mein_frozen, "| Typ:", type(mein_frozen))


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Eigenschaften von Sets:
#     Sets sind ungeordnet, nicht indizierbar und enthalten jedes Element
#     höchstens einmal. Ein leeres Set wird zwingend über set() erzeugt, da {}
#     ein leeres Dictionary erstellt.
#
#  2. Mengenoperationen:
#     union (Vereinigung), intersection (Schnittmenge), difference (Differenz)
#     und symmetric_difference (symmetrische Differenz) liefern jeweils ein
#     neues Set zurück.
#
#  3. Frozenset:
#     frozenset ist das unveränderliche (immutable) Gegenstück zu set und kann
#     dadurch selbst als Schlüssel in einem Dictionary oder Element in einem
#     anderen Set dienen.
#
# ══════════════════════════════════════════════════════════════════════════════
