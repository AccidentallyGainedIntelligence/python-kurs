"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 04 · THEORIE 3
  Tupel (unveränderlich) und Dictionaries (Schlüssel-Wert-Zuordnungen)
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Tupel sicher anlegen (inklusive der Komma-Regel bei 1-Element-Tupeln),
     entpacken und verschachtelt auslesen.
  2. Dictionaries mit Schlüssel-Wert-Paaren aufbauen, verändern, mit .pop()
     entfernen und mit .get() absturzsicher abfragen.
  3. Verstehen, wie wir mit .copy() ungewollte Seiteneffekte bei Dictionaries
     zuverlässig verhindern.

Stell dir vor, wir speichern einerseits feste Koordinaten, die niemand
versehentlich überschreiben darf (Tupel), und andererseits strukturierte
Datensätze wie Spielerprofile oder Schachspalten, bei denen wir Werte über
klare Namen statt Positionsnummern nachschlagen (Dictionary):

  Tupel (Index 0, 1, 2):            Dictionary (Schlüssel -> Wert):
  ┌──────┬──────┬──────┐            ┌────────────┬────────────┐
  │ "a"  │  10  │ True │            │ "Name"     │ "Anna"     │
  └──────┴──────┴──────┘            │ "Punkte"   │ 10         │
  unveränderbar (immutable)         └────────────┴────────────┘

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  tuple      │ Geordnete, unveränderbare (immutable) Sammlung in runden
             │ Klammern. Ein 1-Element-Tupel braucht zwingend ein Komma: (1,).

  Unpacking  │ Entpacken mehrerer Werte aus einem Tupel direkt in einzelne
             │ Variablen in einer Zeile (z. B. a, b = 1, 2).

  dict       │ Dictionary (Wörterbuch / Map): Speichert Schlüssel-Wert-Paare
             │ in {schluessel: wert}. Schlüssel müssen eindeutig sein.

  .get()     │ Sichere Abfrage-Methode für Dictionaries: Fehlt ein Schlüssel,
             │ gibt .get() None oder einen Standardwert statt eines KeyError.

  .copy()    │ Erstellt eine eigenständige Kopie eines Dictionaries, damit
             │ Änderungen am Original nicht ungewollt auf die Kopie wirken.
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR ARBEITEN MIT TUPELN (UNVERÄNDERLICH, UNPACKING, VERSCHACHTELT)
# ──────────────────────────────────────────────────────────────────────────────
#  Ein Tupel verhält sich beim Lesen wie eine Liste, schützt seine Werte aber
#  vor versehentlichem Überschreiben (mein_tup[0] = 99 würde einen TypeError
#  auslösen). Beachte besonders (1,) — ohne das Komma wäre (1) nur die Zahl 1!

mein_tup = (1, 2, "a", "b", True)
print("Tuple-Element [0]:", mein_tup[0])

einzel_tup = (1,)
print("Typ von (1,):", type(einzel_tup))

a, b = 1, 2
print("Unpacking a, b:", a, b)

t1 = (1, 2)
t2 = (3, 4)
zusammen = t1 + t2
print("Verbundener Tuple:", zusammen)
print("Wiederholt (* 3):", zusammen * 3)
print("Tuple -> Liste -> Tuple:", tuple(list(zusammen)))

#  Auch Tupel können Listen und weitere Tupel enthalten — wir greifen einfach
#  Stufe für Stufe mit doppelten Index-Klammern hinein:
komplex = ("Orange", [10, 20, 30], (5, 15, 25))
print("Wert 20 aus innerer Liste [1][1]:", komplex[1][1])
print("Wert 15 aus innerem Tuple [2][1]:", komplex[2][1])


# ──────────────────────────────────────────────────────────────────────────────
#  2 · WIR BAUEN, ÄNDERN UND DURCHSUCHEN DICTIONARIES
# ──────────────────────────────────────────────────────────────────────────────
#  Achtung bei {1: 1.5, True: False}: In Python gilt True == 1, weshalb der
#  Schlüssel True denselben Schlüsselplatz wie 1 überschreibt!
#  Mit .update() ergänzen wir Paare, mit .pop() entfernen wir gezielt und
#  erhalten den gelöschten Wert zurück.

mein_dict = {"Schlüssel": "Wert", 1: 1.5, True: False}
print("\nDictionary:", type(mein_dict), mein_dict)
print('Wert für "Schlüssel":', mein_dict["Schlüssel"])

mein_dict["Schlüssel"] = 100
mein_dict["neu"] = "Hallo"
mein_dict.update({3: "z"})
print("Nach Änderungen:", mein_dict)

entfernt = mein_dict.pop(1)
print("Mit pop(1) entfernt:", entfernt, "| Rest:", mein_dict)

print("keys():", list(mein_dict.keys()))
print("values():", list(mein_dict.values()))
print("items():", list(mein_dict.items()))

#  Mit .get() fragen wir Schlüssel absturzsicher ab, ohne einen KeyError zu
#  riskieren, falls der Schlüssel noch gar nicht existiert:
print('get("fehlt"):', mein_dict.get("fehlt"))
print('get("fehlt", "Gibt es nicht"):', mein_dict.get("fehlt", "Gibt es nicht"))


# ──────────────────────────────────────────────────────────────────────────────
#  3 · DICTIONARIES AUS PAAREN, ZUORDNUNGSTABELLEN UND SICHERES KOPIEREN
# ──────────────────────────────────────────────────────────────────────────────
#  Mit dict(paare) wandeln wir eine 2D-Liste aus Zweierpaaren direkt in ein
#  Dictionary um. Und am Schluss sehen wir denselben wichtigen Kopier-Effekt
#  wie bei Listen: "alias = original" zeigt auf dasselbe Dictionary, erst
#  original.copy() trennt beide sauber voneinander!

paare = [[1, "Hans"], [3, "Peter"], [4, "Rainer"]]
namen_dict = dict(paare)
print("dict() aus 2D-Liste:", namen_dict)

columns = {"a": 0, "b": 1, "c": 2, "d": 3, "e": 4, "f": 5, "g": 6, "h": 7}
print('Spalte "e" hat den Index:', columns["e"])

original = {"Name": "Anna", "Punkte": 10}
alias = original
kopie = original.copy()
original["Punkte"] = 99
print("\noriginal:", original, "| alias (mitgeändert!):", alias, "| kopie (unverändert):", kopie)


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Unveränderlichkeit und 1-Element-Tupel:
#     Tupel sind immutable; ein einelementiges Tupel erfordert zwingend ein
#     nachgestelltes Komma: (1,).
#
#  2. Sicherer Dictionary-Zugriff mit .get():
#     d[schluessel] wirft bei fehlendem Schlüssel einen KeyError;
#     d.get(schluessel, standardwert) liefert stattdessen sicher None bzw. den
#     angegebenen Ersatzwert.
#
#  3. Referenz vs. Kopie bei Dictionaries:
#     Eine einfache Zuweisung alias = original kopiert nur die Referenz; eine
#     eigenständige Kopie entsteht über original.copy() oder dict(original).
#
# ══════════════════════════════════════════════════════════════════════════════
