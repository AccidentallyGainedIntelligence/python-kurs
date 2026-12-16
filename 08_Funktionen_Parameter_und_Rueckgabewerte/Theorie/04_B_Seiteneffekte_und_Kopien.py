"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 08 · THEORIE 4
  Seiteneffekte bei veränderlichen Daten (`list`, `dict`, `set`) und Kopien
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Erkennen, warum das direkte Ändern einer übergebenen Liste auch die
     Originalvariable außerhalb der Funktion verändert (Seiteneffekt).
  2. Verstehen, wie wir Daten beim Aufruf mit `.copy()`, `list(...)` oder `[:]`
     schützen.
  3. Funktionen von vornherein sauber schreiben, indem wir eine neue Liste
     erzeugen statt das Original zu überschreiben.

Stell dir vor, wir berechnen für eine Rabatt-Vorschau neue Preise auf Basis
unserer gespeicherten Preisliste. Ändert die Funktion das Original direkt im
Speicher, sind unsere echten Verkaufspreise plötzlich überschrieben:

  Mit Seiteneffekt (beide zeigen auf dasselbe Objekt):
  original ──┐
             ▼
         ┌───────────┐
         │ [6, 2, 8] │  ◄── Original wurde unbemerkt mitverändert!
         └───────────┘
             ▲
  zahlen ────┘

  Ohne Seiteneffekt (getrennte Listen im Speicher):
  original ──▶ [3, 1, 4]      ergebnis ──▶ [6, 2, 8]

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  Seiteneffekt │ Eine Veränderung außerhalb der Funktion, z. B. wenn eine
               │ übergebene Liste im Arbeitsspeicher direkt überschrieben wird.

  veränderlich │ Datentypen wie `list`, `dict` oder `set` (mutable), deren
  (mutable)    │ Inhalt sich nachträglich ändern lässt, ohne ein neues Objekt
               │ anzulegen.

  Referenz     │ Ein Verweis auf das eigentliche Objekt im Speicher – bei der
               │ Übergabe einer Liste erhält die Funktion denselben Verweis.

  .copy()      │ Eine Methode, die eine flache Kopie einer Liste anlegt, damit
               │ Änderungen an der Kopie das Original unangetastet lassen.

  List Comp.   │ Kurzform `[wert * 2 for wert in zahlen]`: baut kompakt eine
               │ komplett neue Liste auf, ohne die Ausgangsliste anzufassen.
"""


# ──────────────────────────────────────────────────────────────────────────────
#  1 · DER SEITENEFFEKT IN AKTION (IN-PLACE-ÄNDERUNG)
# ──────────────────────────────────────────────────────────────────────────────
#  In dieser ersten Funktion greifen wir über `zahlen[i] *= 2` direkt auf jedes
#  Element der übergebenen Liste zu. Weil `zahlen` auf genau dasselbe Listen-
#  objekt zeigt wie die Variable beim Aufrufer, wird auch das Original geändert.

def verdopple_mit_seiteneffekt(zahlen: list[int]) -> list[int]:
    """Verändert die übergebene Liste direkt im Speicher (Achtung: Seiteneffekt!).

    >>> werte = [3, 1, 4]
    >>> verdopple_mit_seiteneffekt(werte)
    [6, 2, 8]
    >>> werte
    [6, 2, 8]
    """
    for i in range(len(zahlen)):
        zahlen[i] *= 2
    return zahlen


# ──────────────────────────────────────────────────────────────────────────────
#  2 · DIE SAUBERE LÖSUNG: NEUE LISTE ERZEUGEN STATT ORIGINAL ÄNDERN
# ──────────────────────────────────────────────────────────────────────────────
#  Viel sicherer ist es, die übergebene Liste nur zu lesen und das Ergebnis in
#  einer frischen Liste zurückzugeben. Die List Comprehension erledigt genau das
#  in einer einzigen, gut lesbaren Zeile.

def verdopple_ohne_seiteneffekt(zahlen: list[int]) -> list[int]:
    """Erstellt sauber eine neue Liste und lässt das Original unangetastet.

    >>> original = [3, 1, 4, 1, 5]
    >>> verdopple_ohne_seiteneffekt(original)
    [6, 2, 8, 2, 10]
    >>> original
    [3, 1, 4, 1, 5]
    """
    return [wert * 2 for wert in zahlen]


# ──────────────────────────────────────────────────────────────────────────────
#  3 · LIVE-VERGLEICH: KOPIE BEIM AUFRUF VS. REINE FUNKTION
# ──────────────────────────────────────────────────────────────────────────────
#  Müssen wir eine fremde Funktion aufrufen, die Seiteneffekte hat, schützen wir
#  unsere Daten mit `basis.copy()`. Noch besser ist unsere eigene reine Funktion,
#  die das Original von selbst unverändert lässt.

if __name__ == "__main__":
    basis = [3, 1, 4, 1, 5]
    # Schutz über Kopie beim Aufruf: .copy(), list(...) oder [:]
    print("Kopie verdoppelt (.copy()):", verdopple_mit_seiteneffekt(basis.copy()))
    print("Original bleibt unverändert:", basis)
    print("Saubere Funktion ohne Seiteneffekt:", verdopple_ohne_seiteneffekt(basis))
    print("Original weiterhin unverändert:", basis)


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Referenzübergabe bei veränderlichen Objekten (mutable):
#     Wird eine Liste (`list`), ein Dictionary (`dict`) oder ein Set (`set`)
#     übergeben, arbeitet die Funktion auf demselben Speicherobjekt. Direkte
#     Änderungen erzeugen einen Seiteneffekt beim Aufrufer.
#
#  2. Schutzstrategien gegen Seiteneffekte:
#     Entweder beim Aufruf eine Kopie übergeben (`liste.copy()`, `list(liste)`
#     oder Slicing `liste[:]`) oder innerhalb der Funktion eine neue Struktur
#     aufbauen und zurückgeben.
#
#  3. Reine Funktionen bevorzugen:
#     Funktionen ohne unerwartete Seiteneffekte sind leichter zu testen, besser
#     nachvollziehbar und verursachen deutlich weniger Folgefehler.
#
# ══════════════════════════════════════════════════════════════════════════════
