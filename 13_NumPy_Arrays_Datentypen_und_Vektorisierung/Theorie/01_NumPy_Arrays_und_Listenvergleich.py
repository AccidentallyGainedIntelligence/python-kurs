"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 13 · THEORIE 1
  Warum wir NumPy-Arrays statt normaler Python-Listen nutzen
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Verstehen, warum NumPy-Arrays bei vielen Zahlen deutlich schneller sind
     als normale Python-Listen.
  2. Die vier wichtigsten Bauweisen kennenlernen: 1D-Reihe, 2D-Tabelle,
     3D-Stapel und automatische Zahlenreihen mit np.arange() / np.linspace().
  3. Form (.shape) und Dimensionen (.ndim) sicher auslesen können.

Stell dir vor, wir werten in einer Firma tausende Tagesumsätze oder Messwerte
aus. Dafür brauchen wir eine saubere, schnelle Ablage im Arbeitsspeicher.

Genau hier liegt der Unterschied — auf einen Blick:

  Normale Python-Liste (gemischt, einzeln verstreut):
  ┌──────┐    ┌─────────┐    ┌──────┐
  │  10  │    │ "Hallo" │    │  3.5 │    Jedes Feld braucht Extra-Infos.
  └──────┘    └─────────┘    └──────┘    Bei 1 Mio. Zahlen wird das träge.

  NumPy-Array (einheitlicher Typ, eng aneinander):
  ┌────┬────┬────┬────┬────┬────┐
  │ 10 │ 20 │ 30 │ 40 │ 50 │ 60 │        Alle Zahlen liegen dicht am Stück.
  └────┴────┴────┴────┴────┴────┘        Rechnen geht 10- bis 100-mal schneller!

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  NumPy      │ Steht für "Numerical Python" und ist die Standard-Bibliothek,
             │ mit der Python große Zahlen-Tabellen blitzschnell verarbeitet.

  np         │ Der weltweit übliche Kurzname beim Import ("import numpy as np"),
             │ damit wir später kurz np.array() statt numpy.array() tippen.

  ndarray    │ Steht für "N-dimensional Array" – der eigentliche Datentyp einer
             │ NumPy-Tabelle, egal ob flache Reihe, Tabelle oder 3D-Stapel.

  1D/2D/3D   │ Beschreibt die Form der Daten: 1D ist eine einfache Reihe, 2D
             │ eine klassische Tabelle (Zeilen & Spalten), 3D mehrere Tabellen.

  def        │ Englisches Schlüsselwort für "define": Damit bauen wir uns eine
             │ eigene, wiederverwendbare Funktion mit einem klaren Namen.

  dict / str │ "dict" ist ein Wörterbuch aus Name-Wert-Paaren (wie ein Register),
             │ "str" (String) steht für normalen Text in Anführungszeichen.

  object     │ Der allgemeinste Typ in Python – in einer Typ-Notiz bedeutet er
             │ schlicht: An dieser Stelle dürfen unterschiedliche Werte stehen.

  .shape     │ Eine Eigenschaft (Attribut), die uns sofort verrät, wie viele
             │ Zeilen und Spalten unsere Tabelle hat – zum Beispiel (2, 3).

  .ndim      │ Steht für "Number of Dimensions" und zählt einfach durch, wie
             │ viele Richtungen (Achsen) unser Array besitzt (1, 2 oder 3).

  .tolist()  │ Eine eingebaute Methode, die ein NumPy-Array bei Bedarf wieder
             │ sauber in eine ganz normale Python-Liste zurückverwandelt.

  __main__   │ Pythons interner Name für die Datei, die wir gerade selbst über
             │ Play gestartet haben (im Gegensatz zu nur importierten Dateien).

Automatische Beispieltests (Doctests):
>>> erstelle_basis_arrays()["nullen_shape"]
(2, 3)
>>> erstelle_basis_arrays()["bereich"]
[0, 2, 4, 6, 8]
>>> erstelle_basis_arrays()["dimensionen"]
{'1d': 1, '2d': 2, '3d': 3}
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR STARTEN UND HOLEN UNS NUMPY INS PROGRAMM
# ──────────────────────────────────────────────────────────────────────────────
#  Damit haben wir alle wichtigen Begriffe geklärt — legen wir direkt los.
#  Als Allererstes holen wir uns die Bibliothek NumPy in unser Programm.
#  Mit "as np" geben wir ihr den kurzen Spitznamen "np", damit wir später
#  bei jedem Befehl bequem schreiben können, ohne immer "numpy" auszuschreiben.

import numpy as np


# ──────────────────────────────────────────────────────────────────────────────
#  2 · JETZT BAUEN WIR UNSERE ERSTEN VIER ARRAYS
# ──────────────────────────────────────────────────────────────────────────────
#  Nun, da NumPy bereitsteht, legen wir eine kleine Funktion an, in der wir
#  die vier wichtigsten Bauweisen Schritt für Schritt gemeinsam ausprobieren.
#  Die kleine Ergänzung "-> dict[str, object]" in der Kopfzeile ist lediglich
#  eine freundliche Orientierung für uns Menschen: Sie verrät schon vorab, dass
#  unsere Funktion am Ende ein Wörterbuch mit klaren Text-Namen zurückgibt.

