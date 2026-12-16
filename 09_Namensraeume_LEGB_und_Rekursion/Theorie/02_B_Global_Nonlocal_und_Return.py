"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 09 · THEORIE 2
  `global`, `nonlocal` und warum `return` in der Praxis fast immer besser ist
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Verstehen, warum Lesen äußerer Variablen einfach klappt, Ändern aber ohne
     `global` oder `nonlocal` zu einer neuen lokalen Variable (oder einem
     `UnboundLocalError`) führt.
  2. Den Unterschied zwischen `global` (Modul-Ebene) und `nonlocal` (äußere
     Funktion) klar trennen.
  3. Sehen, warum `return` als saubere, nebenwirkungsfreie Lösung den Vorzug
     verdient.

Hier siehst du die drei Wege, einen Zähler zu verändern, direkt nebeneinander:

  global     ──▶  greift auf Dateiebene (G) zu   (versteckte Seiteneffekte!)
  nonlocal   ──▶  greift auf äußere Funktion (E) zu
  return     ──▶  Wert rein, neuer Wert raus     (klar, testbar, empfohlen!)

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  global     │ Schlüsselwort, mit dem eine Funktion Schreibzugriff auf eine
             │ Variable im globalen Namensraum (Dateiebene) anfordert.

  nonlocal   │ Schlüsselwort für verschachtelte Funktionen, um eine Variable
             │ der direkt umschließenden Funktion (Enclosing) zu verändern.

  Unbound-   │ Laufzeitfehler, wenn Python in einer Funktion eine Variable erst
  LocalError │ liest und später neu zuweist – ohne `global` bzw. `nonlocal`.

Automatische Beispieltests (Doctests):
>>> zaehler_demo_global()
11
>>> zaehler_demo_nonlocal()
2
>>> erhoehe_sauber_mit_return(10, 5)
15
"""

globaler_zaehler = 10


# ──────────────────────────────────────────────────────────────────────────────
#  1 · SCHREIBZUGRIFF AUF GLOBALE VARIABLEN MIT `global`
# ──────────────────────────────────────────────────────────────────────────────
#  Ohne die Zeile `global globaler_zaehler` würde `globaler_zaehler += 1` mit
#  einem `UnboundLocalError` abbrechen. Wichtig: Hinter `global name` darf in
#  derselben Zeile keine Zuweisung (`= ...`) stehen!

def zaehler_demo_global() -> int:
    """Ändert die globale Variable ausdrücklich per `global` (nur als Demo)."""
    global globaler_zaehler
    # Hinter `global` dürfen keine Rechenoperationen in derselben Zeile stehen
    globaler_zaehler += 1
    return globaler_zaehler


# ──────────────────────────────────────────────────────────────────────────────
#  2 · SCHREIBZUGRIFF AUF UMSCHLIESSENDE FUNKTION MIT `nonlocal`
# ──────────────────────────────────────────────────────────────────────────────
#  `schritte` liegt nicht global, sondern im Enclosing-Namensraum von
#  `zaehler_demo_nonlocal`. Deshalb nutzt die innere Funktion `nonlocal`.

def zaehler_demo_nonlocal() -> int:
    """Ändert eine Variable aus der umschließenden Funktion mit `nonlocal`."""
    schritte = 0

    def eins_weiter() -> None:
        nonlocal schritte
        schritte += 1

    eins_weiter()
    eins_weiter()
    return schritte


# ──────────────────────────────────────────────────────────────────────────────
#  3 · DIE BESTE PRAXIS-LÖSUNG: SAUBERER RÜCKGABEWERT MIT `return`
# ──────────────────────────────────────────────────────────────────────────────
#  In realen Programmen vermeiden wir `global` möglichst komplett: Wenn wir den
#  alten Wert als Argument übergeben und den neuen Wert zurückliefern, bleibt
#  jeder Zustand jederzeit nachvollziehbar.

def erhoehe_sauber_mit_return(aktueller_wert: int, plus: int) -> int:
    """Empfohlene Lösung ohne `global`: alten Wert rein, neuen Wert per `return` raus."""
    return aktueller_wert + plus


# ──────────────────────────────────────────────────────────────────────────────
#  4 · LIVE-TEST IM TERMINAL
# ──────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    import doctest

    print("=== Theorie 2: global, nonlocal und return ===")
    # Doctests vor eigenem Demo-Lauf prüfen, damit `globaler_zaehler` bei 10 startet
    doctest.testmod(verbose=False)
    punkte = 10
    punkte = erhoehe_sauber_mit_return(punkte, 5)
    print("Sauber mit return aktualisiert:", punkte)
    print("Nonlocal-Demo:", zaehler_demo_nonlocal())


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Lesen vs. Schreiben äußerer Variablen:
#     Lesender Zugriff auf globale oder umschließende Variablen funktioniert
#     automatisch nach LEGB. Schreibender Zugriff erfordert `global` bzw.
#     `nonlocal`.
#
#  2. `global` vs. `nonlocal`:
#     `global` bindet an den Modul-Namensraum (G); `nonlocal` bindet an den
#     nächstäußeren Funktions-Namensraum (E).
#
#  3. Wartbarer Code ohne globalen Zustand:
#     Bevorzuge Parameterübergabe und `return`, damit Funktionen frei von
#     versteckten Seiteneffekten bleiben.
#
# ══════════════════════════════════════════════════════════════════════════════
