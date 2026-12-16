"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 08 · PRAXISAUFGABE 7
  Alle Primzahlen bis `maximum` durch Funktions-Wiederverwendung finden
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Eine bestehende Hilfsfunktion (`ist_primzahl`) gezielt in einer zweiten
     Funktion (`primzahlen_bis`) wiederverwenden.
  2. Mit einer gefilterten List Comprehension alle Treffer im Bereich `0..maximum`
     kompakt einsammeln.
  3. Das Prinzip "eine Aufgabe pro Funktion" direkt in der Praxis erleben.

Aufgabenstellung:
Entwickle eine Funktion, die sämtliche Primzahlen im Bereich von 0 bis zu einem
übergebenen Höchstwert ermittelt, ausgibt und als Liste zurückliefert.

Statt die Primzahl-Prüfung doppelt zu programmieren, teilen wir die Arbeit auf
zwei klar getrennte Bausteine auf:

  range(0, maximum + 1) ──▶ Filter: ist_primzahl(n)? ──▶ [2, 3, 5, 7, ...]
                            (wiederverwendete Hilfsfunktion)

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  Hilfs-     │ Eine kleine, spezialisierte Funktion (`ist_primzahl`), die eine
  funktion   │ Teilaufgabe löst und von anderen Funktionen aufgerufen wird.

  List Comp. │ Kompakte Schreibweise `[n for n in ... if bedingung]`, die eine
  mit Filter │ neue Liste genau aus den Elementen baut, die `True` erfüllen.
"""


# ──────────────────────────────────────────────────────────────────────────────
#  1 · HILFSFUNKTION: PRÜFT GENAU EINE EINZELNE ZAHL
# ──────────────────────────────────────────────────────────────────────────────
#  Dieser Baustein kümmert sich ausschließlich um die Frage: "Ist `zahl` eine
#  Primzahl?" – klein, übersichtlich und jederzeit einzeln testbar.

def ist_primzahl(zahl: int) -> bool:
    """Hilfsfunktion zur Primzahlprüfung."""
    if zahl < 2:
        return False
    for teiler in range(2, int(zahl ** 0.5) + 1):
        if zahl % teiler == 0:
            return False
    return True


# ──────────────────────────────────────────────────────────────────────────────
#  2 · HAUPTFUNKTION: SAMMELT ALLE PRIMZAHLEN BIS `maximum`
# ──────────────────────────────────────────────────────────────────────────────
#  Jetzt ruft `primzahlen_bis` für jede Zahl `n` von `0` bis einschließlich
#  `maximum` unsere Hilfsfunktion `ist_primzahl(n)` auf. Alle Treffer landen
#  sauber in `ergebnis`, werden ausgegeben und per `return` zurückgeliefert.

def primzahlen_bis(maximum: int) -> list[int]:
    """Findet alle Primzahlen von 0 bis einschließlich `maximum`, druckt und liefert sie.

    >>> primzahlen_bis(25)
    [2, 3, 5, 7, 11, 13, 17, 19, 23]
    [2, 3, 5, 7, 11, 13, 17, 19, 23]
    >>> primzahlen_bis(1)
    []
    []
    """
    ergebnis = [n for n in range(0, maximum + 1) if ist_primzahl(n)]
    print(ergebnis)
    return ergebnis


# ──────────────────────────────────────────────────────────────────────────────
#  3 · LIVE-TEST IM TERMINAL
# ──────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    primzahlen_bis(35)


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Zerlegung in Teilfunktionen (Modularisierung):
#     Komplexe Aufgaben werden in kleine Funktionen mit genau einer Aufgabe
#     zerlegt – `primzahlen_bis` delegiert die Einzelprüfung an `ist_primzahl`.
#
#  2. Lesbare Filterung mit List Comprehension:
#     `[n for n in range(0, maximum + 1) if ist_primzahl(n)]` liest sich fast
#     wie ein deutscher Satz und ersetzt eine mehrzeilige `for`/`if`/`append`-Schleife.
#
# ══════════════════════════════════════════════════════════════════════════════
