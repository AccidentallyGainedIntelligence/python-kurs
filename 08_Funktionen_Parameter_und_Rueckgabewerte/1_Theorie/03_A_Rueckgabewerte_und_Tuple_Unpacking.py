"""Kapitel 08 – Theorie 03: Rückgabewerte (`return`), `None` und Tuple-Unpacking."""


# 1. Alle Zweige geben eine Zahl zurück (kein stilles None)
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
        return 0


# 2. Rückgabewert einer Funktion direkt an die nächste weiterreichen (Chaining)
def berechne_steuer(gehalt: float, satz: float = 0.5) -> float:
    """Berechnet den Steueranteil eines Gehalts.

    >>> berechne_steuer(45000)
    22500.0
    >>> berechne_steuer(liefere_gehalt(444))
    0.0
    """
    return gehalt * satz


# 3. Mehrere Werte als Tuple zurückgeben und direkt entpacken
def gehalt_uebersicht(brutto: float) -> tuple[float, float, float]:
    """Gibt Brutto, Steuer und Netto gemeinsam als Tuple zurück.

    >>> b, s, n = gehalt_uebersicht(40000)
    >>> (b, s, n)
    (40000, 12000.0, 28000.0)
    """
    steuer = brutto * 0.3
    netto = brutto - steuer
    return brutto, steuer, netto


# 4. Demo für Chaining und Tuple-Unpacking
if __name__ == "__main__":
    print("Steuer für ID 222:", berechne_steuer(liefere_gehalt(222)))
    print("Steuer für unbekannte ID 444:", berechne_steuer(liefere_gehalt(444)))

    brutto, steuer, netto = gehalt_uebersicht(45000)
    print(f"Brutto: {brutto} | Steuer: {steuer} | Netto: {netto}")
