"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 14 · THEORIE 1
  Warum PEP 8 unseren Python-Code für alle sofort lesbar macht
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Verstehen, was ein Style Guide ist und welche Grundregeln PEP 8 für
     Einrückung, Zeilenlänge, Leerzeilen und Leerzeichen vorgibt.
  2. Erkennen, wie wir lange Zeilen sauber in Klammern statt mit Backslash
     umbrechen und wie flake8 sowie autopep8 im Alltag helfen.
  3. Eine eigene kleine Prüffunktion schreiben, die Codezeilen automatisch
     auf Tabs, Überlänge und Leerzeichenfehler untersucht.

Stell dir vor, wir arbeiten zu viert an derselben Python-Software. Wenn jeder
anders einrückt, mal Tabs und mal Leerzeichen mischt oder Zeilen mit 160
Zeichen schreibt, kostet allein das Lesen der fremden Dateien wertvolle Zeit.

Genau dafür gibt es PEP 8 — alle wichtigen Format-Regeln auf einen Blick:

  ┌─────────────────────┬───────────────────────────────────────────────────┐
  │ Bereich             │ PEP-8-Regel im Alltag                             │
  ├─────────────────────┼───────────────────────────────────────────────────┤
  │ Einrückung          │ Immer genau 4 Leerzeichen, niemals Tabs           │
  │ Zeilenlänge         │ Maximal 79 Zeichen (Umbrüche in Klammern)         │
  │ Leerzeilen          │ 2 um Top-Level-Funktionen/-Klassen, 1 um Methoden │
  │ Leerzeichen         │ x = 1 und f(a, b), aber def f(x=1): ohne Abstand  │
  │ Automatik-Helfer    │ flake8 prüft (Linter), autopep8 formatiert        │
  └─────────────────────┴───────────────────────────────────────────────────┘

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  Style Guide│ Ein verbindliches Regelwerk für die äußere Form von Code,
             │ damit alle Dateien im Team wie aus einem Guss aussehen.

  PEP 8      │ Steht für "Python Enhancement Proposal 8" – der offizielle
             │ Stil-Leitfaden der Python-Erfinder für sauberen Python-Code.

  Einrückung │ Die Leerzeichen am Zeilenanfang (genau 4 Stück pro Ebene),
             │ mit denen Python zusammengehörige Codeblöcke erkennt.

  Tab        │ Das Tabulator-Zeichen ("\t"), das je nach Editor anders breit
             │ dargestellt wird und deshalb in Python-Code tabu ist.

  Top-Level  │ Funktionen oder Klassen auf der obersten Dateiebene (ohne
             │ Einrückung); davor und danach stehen jeweils 2 Leerzeilen.

  Linter     │ Ein Prüfprogramm wie "flake8", das unseren Code automatisch
             │ liest und Stilverstöße oder kleine Fehler sofort meldet.

  Formatter  │ Ein Werkzeug wie "autopep8", das fehlerhafte Abstände oder
             │ Zeilenumbrüche auf Knopfdruck automatisch geradebiegt.

  enumerate  │ Eingebaute Python-Funktion, die beim Durchlaufen einer Liste
             │ automatisch die Zeilennummer (z. B. ab 1) mitliefert.

  __main__   │ Pythons interner Name für die Datei, die wir gerade selbst
             │ gestartet haben (im Gegensatz zu nur importierten Modulen).

