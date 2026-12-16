"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 03 · ÜBUNG 0
  Schreibtischtest (Projektkalkulation) und Fehleranalyse einer Summenfunktion
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Jeden Rechenschritt einer Projektkalkulation samt Datentypwechsel
     (int -> float) exakt per Schreibtischtest nachvollziehen.
  2. Verstehen, wie type(wert).__name__ den Typnamen als sauberen Text liefert.
  3. Eine korrigierte Summenfunktion mit for-Schleife und += sicher anwenden.

Stell dir vor, wir prüfen eine Projekt-Abrechnung von Hand im Schreibtischtest
und vergleichen unsere Handrechnung anschließend mit dem echten Python-Lauf:

  Schritt            │ Rechnung                   │ Ergebnis │ Datentyp
  ───────────────────┼────────────────────────────┼──────────┼──────────
  zwischensumme      │ 150 + 6 * 50               │ 450      │ int
  rabatt_betrag      │ 450 * 20 / 100             │ 90.0     │ float (/)
  endpreis           │ 450 - 90.0                 │ 360.0    │ float
  anteil_pro_person  │ 360.0 // 4                 │ 90.0     │ float (!)
  rest_euro          │ 360.0 % 4                  │ 0.0      │ float (!)

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  Schreib-   │ Das schrittweise Nachvollziehen eines Programms mit Papier und
  tischtest  │ Tabelle (Trace), um Werte, Typen und Logikfehler zu erkennen.

  .__name__  │ Attribut eines Typ-Objekts: Statt "<class 'float'>" liefert
             │ type(wert).__name__ einfach den kurzen Text "float".

  def /      │ Mit def definieren wir eine Funktion mit Übergabeparameter;
  return     │ return liefert das berechnete Endergebnis an den Aufrufer zurück.

  list       │ Geordnete Sammlung mehrerer Werte in eckigen Klammern [...],
             │ hier eine Liste einzelner Rechnungspositionen.
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR PRÜFEN DIE PROJEKTKALKULATION SAMT TYPWECHSEL
# ──────────────────────────────────────────────────────────────────────────────
#  Achte auf den Wendepunkt bei rabatt_betrag: Sobald die Division / ins Spiel
#  kommt, entsteht ein float — und selbst // und % liefern danach float, weil
#  endpreis bereits vom Typ float ist!

grundpreis = 150
anzahl_stunden = 6
rabatt_prozent = 20
teamgroesse = 4

zwischensumme = grundpreis + anzahl_stunden * 50
rabatt_betrag = zwischensumme * rabatt_prozent / 100
endpreis = zwischensumme - rabatt_betrag
anteil_pro_person = endpreis // teamgroesse
rest_euro = endpreis % teamgroesse

print("Zwischensumme:", zwischensumme, f"({type(zwischensumme).__name__})")
print("Rabattbetrag:", rabatt_betrag, f"({type(rabatt_betrag).__name__})")
print("Endpreis:", endpreis, f"({type(endpreis).__name__})")
print("Anteil pro Person:", anteil_pro_person, f"({type(anteil_pro_person).__name__})")
print("Restbetrag:", rest_euro, f"({type(rest_euro).__name__})")


# ──────────────────────────────────────────────────────────────────────────────
#  2 · WIR SUMMIEREN RECHNUNGSPOSITIONEN IN EINER FUNKTION
# ──────────────────────────────────────────────────────────────────────────────
#  Der klassische Logikfehler wäre gesamtbetrag *= betrag (mit Startwert 0
#  bliebe das Ergebnis immer 0). Korrekt addieren wir jeden Posten mit += auf
#  den Startwert 0 und geben das Ergebnis mit return zurück.

def berechne_gesamtbetrag(einzelbetraege):
    gesamtbetrag = 0
    for betrag in einzelbetraege:
        gesamtbetrag += betrag
    return gesamtbetrag


positionen = [35.00, 95.50, 49.50]
print("\nKorrigierter Gesamtbetrag:", berechne_gesamtbetrag(positionen))


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Datentyp-Vererbung bei // und %:
#     Wenn mindestens ein Operand von // oder % vom Typ float ist (z. B.
#     360.0 // 4), ist auch das Ergebnis ein float (90.0), nicht int.
#
#  2. Typischer Schreibtischtest-Fehler (Akkumulator):
#     Beim Aufsummieren in einer Schleife beginnt der Akkumulator bei 0 und
#     nutzt +=; bei Produkten beginnt er bei 1 und nutzt *=.
#
#  3. Rückgabewert einer Funktion:
#     Ohne return gibt eine Funktion automatisch None zurück; erst return
#     übergibt das berechnete Ergebnis zur Weiterverarbeitung an den Aufrufer.
#
# ══════════════════════════════════════════════════════════════════════════════
