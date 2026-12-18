"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 15 · PRAXIS 1
  Vorher/Nachher-Refactoring: Gleiches Ergebnis, deutlich besserer Code
══════════════════════════════════════════════════════════════════════════════

AUFGABENSTELLUNG:
  Nimm eine vorhandene, unuebersichtliche Auswertungsfunktion, ueberarbeite
  sie nach PEP-8- und Clean-Code-Regeln (sprechende Namen, Aufspaltung in
  kleine Funktionen, klare Fehlerbehandlung) und beweise automatisch, dass
  die neue Version fuer dieselben Eingaben exakt dasselbe Ergebnis liefert.

ZIEL & AGENDA DIESER DATEI:
  1. Einen unaufgeraeumten Codeblock als Ausgangszustand erkennen.
  2. Die Logik sauber in Parsing (Datenbereinigung) und Berechnung trennen.
  3. Per Vergleichstest sicherstellen, dass das Refactoring nichts bricht.

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB
──────────────────────────────────────────────────────────────────────────────
  Parsing      │ Das Einlesen und Umwandeln von Rohtexten (z. B. "12.5") in
               │ echte Zahlen, inklusive Abfangen fehlerhafter Eintraege.

  Regressions- │ Ein Vergleichstest, der prueft, ob bestehendes Verhalten nach
  test         │ dem Umbau exakt erhalten geblieben ist.

Automatische Beispieltests (Doctests):
>>> alt_auswerten(["12.5", "abc", "-3", "7.5"])
(2, 10.0)
>>> neu_auswerten(["12.5", "abc", "-3", "7.5"])
(2, 10.0)
>>> verhalten_identisch(["10", "x", "20", "0", "-5", "30"])
True
"""


# ──────────────────────────────────────────────────────────────────────────────
#  1 · VORHER: ALLES IN EINER FUNKTION MIT KRYPTISCHEN NAMEN
# ──────────────────────────────────────────────────────────────────────────────

def alt_auswerten(rohdaten: list[str]) -> tuple[int, float]:
    """Unaufgeraeumte Ausgangsversion (alles in einer Schleife)."""
    s = 0.0
    c = 0
    for x in rohdaten:
        try:
            v = float(x)
            if v > 0:
                s = s + v
                c = c + 1
        except ValueError:
            pass
    if c == 0:
        return (0, 0.0)
    return (c, round(s / c, 2))


# ──────────────────────────────────────────────────────────────────────────────
#  2 · NACHHER: SAUBER GETRENNT IN PARSING UND AUSWERTUNG
# ──────────────────────────────────────────────────────────────────────────────

def parse_positive_zahlen(rohdaten: list[str]) -> list[float]:
    """Filtert gueltige positive Kommazahlen robust per try/except."""
    gueltig: list[float] = []
    for eintrag in rohdaten:
        try:
            wert = float(eintrag)
        except ValueError:
            continue
        if wert > 0:
            gueltig.append(wert)
    return gueltig


def neu_auswerten(rohdaten: list[str]) -> tuple[int, float]:
    """Refaktorierte Version: klare Hilfsfunktion, PEP-8, sprechende Namen."""
    werte = parse_positive_zahlen(rohdaten)
    if not werte:
        return (0, 0.0)
    return (len(werte), round(sum(werte) / len(werte), 2))


# ──────────────────────────────────────────────────────────────────────────────
#  3 · SICHERHEITSNETZ: VERHALTEN IDENTISCH?
# ──────────────────────────────────────────────────────────────────────────────

def verhalten_identisch(rohdaten: list[str]) -> bool:
    """Prueft, ob Vorher- und Nachher-Version exakt dasselbe liefern."""
    return alt_auswerten(rohdaten) == neu_auswerten(rohdaten)


if __name__ == "__main__":
    probe = ["19.90", "fehler", "-2.5", "10.10", "0"]
    print("Vorher :", alt_auswerten(probe))
    print("Nachher:", neu_auswerten(probe))
    print("Identisch:", verhalten_identisch(probe))

# ══════════════════════════════════════════════════════════════════════════════
#  MERKSAETZE ZUM MITNEHMEN
# ══════════════════════════════════════════════════════════════════════════════
#  1. Erst einen Test fuer das alte Verhalten haben, dann umbauen.
#  2. Datenbereinigung und Berechnung in getrennte Funktionen auslagern.
#  3. Sprechende Variablennamen sparen spaeter jede Menge Suchzeit.