def erstelle_basis_arrays() -> dict[str, object]:
    """Erstellt vier typische Basis-Arrays und gibt ihre Eckdaten zurück."""

    # Wir beginnen ganz entspannt mit einer einzelnen, flachen Zahlenreihe.
    # Genau so speichern wir im Arbeitsalltag zum Beispiel die Tagesumsätze
    # von drei Tagen oder eine einzelne Spalte aus einer Excel-Tabelle:
    #
    #     ┌────┬────┬────┐
    #     │ 10 │ 20 │ 30 │    1 Richtung = 1D
    #     └────┴────┴────┘

    arr_1d = np.array([10, 20, 30])


    # Von der einfachen Reihe gehen wir jetzt eine Stufe weiter und bauen
    # eine richtige 2D-Tabelle voller Nullen. Die Angabe (2, 3) bedeutet
    # schlicht 2 Zeilen und 3 Spalten — ideal als leere Start-Vorlage,
    # bevor wir später echte Mess- oder Auswertungsdaten hineinschreiben:
    #
    #     ┌─────┬─────┬─────┐
    #     │ 0.0 │ 0.0 │ 0.0 │   Zeile 0
    #     ├─────┼─────┼─────┤
    #     │ 0.0 │ 0.0 │ 0.0 │   Zeile 1
    #     └─────┴─────┴─────┘   Zeilen + Spalten = 2D

    arr_2d = np.zeros((2, 3))


    # Und was, wenn wir gleich mehrere solcher Tabellen übereinander stapeln
    # möchten? Genau dafür gibt es 3D-Arrays. Mit (2, 2, 2) erzeugen wir zwei
    # kleine 2x2-Tabellen voller Einsen — so wie man etwa dieselbe Tabelle für
    # mehrere Tage oder die drei Farbkanäle eines Bildes gemeinsam ablegt:
    #
    #     Schicht 0          Schicht 1
    #     ┌─────┬─────┐      ┌─────┬─────┐
    #     │ 1.0 │ 1.0 │      │ 1.0 │ 1.0 │
    #     ├─────┼─────┤      ├─────┼─────┤
    #     │ 1.0 │ 1.0 │      │ 1.0 │ 1.0 │
    #     └─────┴─────┘      └─────┴─────┘

    arr_3d = np.ones((2, 2, 2))


    # Oft wollen wir Zahlen gar nicht mühsam von Hand eintippen, sondern sie
    # automatisch in festen Schritten erzeugen lassen. Mit np.arange(0, 10, 2)
    # starten wir bei 0, gehen in 2er-Schritten weiter und stoppen kurz vor 10:
    #
    #     0 ──(+2)── 2 ──(+2)── 4 ──(+2)── 6 ──(+2)── 8   (vor 10 ist Schluss)

    bereich = np.arange(0, 10, 2)


    # Damit haben wir alle vier Arrays fertig gebaut. Zum Schluss bündeln wir
    # die spannendsten Eckdaten ordentlich in einem Wörterbuch und geben es
    # mit "return" zurück, damit wir das Ergebnis gleich prüfen können.

    return {
        "nullen_shape": arr_2d.shape,       # Unsere Tabellenform: (2 Zeilen, 3 Spalten)
        "bereich": bereich.tolist(),        # Zurück als normale Python-Liste
        "dimensionen": {                    # Wie viele Richtungen hat jedes Array?
            "1d": arr_1d.ndim,
            "2d": arr_2d.ndim,
            "3d": arr_3d.ndim,
        },
    }


# ──────────────────────────────────────────────────────────────────────────────
#  3 · ZUM ABSCHLUSS PROBIEREN WIR ALLES LIVE IM TERMINAL AUS
# ──────────────────────────────────────────────────────────────────────────────
#  Die folgende Schutzzeile sorgt dafür, dass unser kleiner Testlauf nur dann
#  startet, wenn wir diese Datei wirklich selbst über Play ausführen.

if __name__ == "__main__":
    # Zuerst rufen wir unsere Funktion auf und lassen uns das Ergebnis zeigen:
    print("Basis-Arrays:", erstelle_basis_arrays())

    # Und als kleine Zugabe schauen wir uns noch np.linspace(0, 1, 5) an.
    # Damit teilen wir die Strecke von 0 bis einschließlich 1 in genau fünf
    # gleichmäßige Punkte auf — sehr praktisch für Skalen in Diagrammen:
    #
    #     │────────│────────│────────│────────│
    #    0.0     0.25      0.5     0.75      1.0

    print("np.linspace(0, 1, 5):", np.linspace(0, 1, 5))


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Python-Liste vs. NumPy-Array (ndarray):
#     Eine Python-Liste ist heterogen (verschiedene Datentypen mischbar) und
#     speichert Referenzen auf einzelne Objekte. Ein NumPy-Array ist homogen
#     (ein einheitlicher Datentyp) und liegt zusammenhängend im Arbeitsspeicher.
#
#  2. Typische Erzeugungsfunktionen:
#     np.array() wandelt vorhandene Daten um; np.zeros() und np.ones() erzeugen
#     vorbelegte Arrays in der gewünschten Form (Shape); np.arange(start, stop,
#     step) arbeitet mit fester Schrittweite (stop exklusiv), während
#     np.linspace(start, stop, anzahl) eine feste Punktzahl inklusive Ende erzeugt.
#
#  3. Rückwandlung und Strukturprüfung:
#     Mit .shape prüfen wir die Größe pro Achse als Tupel, mit .ndim die Anzahl
#     der Dimensionen und mit .tolist() konvertieren wir zurück in eine Liste.
#
# ══════════════════════════════════════════════════════════════════════════════
