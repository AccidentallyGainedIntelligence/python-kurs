"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 04 · THEORIE 5
  Listen-Werkzeugkasten: Hinzufügen, Suchen, Entfernen und Sortieren
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Elemente gezielt mit .append() und .insert() in eine Liste aufnehmen.
  2. Mit len(), .count() und .index() Listen auswerten — inklusive der
     wichtigen Besonderheit, dass True beim Zählen wie 1 gewertet wird.
  3. Elemente mit .remove() und .pop() entfernen sowie den Unterschied
     zwischen .sort() (in-place) und sorted() (neue Liste) sicher beherrschen.

Stell dir vor, wir verwalten eine dynamische Aufgaben- oder Artikel-Liste.
Besonders beim Sortieren lohnt ein genauer Blick, ob wir das Original ändern
oder eine neue Kopie erhalten möchten:

  ┌──────────────────┬───────────────────────────┬──────────────────────────┐
  │ Aufruf           │ Verändert Original?       │ Rückgabewert             │
  ├──────────────────┼───────────────────────────┼──────────────────────────┤
  │ sorted(zahlen)   │ Nein (Original geschützt) │ Neue sortierte Liste     │
  │ zahlen.sort()    │ Ja (direkt in-place!)     │ None                     │
  └──────────────────┴───────────────────────────┴──────────────────────────┘

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  .append()  │ Hängt ein neues Element direkt ans Ende der Liste an.
  .insert()  │ Fügt ein Element an einer beliebigen Index-Position ein.

  .count() / │ .count(wert) zählt alle Treffer in der Liste; .index(wert)
  .index()   │ nennt die Position des allerersten Treffers.

  .remove()  │ Löscht das erste Vorkommen eines bestimmten Werts (kein
             │ Rückgabewert; ValueError, wenn der Wert fehlt).

  .pop()     │ Löscht per Position (Standard: letztes Element) und gibt das
             │ entfernte Element zur Weiterverarbeitung zurück.

  in-place   │ Veränderung direkt am bestehenden Objekt im Speicher (wie bei
             │ .sort(), .append() und .remove()) ohne neue Kopie.
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR FÜGEN ELEMENTE MIT .append() UND .insert() HINZU
# ──────────────────────────────────────────────────────────────────────────────
#  Wir starten mit einer gemischten Liste, hängen mit .append(1) hinten eine 1
#  an und schieben mit .insert(1, 3) den Wert 3 gezielt an Index 1 dazwischen.

liste = [1, 1.5, True, False, "Hallo"]
print("Startliste:", liste)

liste.append(1)
print("Nach append(1):", liste)

liste.insert(1, 3)
print("Nach insert(1, 3):", liste)


# ──────────────────────────────────────────────────────────────────────────────
#  2 · WIR PRÜFEN LÄNGE, HÄUFIGKEIT UND POSITION
# ──────────────────────────────────────────────────────────────────────────────
#  Spannende Python-Besonderheit bei liste.count(1): Weil bool eine Unterklasse
#  von int ist (True == 1), zählt Python auch das enthaltene True mit!

print("\nLänge len(liste):", len(liste))
print("Letztes Element via len - 1:", liste[len(liste) - 1])
print("Wie oft kommt 1 vor? count(1):", liste.count(1))
print("Erster Index von 1.5:", liste.index(1.5))


# ──────────────────────────────────────────────────────────────────────────────
#  3 · WIR ENTFERNEN ELEMENTE MIT .remove() UND .pop()
# ──────────────────────────────────────────────────────────────────────────────
#  .remove(1) entfernt nur das allererste Vorkommen von 1.
#  .pop() ohne Zahl nimmt das letzte Element herunter, .pop(2) das Element an
#  Index 2 — und beide liefern uns den entnommenen Wert direkt zurück.

liste.remove(1)
print("\nNach remove(1):", liste)

letztes = liste.pop()
print("pop() entfernte:", letztes, "| Liste:", liste)

an_index_2 = liste.pop(2)
print("pop(2) entfernte:", an_index_2, "| Liste:", liste)


# ──────────────────────────────────────────────────────────────────────────────
#  4 · WIR SORTIEREN: sorted() VS. .sort()
# ──────────────────────────────────────────────────────────────────────────────
#  Erst lassen wir sorted(zahlen) eine neue sortierte Liste erstellen — zahlen
#  bleibt unverändert. Danach sortieren wir zahlen mit .sort() direkt in-place.
#  Wichtig: Beim Sortieren dürfen Zahlen und Strings nicht gemischt sein, sonst
#  meldet Python einen TypeError!

zahlen = [9, 0, -1, 7, 1, 2, 5, 3, 54, 12, 17]
neu_sortiert = sorted(zahlen)
print("\nOriginal nach sorted():", zahlen)
print("Neue sortierte Liste:  ", neu_sortiert)

zahlen.sort()
print("Original nach .sort(): ", zahlen)

woerter = ["c", "b", "a"]
woerter.sort()
print("Alphabetisch sortiert: ", woerter)


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Einfügen und Entfernen bei Listen:
#     append() fügt am Ende an, insert(i, x) an Position i; remove(x) löscht
#     den ersten passenden Wert, pop(i) entfernt per Index und gibt das Element
#     als Rückgabewert zurück.
#
#  2. In-Place-Methode .sort() vs. Funktion sorted():
#     liste.sort() sortiert die bestehende Liste direkt und gibt None zurück;
#     sorted(liste) lässt das Original unverändert und liefert eine neue Liste.
#
#  3. Vergleichbarkeit beim Sortieren:
#     Alle Elemente einer zu sortierenden Liste müssen miteinander vergleichbar
#     sein (z. B. nur Zahlen oder nur Strings); gemischte Typen werfen TypeError.
#
# ══════════════════════════════════════════════════════════════════════════════
