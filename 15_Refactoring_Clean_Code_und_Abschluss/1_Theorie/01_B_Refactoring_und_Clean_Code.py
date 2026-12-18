"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 15 · THEORIE 1
  Refactoring: Bestehenden Code verbessern, ohne Verhalten zu brechen
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Verstehen, was Refactoring bedeutet und warum Tests dabei das Sicherheits-
     netz bilden.
  2. Die vier wichtigsten Refactoring-Schritte kennenlernen: PEP-8-Format,
     Funktionsaufteilung, Parameter statt fester Pfade und saubere Struktur.
  3. Den Kontextmanager with open(...) als sicheres Vorher-Nachher-Beispiel
     anwenden.

Stell dir vor, dein Programm laeuft schon seit Wochen stabil, aber jedes neue
Feature fuehlt sich muehsam an, weil Namen kryptisch und Funktionen viel zu
lang sind. Genau hier setzt Refactoring an: Wir raeumen die innere Struktur
auf, waehrend das sichtbare Ergebnis nach aussen exakt gleich bleibt.

  Vorher (fragil & unuebersichtlich):      Nachher (klar & wartbar):
  ┌──────────────────────────────┐         ┌──────────────────────────────┐
  │ f = open("daten.txt", "w")   │         │ with ziel.open("w") as f:    │
  │ f.write(text)                │   ==>   │     f.write(text)            │
  │ f.close()  # oft vergessen!  │         │ # schliesst automatisch!     │
  └──────────────────────────────┘         └──────────────────────────────┘

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verstaendlich, damit kein Begriff fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  Refactoring  │ Gezieltes Umbauen von bestehendem Quellcode fuer bessere
               │ Lesbarkeit und Wartbarkeit bei exakt gleicher Funktion.

  flake8       │ Ein Linter (Pruefwerkzeug), der Stilfehler, ueberlange Zeilen
               │ und ungenutzte Variablen automatisch im Editor meldet.

  autopep8     │ Ein Auto-Formatter, der Einrueckungen, Leerzeichen und Zeilen-
               │ laengen automatisch an den PEP-8-Standard anpasst.

  with open()  │ Ein Kontextmanager fuer Dateien: Python schliesst die Datei am
               │ Blockende automatisch, selbst wenn dazwischen ein Fehler tritt.

  Konstante    │ Ein fester Wert in GROSSBUCHSTABEN ganz oben im Modul, damit
               │ man ihn zentral pflegt statt ihn ueberall zu wiederholen.

Automatische Beispieltests (Doctests):
>>> berechne_brutto_umsatz(4, 25.0)
119.0
>>> durchschnitt_positiver_werte([12.5, -4.0, 7.5, 0.0, 20.0])
13.33
>>> schreibe_und_lies_bericht("Zeile 1\\nZeile 2")
['Zeile 1', 'Zeile 2']
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · IMPORTS UND KONSTANTEN SAUBER GANZ OBEN
# ──────────────────────────────────────────────────────────────────────────────
#  Wir trennen Standardbibliothek-Imports klar von unseren Konstanten.
#  Der Mehrwertsteuersatz liegt an genau einer zentralen Stelle.

from pathlib import Path
import tempfile

MWST_SATZ = 0.19


# ──────────────────────────────────────────────────────────────────────────────
#  2 · KLEINE, KLAR BENANNTE FUNKTIONEN STATT MONOLITHEN
# ──────────────────────────────────────────────────────────────────────────────
#  Jede Funktion uebernimmt genau eine Aufgabe, traegt Typannotationen und
#  laesst sich einzeln per Doctest pruefen.

def berechne_brutto_umsatz(anzahl: int, stueckpreis: float) -> float:
    """Berechnet den Bruttoumsatz inklusive 19 Prozent Mehrwertsteuer."""
    netto = anzahl * stueckpreis
    return round(netto * (1.0 + MWST_SATZ), 2)


def durchschnitt_positiver_werte(preise: list[float]) -> float:
    """KISS-Beispiel: Mittelwert aller positiven Preise (0.0 wenn leer)."""
    positive = [p for p in preise if p > 0]
    if not positive:
        return 0.0
    return round(sum(positive) / len(positive), 2)


# ──────────────────────────────────────────────────────────────────────────────
#  3 · VORHER/NACHHER: SICHERER DATEIZUGRIFF MIT WITH OPEN(...)
# ──────────────────────────────────────────────────────────────────────────────
#  Statt open() und manuallem close() nutzen wir den Kontextmanager with.
#  So bleibt keine offene Datei liegen, selbst wenn beim Schreiben etwas
#  schiefgeht.

def schreibe_und_lies_bericht(inhalt: str) -> list[str]:
    """Zeigt Refactoring auf with open(...) fuer sicheres Dateischliessen."""
    with tempfile.TemporaryDirectory() as tmp_ordner:
        ziel = Path(tmp_ordner) / "bericht.txt"
        with ziel.open("w", encoding="utf-8") as datei:
            datei.write(inhalt)
        with ziel.open("r", encoding="utf-8") as datei:
            return datei.read().splitlines()


if __name__ == "__main__":
    print("Brutto (4 x 25 EUR):", berechne_brutto_umsatz(4, 25.0))
    print("Schnitt positiv:", durchschnitt_positiver_werte([12.5, -4.0, 7.5]))
    print("Berichtzeilen:", schreibe_und_lies_bericht("Start\nFertig"))

# ══════════════════════════════════════════════════════════════════════════════
#  MERKSAETZE ZUM MITNEHMEN
# ══════════════════════════════════════════════════════════════════════════════
#  1. Refactoring verbessert die Struktur, aendert aber niemals das Verhalten.
#  2. flake8 findet Stilprobleme, autopep8 formatiert automatisch nach PEP 8.
#  3. Dateien immer mit with open(..., encoding="utf-8") sicher verwalten.
#  4. Kleine Funktionen mit if __name__ == "__main__": machen Code testbar.
