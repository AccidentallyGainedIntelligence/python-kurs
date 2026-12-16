"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 08 · PRAXISAUFGABE 1
  Funktion `multipliziere` mit Standardwert, Ausgabe und Rückgabewert
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Eine Funktion mit Pflichtparameter (`zahl1`) und Default-Parameter
     (`zahl2 = 1`) definieren.
  2. Den Unterschied zwischen Konsolenausgabe (`print`) und Rückgabewert
     (`return`) direkt im Zusammenspiel erleben.
  3. Die Funktion sowohl mit zwei Werten als auch mit nur einem Wert testen.

Aufgabenstellung:
Implementiere eine Funktion `multipliziere`, die zwei Zahlen miteinander
malnimmt. Wird beim Aufruf nur eine Zahl übergeben, soll ein Standardwert von 1
für den zweiten Faktor greifen. Das Resultat wird sowohl auf der Konsole
ausgegeben als auch per `return` an die aufrufende Stelle zurückgeliefert.

Stell dir die Berechnung eines Stückpreises vor: Ohne Angabe einer Menge
rechnet die Funktion automatisch mit 1 Stück:

  multipliziere(4, 8)  ──▶  zahl1=4,  zahl2=8  ──▶  print(32) & return 32
  multipliziere(13)    ──▶  zahl1=13, zahl2=1  ──▶  print(13) & return 13

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  Default-   │ Ein Parameter mit vorgegebenem Standardwert (`zahl2: float = 1`),
  Parameter  │ der automatisch genutzt wird, wenn beim Aufruf nur ein Wert kommt.

  print()    │ Zeigt einen Wert sichtbar im Terminal an, liefert selbst aber
             │ keinen Rechenwert an den Aufrufer zurück.

  return     │ Gibt das berechnete Ergebnis an den Aufrufer zurück, sodass wir
             │ es in einer Variable (wie `wert1`) weiterverwenden können.
"""


# ──────────────────────────────────────────────────────────────────────────────
#  1 · DIE FUNKTION `multipliziere` IMPLEMENTIEREN
# ──────────────────────────────────────────────────────────────────────────────
#  Wir rechnen das Produkt in `ergebnis` aus, geben es wie gefordert sofort im
#  Terminal aus und liefern es anschließend per `return` zurück. Im Doctest
#  erscheint die Zahl daher zweimal: einmal vom `print` und einmal als Rückgabe.

def multipliziere(zahl1: float, zahl2: float = 1) -> float:
    """Multipliziert zwei Zahlen (Standard für `zahl2` ist 1), druckt und liefert das Ergebnis.

    >>> multipliziere(4, 8)
    32
    32
    >>> multipliziere(13)
    13
    13
    """
    ergebnis = zahl1 * zahl2
    print(ergebnis)
    return ergebnis


# ──────────────────────────────────────────────────────────────────────────────
#  2 · LIVE-TEST MIT ZWEI UND MIT EINEM ARGUMENT
# ──────────────────────────────────────────────────────────────────────────────
#  Hier prüfen wir, dass `wert1` und `wert2` die echten Rückgabewerte enthalten
#  und wir mit ihnen problemlos weiterarbeiten können.

if __name__ == "__main__":
    wert1 = multipliziere(4, 8)
    wert2 = multipliziere(13)
    print("Rückgabewerte:", wert1, wert2)


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. `print` ersetzt kein `return`:
#     `print()` schreibt nur auf die Standardausgabe. Nur `return` macht ein
#     Ergebnis für weitere Berechnungen im aufrufenden Code nutzbar.
#
#  2. Neutrales Element als Standardwert:
#     Für eine Multiplikation ist `1` das neutrale Element – mit `zahl2 = 1`
#     bleibt `zahl1` unverändert, wenn kein zweiter Faktor übergeben wird.
#
# ══════════════════════════════════════════════════════════════════════════════
