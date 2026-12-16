"""Kapitel 09 – Theorie 2: global, nonlocal und die bessere Alternative return.

Kurz erklärt (für Laien):
Innerhalb einer Funktion darf Python äußere (globale oder umschließende)
Variablen problemlos LESEN. Sobald man ihnen aber einen neuen Wert zuweist
(z. B. `zaehler = zaehler + 1`), legt Python standardmäßig eine neue lokale
Variable an – oder wirft einen `UnboundLocalError`.

- Mit `global name` erlaubt man ausdrücklich das Ändern einer globalen Variable.
- Mit `nonlocal name` erlaubt man das Ändern einer Variable aus der äußeren Funktion.
- **Praxis-Regel:** `global` möglichst vermeiden (versteckte
  Seiteneffekte). Ein sauberer Rückgabewert mit `return` ist klarer und sicherer.

Beispiele (automatisch prüfbar per Doctest):
>>> zaehler_demo_global()
11
>>> zaehler_demo_nonlocal()
2
>>> erhoehe_sauber_mit_return(10, 5)
15
"""

globaler_zaehler = 10


def zaehler_demo_global() -> int:
    """Ändert die globale Variable ausdrücklich per `global` (nur als Demo)."""
    global globaler_zaehler
    # Hinter `global` dürfen keine Rechenoperationen in derselben Zeile stehen
    globaler_zaehler += 1
    return globaler_zaehler


def zaehler_demo_nonlocal() -> int:
    """Ändert eine Variable aus der umschließenden Funktion mit `nonlocal`."""
    schritte = 0

    def eins_weiter() -> None:
        nonlocal schritte
        schritte += 1

    eins_weiter()
    eins_weiter()
    return schritte


def erhoehe_sauber_mit_return(aktueller_wert: int, plus: int) -> int:
    """Empfohlene Lösung ohne `global`: alten Wert rein, neuen Wert per `return` raus."""
    return aktueller_wert + plus


if __name__ == "__main__":
    import doctest

    print("=== Theorie 2: global, nonlocal und return ===")
    # Doctests vor eigenem Demo-Lauf prüfen, damit `globaler_zaehler` bei 10 startet
    doctest.testmod(verbose=False)
    punkte = 10
    punkte = erhoehe_sauber_mit_return(punkte, 5)
    print("Sauber mit return aktualisiert:", punkte)
    print("Nonlocal-Demo:", zaehler_demo_nonlocal())
