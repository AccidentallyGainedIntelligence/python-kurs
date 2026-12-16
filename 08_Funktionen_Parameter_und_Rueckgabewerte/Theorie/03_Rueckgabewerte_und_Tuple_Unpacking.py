"""
Kapitel 08 – Theorie 03: Rückgabewerte (`return`), `None` und Tuple-Unpacking.

Kernregeln:
- `return` liefert ein Ergebnis an den Aufrufer zurück UND beendet die Funktion sofort.
- Ohne `return` liefert jede Python-Funktion automatisch `None` zurück.
- Wenn ein Zweig einer Funktion einen Wert zurückgibt, sollten alle anderen Zweige
  (z. B. der `else`-Zweig) ebenfalls einen sinnvollen Wert zurückgeben, damit spätere
  Rechnungen nicht mit `TypeError` (z. B. `None * 0.5`) abstürzen.
- Gibt `return` mehrere Werte durch Komma getrennt zurück, verpackt Python sie
  automatisch als Tuple, das sich direkt entpacken lässt (Tuple-Unpacking).

# Praxisbeispiel:
# Gehaltsabfrage per Mitarbeiter-ID mit anschließender Steuerberechnung (Chaining)
# und Rückgabe von Brutto, Steuer und Netto als entpackbares Tuple.
"""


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


def berechne_steuer(gehalt: float, satz: float = 0.5) -> float:
    """Berechnet den Steueranteil eines Gehalts.

    >>> berechne_steuer(45000)
    22500.0
    >>> berechne_steuer(liefere_gehalt(444))
    0.0
    """
    return gehalt * satz


def gehalt_uebersicht(brutto: float) -> tuple[float, float, float]:
    """Gibt Brutto, Steuer und Netto gemeinsam als Tuple zurück.

    >>> b, s, n = gehalt_uebersicht(40000)
    >>> (b, s, n)
    (40000, 12000.0, 28000.0)
    """
    steuer = brutto * 0.3
    netto = brutto - steuer
    return brutto, steuer, netto


if __name__ == "__main__":
    # Chaining: Rückgabewert einer Funktion direkt an die nächste Funktion übergeben
    print("Steuer für ID 222:", berechne_steuer(liefere_gehalt(222)))
    print("Steuer für unbekannte ID 444:", berechne_steuer(liefere_gehalt(444)))

    # Tuple-Unpacking: Rückgabewerte direkt auf drei Variablen verteilen
    brutto, steuer, netto = gehalt_uebersicht(45000)
    print(f"Brutto: {brutto} | Steuer: {steuer} | Netto: {netto}")