Automatische Beispieltests (Doctests):
>>> pruefe_pep8_zeilen(["def demo(x=1):", "    return x + 1"])["ist_sauber"]
True
>>> pruefe_pep8_zeilen(["\\treturn 1"])["tab_zeilen"]
[1]
>>> pruefe_pep8_zeilen(["x = " + "a" * 80])["zu_lang"]
[1]
>>> pruefe_pep8_zeilen(["ergebnis = f( 1 , 2)"])["leerzeichen_fehler"]
[1]
"""


# ────────────────────────────────────────────────────────────────────────────
#  1 · WIR BAUEN UNSEREN EIGENEN MINI-PEP-8-PRÜFER
# ────────────────────────────────────────────────────────────────────────────
#  Jetzt schauen wir gemeinsam, wie so ein Prüfer wie flake8 im Kern arbeitet.
#  Wir schreiben eine Funktion "pruefe_pep8_zeilen", die eine Liste einzelner
#  Codezeilen bekommt und drei klassische PEP-8-Verstöße direkt aufspürt.
#
#  Achte schon in der Kopfzeile auf zwei PEP-8-Details:
#  - Weil die Kopfzeile mit Typ-Notizen sonst lang würde, brechen wir sie
#    sauber zwischen den runden Klammern um.
#  - Beim Standardparameter "max_laenge: int = 79" setzen wir wegen der
#    Typannotation Leerzeichen um "=", ohne Typannotation schreibt PEP 8
#    dagegen eng zusammen: "def f(x=1):".

def pruefe_pep8_zeilen(
    zeilen: list[str],
    max_laenge: int = 79,
) -> dict[str, object]:
    """Prüft Codezeilen auf Tabs, Überlänge und typische Leerzeichenfehler."""

    # Wir legen zuerst drei leere Ergebnislisten an. In jede Liste tragen wir
    # später genau die Zeilennummern ein, in denen ein Verstoß auftritt.

    tab_zeilen: list[int] = []
    zu_lang: list[int] = []
    leerzeichen_fehler: list[int] = []

    # Jetzt gehen wir alle übergebenen Zeilen der Reihe nach durch.
    # Dank "enumerate(..., start=1)" zählt Python ab Zeile 1 mit – genau wie
    # die Zeilennummern am linken Rand unseres Editors.

    for zeilen_nr, zeile in enumerate(zeilen, start=1):

        # Prüfung 1 – Keine Tabs:
        # PEP 8 verlangt strikt 4 Leerzeichen pro Einrückungsebene. Finden wir
        # ein Tabulatorzeichen ("\t"), merken wir uns diese Zeilennummer.

        if "\t" in zeile:
            tab_zeilen.append(zeilen_nr)

        # Prüfung 2 – Maximale Zeilenlänge 79 Zeichen:
        # Kurze Zeilen passen nebeneinander in zwei Editor-Fenster und lassen
        # sich beim Code-Review angenehm ohne seitliches Scrollen lesen.

        if len(zeile) > max_laenge:
            zu_lang.append(zeilen_nr)

        # Prüfung 3 – Saubere Leerzeichen rund um Klammern und Kommas:
        # Richtig ist "f(a, b)" und "x = 1". Ein Leerzeichen direkt nach "("
        # oder direkt vor "," wirkt unruhig und verstößt gegen PEP 8.

        if "( " in zeile or " ," in zeile:
            leerzeichen_fehler.append(zeilen_nr)

    # Nur wenn alle drei Fehlerlisten leer sind, gilt der Code als sauber.
    # Wir packen alle Ergebnisse übersichtlich in ein Wörterbuch (dict).

    ist_sauber = not (tab_zeilen or zu_lang or leerzeichen_fehler)
    return {
        "ist_sauber": ist_sauber,
        "tab_zeilen": tab_zeilen,
        "zu_lang": zu_lang,
        "leerzeichen_fehler": leerzeichen_fehler,
    }


# ────────────────────────────────────────────────────────────────────────────
#  2 · LANGE RECHNUNGEN SAUBER IN KLAMMERN UMBRECHEN (OHNE BACKSLASH)
# ────────────────────────────────────────────────────────────────────────────
#  Beachte die zwei Leerzeilen über dieser Funktion: Zwischen zwei Funktionen
#  auf oberster Ebene (Top-Level) fordert PEP 8 immer genau zwei Leerzeilen,
#  innerhalb einer Klasse zwischen Methoden dagegen genau eine Leerzeile.
#
#  Wenn eine Formel zu lang für 79 Zeichen wird, vermeiden wir den unsicheren
#  Backslash "\" am Zeilenende. Stattdessen setzen wir runde Klammern und
#  platzieren die Rechenzeichen (+) übersichtlich vor dem neuen Wert:
#
#      (
#          q1
#          + q2
#          + q3
#          + q4
#      )

def berechne_jahres_summe(q1: int, q2: int, q3: int, q4: int) -> int:
    """Zeigt einen PEP-8-konformen Zeilenumbruch in Klammern vor Operatoren."""
    return (
        q1
        + q2
        + q3
        + q4
    )


# ────────────────────────────────────────────────────────────────────────────
#  3 · ZUM ABSCHLUSS PROBIEREN WIR ALLES LIVE IM TERMINAL AUS
# ────────────────────────────────────────────────────────────────────────────
#  Im Arbeitsalltag nutzen wir zusätzlich zwei fertige Terminal-Werkzeuge:
#  - "flake8 datei.py" meldet uns jede zu lange Zeile und falsche Abstände.
#  - "autopep8 --in-place datei.py" korrigiert Formatfehler automatisch.

if __name__ == "__main__":
    # Wir testen unseren Mini-Prüfer mit zwei sauberen und einer fehlerhaften
    # Beispielzeile (Zeile 3 enthält einen Tab und falsche Leerzeichen):
    beispiel_code = [
        "def gruss(name='Welt'):",
        "    return f'Hallo {name}'",
        "\tprint( 1 , 2)",
    ]
    print("PEP-8-Prüfung:", pruefe_pep8_zeilen(beispiel_code))
    print("Jahressumme:", berechne_jahres_summe(120, 150, 180, 210))


# ════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ════════════════════════════════════════════════════════════════════════════
#
#  1. Einheitliche Einrückung und Zeilenlänge (PEP 8):
#     Python-Code wird konsequent mit 4 Leerzeichen pro Ebene eingerückt
#     (keine Tabs). Zeilen bleiben bei maximal 79 Zeichen; lange Ausdrücke
#     werden in Klammern vor binären Operatoren umgebrochen (kein Backslash).
#
#  2. Struktur durch Leerzeilen:
#     Vor und nach Top-Level-Funktionen und -Klassen stehen jeweils 2
#     Leerzeilen, zwischen Methoden innerhalb einer Klasse jeweils 1 Leerzeile.
#
#  3. Leerzeichen-Disziplin:
#     Operatoren wie "x = 1" und Kommas wie "f(a, b)" erhalten klare Abstände;
#     direkt innerhalb von Klammern, vor Kommas und bei Standardparametern ohne
#     Typannotation ("def f(x=1):") stehen keine Leerzeichen.
#
#  4. Qualitätssicherung mit Werkzeugen:
#     Ein Linter wie flake8 prüft Stilregeln automatisiert; ein Auto-Formatter
#     wie autopep8 korrigiert Formatierungsabweichungen reproduzierbar.
#
# ════════════════════════════════════════════════════════════════════════════
