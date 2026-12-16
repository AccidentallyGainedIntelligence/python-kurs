"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 08 · THEORIE 3
  Rückgabewerte (`return`), sicheres `None`-Verhalten und Tuple-Unpacking
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Verstehen, wie `return` ein Ergebnis zurückliefert und die Funktion sofort
     beendet.
  2. Vermeiden, dass fehlende `else`-Rückgaben heimlich `None` liefern und
     Folgerechnungen zum Absturz bringen.
  3. Mehrere Ergebnisse als Tuple zurückgeben und sauber auf einzelne Variablen
     entpacken (Tuple-Unpacking).

Stell dir eine Lohnabrechnung vor: Erst schlagen wir zu einer Mitarbeiter-ID
das Jahresgehalt nach, dann reichen wir dieses Ergebnis direkt an die
Steuerberechnung weiter (Chaining):

  ┌─────────────────────┐      45000      ┌─────────────────────┐
  │ liefere_gehalt(222) │ ──────────────▶ │ berechne_steuer(..) │ ──▶ 22500.0
  └─────────────────────┘                 └─────────────────────┘

Liefert `liefere_gehalt(444)` bei unbekannter ID `0` statt `None`, läuft die
Kette ohne `TypeError` stabil durch.

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  return     │ Gibt einen Wert (oder mehrere als Tuple) an den Aufrufer zurück
             │ und verlässt den Funktionsrumpf sofort.

  None       │ Pythons Standard-Rückgabewert, wenn eine Funktion ohne `return`
             │ endet – mit `None` kann man nicht rechnen (`None * 0.5` crasht).

  Chaining   │ Das direkte Verschachteln von Funktionsaufrufen: Der Rückgabe-
             │ wert der inneren Funktion wird sofort Argument der äußeren.

  Tuple      │ Eine geordnete, unveränderliche Sammlung mehrerer Werte, z. B.
             │ `(brutto, steuer, netto)`.

  Tuple-     │ Das direkte Verteilen eines zurückgegebenen Tuples auf mehrere
  Unpacking  │ Einzelvariablen in einer Zeile: `b, s, n = gehalt_uebersicht(...)`.

  TypeError  │ Ein Laufzeitfehler in Python, wenn eine Rechenoperation auf
             │ unverträgliche Datentypen trifft (z. B. `None * 0.5`).
"""


# ──────────────────────────────────────────────────────────────────────────────
#  1 · KONSISTENTE RÜCKGABEWERTE IN ALLEN VERZWEIGUNGEN
# ──────────────────────────────────────────────────────────────────────────────
#  Wir bauen zuerst eine Gehaltsabfrage nach Mitarbeiter-ID. Entscheidend ist
#  der `else`-Zweig: Weil auch unbekannte IDs sauber `0` zurückgeben, bleibt
#  der Rückgabetyp in jedem Pfad eine Ganzzahl (`int`).

def liefere_gehalt(mitarbeiter_nr: int) -> int:
    """Liefert das Jahresgehalt einer Mitarbeiter-ID; unbekannte IDs liefern 0 statt None.

    >>> liefere_gehalt(222)
    45000
    >>> liefere_gehalt(444)
    0
    """
    if mitarbeiter_nr == 111:
        return 30000
    elif mitarbeiter_nr == 222:
        return 45000
    elif mitarbeiter_nr == 333:
        return 60000
    else:
        # Alle Pfade geben eine Zahl zurück -> kein Absturz bei späterer Multiplikation.
        return 0


# ──────────────────────────────────────────────────────────────────────────────
#  2 · FUNKTIONSVERKETTUNG (CHAINING) FÜR DIE STEUERBERECHNUNG
# ──────────────────────────────────────────────────────────────────────────────
#  Jetzt schließen wir die zweite Funktion an. Da `liefere_gehalt(...)` immer
#  eine Zahl liefert, können wir den Aufruf direkt in `berechne_steuer(...)`
#  hineinreichen, ohne vorher auf `None` prüfen zu müssen.

def berechne_steuer(gehalt: float, satz: float = 0.5) -> float:
    """Berechnet den Steueranteil eines Gehalts.

    >>> berechne_steuer(45000)
    22500.0
    >>> berechne_steuer(liefere_gehalt(444))
    0.0
    """
    return gehalt * satz


# ──────────────────────────────────────────────────────────────────────────────
#  3 · MEHRERE ERGEBNISSE ZURÜCKGEBEN UND ENTPACKEN (TUPLE-UNPACKING)
# ──────────────────────────────────────────────────────────────────────────────
#  Manchmal reicht ein einzelner Rückgabewert nicht aus. Trennen wir hinter
#  `return` mehrere Werte durch Kommas, packt Python sie automatisch in ein
#  Tuple – beim Aufruf entpacken wir sie direkt in sprechende Variablen:
#
#    return brutto, steuer, netto  ──▶  (40000, 12000.0, 28000.0)
#                                          │       │        │
#                                          ▼       ▼        ▼
#                                       brutto   steuer   netto

def gehalt_uebersicht(brutto: float) -> tuple[float, float, float]:
    """Gibt Brutto, Steuer und Netto gemeinsam als Tuple zurück.

    >>> b, s, n = gehalt_uebersicht(40000)
    >>> (b, s, n)
    (40000, 12000.0, 28000.0)
    """
    steuer = brutto * 0.3
    netto = brutto - steuer
    return brutto, steuer, netto


# ──────────────────────────────────────────────────────────────────────────────
#  4 · LIVE-TEST: CHAINING UND TUPLE-UNPACKING IM TERMINAL
# ──────────────────────────────────────────────────────────────────────────────
#  Zum Abschluss testen wir beide Techniken im Zusammenspiel.

if __name__ == "__main__":
    # Chaining: Rückgabewert einer Funktion direkt an die nächste Funktion übergeben
    print("Steuer für ID 222:", berechne_steuer(liefere_gehalt(222)))
    print("Steuer für unbekannte ID 444:", berechne_steuer(liefere_gehalt(444)))

    # Tuple-Unpacking: Rückgabewerte direkt auf drei Variablen verteilen
    brutto, steuer, netto = gehalt_uebersicht(45000)
    print(f"Brutto: {brutto} | Steuer: {steuer} | Netto: {netto}")


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Wirkung von `return`:
#     `return` übergibt den Rückgabewert an die aufrufende Stelle und beendet
#     die Funktion unmittelbar. Code hinter einem erreichten `return` läuft nicht.
#
#  2. Vollständige Rückgabepfade:
#     Vermeide unbeabsichtigtes `None` in Verzweigungen. Wenn eine Funktion eine
#     Zahl liefern soll, sollten alle Zweige einen kompatiblen Wert zurückgeben.
#
#  3. Mehrfachrückgabe als Tuple:
#     `return a, b, c` liefert ein Tuple zurück, das beim Aufruf per Tuple-
#     Unpacking (`x, y, z = funktion()`) direkt in Einzelvariablen zerlegt wird.
#
# ══════════════════════════════════════════════════════════════════════════════
