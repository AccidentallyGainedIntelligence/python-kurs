"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 08 · PRAXISAUFGABE 3
  Funktion `anzahl_vokale`: Häufigkeiten gezielt in einem Dictionary zählen
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Ein Zähl-Dictionary mit festen Startwerten (`0`) für die fünf Vokale
     anlegen.
  2. Eingabetext mit `.lower()` vereinheitlichen, damit Groß- und
     Kleinschreibung zusammen gezählt werden.
  3. Jeden passenden Buchstaben mit `if zeichen in ergebnis:` hochzählen.

Aufgabenstellung:
Schreibe eine Funktion `anzahl_vokale`, die einen Text entgegennimmt und
ermittelt, wie oft jeder der fünf Vokale (`a`, `e`, `i`, `o`, `u`) darin
vorkommt. Groß- und Kleinschreibung spielen keine Rolle; das Ergebnis wird als
Dictionary mit den Vokalen als Schlüsseln und ihren Zählwerten zurückgegeben.

So wandert der Text Zeichen für Zeichen durch unser Zähl-Dictionary:

  "AEIOU" ──.lower()──▶ "aeiou" ──▶ ┌───┬───┬───┬───┬───┐
                                    │ a │ e │ i │ o │ u │
                                    │ 1 │ 1 │ 1 │ 1 │ 1 │
                                    └───┴───┴───┴───┴───┘

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  dict       │ Ein Wörterbuch aus Schlüssel-Wert-Paaren (`{"a": 0, ...}`),
             │ ideal zum Zählen von Kategorien oder Buchstaben.

  .lower()   │ String-Methode, die alle Großbuchstaben in Kleinbuchstaben
             │ umwandelt, ohne den ursprünglichen String zu verändern.

  in         │ Prüft bei einem Dictionary sehr schnell, ob ein bestimmter
             │ Schlüssel (hier der jeweilige Buchstabe) darin enthalten ist.
"""


# ──────────────────────────────────────────────────────────────────────────────
#  1 · VOKALE NORMALISIEREN UND IN EINEM DICTIONARY ZÄHLEN
# ──────────────────────────────────────────────────────────────────────────────
#  Indem wir alle fünf Vokale vorab mit `0` anlegen, fehlen im Ergebnis selbst
#  dann keine Schlüssel, wenn ein Vokal im Satz gar nicht vorkommt.

def anzahl_vokale(satz: str) -> dict[str, int]:
    """Zählt die Vokale a, e, i, o, u unabhängig von Groß- und Kleinschreibung.

    >>> anzahl_vokale("Programmieren macht richtig Freude!")
    {'a': 2, 'e': 4, 'i': 3, 'o': 1, 'u': 1}
    >>> anzahl_vokale("AEIOU aeiou")
    {'a': 2, 'e': 2, 'i': 2, 'o': 2, 'u': 2}
    """
    ergebnis = {"a": 0, "e": 0, "i": 0, "o": 0, "u": 0}
    for zeichen in satz.lower():
        if zeichen in ergebnis:
            ergebnis[zeichen] += 1
    return ergebnis


# ──────────────────────────────────────────────────────────────────────────────
#  2 · LIVE-TEST IM TERMINAL
# ──────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    print(anzahl_vokale("Programmieren macht richtig Freude!"))


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Normalisierung vor der Auswertung:
#     Mit `.lower()` oder `.casefold()` vereinheitlichen wir Textdaten vor dem
#     Vergleich, sodass `'A'` und `'a'` zuverlässig im selben Zähler landen.
#
#  2. Zähl-Dictionary vorbelegen:
#     Sind alle erwarteten Schlüssel bekannt, initialisieren wir das Dictionary
#     vorab mit `0` – das verhindert fehlende Schlüssel im Rückgabewert.
#
# ══════════════════════════════════════════════════════════════════════════════
