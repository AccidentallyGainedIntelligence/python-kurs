"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 09 · THEORIE 3
  Hinter die Kulissen schauen mit `globals()` und `locals()`
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Verstehen, dass Python Namensräume intern wie Wörterbücher (Dictionaries)
     aus Name-Wert-Paaren verwaltet.
  2. Mit `locals()` alle aktuellen Parameter und lokalen Variablen einer
     Funktion auslesen und mit `globals()` prüfen, was global existiert.
  3. Den wichtigen Unterschied beim Schreiben kennen: `locals()["wert"] = 999`
     verändert die lokale Variable in einer Funktion nicht dauerhaft.

So sieht ein Namensraum für Python zur Laufzeit aus:

  locals() in zeige_lokale_namen(3, 4):
  ┌─────────┬──────┐
  │ 'a'     │  3   │
  │ 'b'     │  4   │
  │ 'summe' │  7   │
  └─────────┴──────┘

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  globals()  │ Liefert das Wörterbuch aller Namen auf oberster Modulebene
             │ (inklusive eigener Variablen, Funktionen und Systemnamen).

  locals()   │ Liefert innerhalb einer Funktion eine Momentaufnahme aller
             │ dort bisher definierten Parameter und lokalen Variablen.

  dict(...)  │ Erstellt eine saubere Dictionary-Kopie, die wir gefahrlos
             │ zurückgeben oder weiterverarbeiten können.

Automatische Beispieltests (Doctests):
>>> zeige_lokale_namen(3, 4)
{'a': 3, 'b': 4, 'summe': 7}
>>> ist_name_global("kurs_thema")
True
"""

kurs_thema = "Namensräume und Rekursion"


# ──────────────────────────────────────────────────────────────────────────────
#  1 · LOKALEN NAMENSRAUM MIT `locals()` AUSLESEN
# ──────────────────────────────────────────────────────────────────────────────
#  Zum Debugging oder Lernen ist `locals()` sehr anschaulich: Es zeigt exakt,
#  welche Parameter (`a`, `b`) und lokalen Variablen (`summe`) bis zu dieser
#  Zeile angelegt wurden.

def zeige_lokale_namen(a: int, b: int) -> dict[str, int]:
    """Gibt das lokale Namensraum-Dictionary dieser Funktion zurück."""
    summe = a + b
    # `locals()` enthält genau die Parameter und lokalen Variablen bis zu dieser Zeile
    return dict(locals())


# ──────────────────────────────────────────────────────────────────────────────
#  2 · GLOBALEN NAMENSRAUM MIT `globals()` PRÜFEN
# ──────────────────────────────────────────────────────────────────────────────
#  Mit `variablen_name in globals()` prüfen wir schnell, ob ein bestimmter
#  Bezeichner auf Modulebene bereits definiert ist.

def ist_name_global(variablen_name: str) -> bool:
    """Prüft, ob ein Bezeichner aktuell im globalen Namensraum existiert."""
    return variablen_name in globals()


# ──────────────────────────────────────────────────────────────────────────────
#  3 · WARUM SCHREIBEN IN `locals()` NICHT WIRKT
# ──────────────────────────────────────────────────────────────────────────────
#  Innerhalb einer Funktion liefert `locals()` lediglich eine Momentaufnahme.
#  Selbst wenn wir dort `"wert"` auf `999` setzen, bleibt die eigentliche lokale
#  Variable `wert` bei `10`.

def demo_locals_schreibschutz() -> int:
    """Zeigt, dass Schreiben in `locals()` die lokale Variable nicht verändert.

    >>> demo_locals_schreibschutz()
    10
    """
    wert = 10
    locals()["wert"] = 999  # Hat keinen dauerhaften Effekt auf die lokale Variable
    return wert


# ──────────────────────────────────────────────────────────────────────────────
#  4 · LIVE-TEST IM TERMINAL
# ──────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    import doctest

    print("=== Theorie 3: globals() und locals() ===")
    print("Lokale Namen in zeige_lokale_namen(3, 4):", zeige_lokale_namen(3, 4))
    print("Ist 'kurs_thema' global vorhanden?", ist_name_global("kurs_thema"))
    print("Wert nach locals()['wert'] = 999:", demo_locals_schreibschutz())
    doctest.testmod(verbose=False)


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Introspektion statt Manipulation:
#     `globals()` und `locals()` eignen sich zum Inspizieren und Debuggen von
#     Namensräumen – reguläre Variablenänderungen erfolgen immer per direkter
#     Zuweisung, niemals über Dictionary-Tricks.
#
#  2. Momentaufnahme bei `locals()`:
#     Änderungen am Rückgabe-Dictionary von `locals()` innerhalb einer Funktion
#     verändern lokale Variablen nicht zuverlässig.
#
# ══════════════════════════════════════════════════════════════════════════════
