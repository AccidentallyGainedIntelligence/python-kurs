"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 09 · PRAXISAUFGABE 2
  Globale Variable mit `global` schrittweise über eine Liste erhöhen
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Eine globale Variable `globale_Variable` gezielt aus einer Funktion heraus
     über das Schlüsselwort `global` aktualisieren.
  2. Jeden Zwischenstand beim Durchlaufen einer Zahlenliste nachvollziehen und
     als Verlaufs-Liste sammeln.

Aufgabenstellung:
Implementiere eine Funktion `erhoehe_wert`, die einen übergebenen Summanden
auf die globale Variable `globale_Variable` aufschlägt. Rufe die Funktion
nacheinander für jedes Element der Liste `zahlen` auf und gib den jeweiligen
Zwischenstand per `print` aus.
Beispielwerte: `zahlen = [3, 7, 4, 12, 6]`

So wächst `globale_Variable` Schritt für Schritt an:

  Start: 0 ──(+3)──▶ 3 ──(+7)──▶ 10 ──(+4)──▶ 14 ──(+12)──▶ 26 ──(+6)──▶ 32

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  global     │ Erlaubt einer Funktion, eine auf Dateiebene definierte Variable
             │ direkt zu überschreiben statt eine lokale Kopie anzulegen.

  +=         │ Kurzschreibweise für Addition und Zuweisung:
             │ `globale_Variable += wert` entspricht `globale_Variable = ... + wert`.

Automatische Beispieltests (Doctests):
>>> globale_Variable = 0
>>> fuehre_liste_aus([3, 7, 4, 12, 6])
[3, 10, 14, 26, 32]
"""

globale_Variable = 0
zahlen = [3, 7, 4, 12, 6]


# ──────────────────────────────────────────────────────────────────────────────
#  1 · GLOBALE VARIABLE PER `global` ERHÖHEN
# ──────────────────────────────────────────────────────────────────────────────
#  Ohne `global globale_Variable` würde Python bei `+=` einen
#  `UnboundLocalError` melden, weil es den Namen als lokal einstufen würde.

def erhoehe_wert(wert: int) -> int:
    """Addiert `wert` zur globalen Variable `globale_Variable` und gibt sie zurück."""
    global globale_Variable
    globale_Variable += wert
    return globale_Variable


# ──────────────────────────────────────────────────────────────────────────────
#  2 · LISTE DURCHLAUFEN UND ZWISCHENSTÄNDE PROTOKOLLIEREN
# ──────────────────────────────────────────────────────────────────────────────
#  Wir setzen `globale_Variable` vor jedem Durchlauf sauber auf `0` zurück und
#  sammeln jeden neuen Stand in `verlauf`, damit wir das Ergebnis per Doctest
#  prüfen und auf Wunsch im Terminal ausgeben können.

def fuehre_liste_aus(werte: list[int], mit_ausgabe: bool = False) -> list[int]:
    """Ruft `erhoehe_wert` für jeden Eintrag in `werte` auf und sammelt die Stände."""
    global globale_Variable
    globale_Variable = 0
    verlauf: list[int] = []
    for eintrag in werte:
        aktueller_stand = erhoehe_wert(eintrag)
        verlauf.append(aktueller_stand)
        if mit_ausgabe:
            print(f"Nach +{eintrag}: globale_Variable = {aktueller_stand}")
    return verlauf


# ──────────────────────────────────────────────────────────────────────────────
#  3 · LIVE-TEST IM TERMINAL
# ──────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    import doctest

    doctest.testmod(verbose=False)
    print("=== Aufgabe 2: erhoehe_wert ===")
    fuehre_liste_aus(zahlen, mit_ausgabe=True)


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Pflicht zu `global` bei Zuweisungen:
#     Sobald eine Funktion eine globale Variable mit `=` oder `+=` verändert,
#     muss zuvor `global variablenname` deklariert werden.
#
#  2. Sauberes Zurücksetzen für Tests:
#     Funktionen mit globalem Zustand sind nur dann zuverlässig testbar, wenn
#     der Ausgangswert vor jedem Testlauf eindeutig definiert wird.
#
# ══════════════════════════════════════════════════════════════════════════════
