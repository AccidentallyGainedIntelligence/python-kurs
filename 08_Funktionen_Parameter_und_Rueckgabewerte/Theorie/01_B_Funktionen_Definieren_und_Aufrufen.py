"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 08 · THEORIE 1
  Funktionen definieren, sauber benennen und gezielt aufrufen
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Verstehen, wie wir wiederkehrende Aufgaben mit `def` bündeln, statt Code
     ständig per Copy-Paste zu wiederholen.
  2. Den Unterschied zwischen Funktionsdefinition (Bauplan) und Funktionsaufruf
     mit `()` (Ausführung) sicher beherrschen.
  3. Eine eigene Suchschleife für den Maximalwert einer Liste schreiben – samt
     sauberer Behandlung einer leeren Liste (`None`).

Stell dir vor, wir berechnen für einen Grundriss oder einen Online-Shop hunderte
Rechteckflächen. Schreiben wir die Formel überall neu, müssen wir bei jeder
Änderung hunderte Stellen anfassen. Mit einer Funktion ändern wir genau eine:

  Eingaben (Parameter)          Funktion als Baustein            Ergebnis
  ┌───────────────────┐       ┌─────────────────────────┐       ┌────────┐
  │ breite=4, hoehe=12├──────▶│ berechne_flaeche_rechteck├──────▶│   48   │
  └───────────────────┘       └─────────────────────────┘       └────────┘

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  def        │ Schlüsselwort für "define": Damit legen wir eine eigene,
             │ wiederverwendbare Funktion unter einem klaren Namen an.

  Parameter  │ Die Platzhalter in den runden Klammern der Funktionsdefinition,
             │ z. B. `breite` und `hoehe` – sie nehmen später Werte entgegen.

  return     │ Gibt das berechnete Ergebnis an die aufrufende Stelle zurück
             │ und beendet die Ausführung der Funktion sofort.

  None       │ Pythons besonderer Wert für "kein Ergebnis" – jede Funktion
             │ ohne explizites `return` liefert automatisch `None` zurück.

  pass       │ Eine leere Anweisung als Platzhalter für unfertige Funktionen,
             │ damit Python keinen Syntaxfehler wegen eines leeren Blocks meldet.

  float      │ Datentyp für Kommazahlen (Gleitkommazahlen) wie 3.5 oder 12.0;
             │ in Typ-Hinweisen markiert `float | None` Zahl oder kein Wert.

  __main__   │ Pythons interner Name für die Datei, die wir gerade selbst über
             │ Play gestartet haben (im Gegensatz zu nur importierten Dateien).

Automatische Beispieltests (Doctests):
>>> berechne_flaeche_rechteck(4, 12)
48
>>> find_max([7, 2, 9, 4, 6])
9
>>> find_max([-11, -3, -8])
-3
>>> find_max([]) is None
True
"""


# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIEDERVERWENDBARE FUNKTIONEN STATT COPY-PASTE
# ──────────────────────────────────────────────────────────────────────────────
#  Wir starten mit drei kompakten Bausteinen, die uns die Grundformen von
#  Funktionen zeigen: mit Eingaben und Rückgabewert, ganz ohne Eingaben und
#  als noch leere Hülle für spätere Erweiterungen.
#  Wichtig: Eingebaute Namen wie `print` oder `len` überschreiben wir niemals!

def berechne_flaeche_rechteck(breite: float, hoehe: float) -> float:
    """Berechnet die Flaeche eines Rechtecks aus Breite und Hoehe."""
    # Einmal definiert, tausendfach nutzbar: Die Formel steht an genau einer Stelle.
    return breite * hoehe


def sag_hallo() -> None:
    """Einfache Funktion ohne Parameter – die runden Klammern () sind Pflicht."""
    # Diese Funktion erzeugt nur eine Konsolenausgabe und liefert kein Ergebnis
    # mit `return` zurück – deshalb steht in der Signatur `-> None`.
    print("Hallo aus der Funktion!")


def mache_nichts() -> None:
    """Leere Platzhalter-Funktion mit `pass` (gibt automatisch None zurueck)."""
    # Wenn wir die Struktur eines Programms skizzieren, hält `pass` den Block
    # syntaktisch gültig, bis wir die eigentliche Logik ergänzen.
    pass


# ──────────────────────────────────────────────────────────────────────────────
#  2 · PRAXISÜBUNG: DEN GRÖSSTEN WERT EINER LISTE SELBST FINDEN
# ──────────────────────────────────────────────────────────────────────────────
#  Jetzt bauen wir eine Funktion mit echter Logik: `find_max(numbers)` soll den
#  höchsten Wert einer Zahlenliste finden – ganz ohne die eingebaute Funktion
#  `max()`, damit wir den Ablauf Schritt für Schritt nachvollziehen können.
#
#  Unser Plan im Ablauf:
#
#    Liste leer? ──Ja──▶ Sofort `None` zurückgeben (kein Absturz bei numbers[0])
#         │
#       Nein
#         ▼
#    maximum = numbers[0], dann jedes weitere Element prüfen und ggf. ersetzen.

def find_max(numbers: list[float]) -> float | None:
    """Sucht per Schleife den groessten Wert in einer Liste (None wenn leer)."""
    # Zuerst sichern wir den Sonderfall ab: Eine leere Liste hat kein Maximum.
    if not numbers:
        return None

    # Wir starten mit dem ersten Element als vorläufigem Spitzenreiter und
    # vergleichen danach ab Index 1 jedes weitere Element mit `maximum`.
    maximum = numbers[0]
    for zahl in numbers[1:]:
        if zahl > maximum:
            maximum = zahl
    return maximum


# ──────────────────────────────────────────────────────────────────────────────
#  3 · ZUM ABSCHLUSS PROBIEREN WIR ALLE FUNKTIONEN LIVE AUS
# ──────────────────────────────────────────────────────────────────────────────
#  Erst durch den Aufruf mit runden Klammern `()` wird der Code in den
#  Funktionen tatsächlich ausgeführt.

if __name__ == "__main__":
    rechtecke = {
        "erstes Rechteck": (4, 12),
        "zweites Rechteck": (3, 8),
        "drittes Rechteck": (6, 5),
    }
    for name, (b, h) in rechtecke.items():
        print(f"Die Flaeche von {name} ist:", berechne_flaeche_rechteck(b, h))

    sag_hallo()
    print("Rueckgabe von mache_nichts():", mache_nichts())
    print("find_max([7, 2, 9, 4, 6]):", find_max([7, 2, 9, 4, 6]))
    print("find_max([]):", find_max([]))


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Definition vs. Aufruf:
#     Mit `def name(parameter):` definieren wir eine Funktion als wiederverwend-
#     baren Programmbaustein. Ausgeführt wird der Funktionsrumpf erst durch den
#     Aufruf mit runden Klammern `name(...)`.
#
#  2. Rückgabewert und `None`:
#     Fehlt eine `return`-Anweisung oder steht nur `pass` im Rumpf, gibt Python
#     automatisch `None` zurück. Leere Eingaben sollten gezielt abgefangen werden.
#
#  3. Namenskonvention und Schutz von Built-ins:
#     Funktionsnamen folgen `snake_case` und beschreiben die Aktion. Eingebaute
#     Funktionen wie `print`, `len` oder `max` dürfen niemals überschrieben werden.
#
# ══════════════════════════════════════════════════════════════════════════════
