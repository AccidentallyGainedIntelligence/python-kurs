"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 08 · ZUSATZAUFGABE 3
  Abstimmungsergebnis zählen und in Prozenten auswerten
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Mit `.count(option)` die Anzahl jeder Antwort in einer Stimmenliste
     bestimmen.
  2. Den prozentualen Anteil sauber auf eine Nachkommastelle runden und
     formatiert ausgeben.
  3. Den Randfall einer leeren Stimmenliste (`gesamt == 0`) ohne Absturz lösen.

Aufgabenstellung:
Erstelle eine Funktion, die eine Liste aus abgegebenen Stimmen („Ja“, „Nein“,
„Enthaltung“) zählt, die prozentualen Anteile je Antwort berechnet, auf der
Konsole ausgibt und als Dictionary zurückliefert.

So wird aus einer rohen Liste von 10 Team-Stimmen eine klare Prozentübersicht:

  10 Stimmen ──▶ ┌────────────┬────────┬────────┐
                 │ Ja         │  5/10  │ 50.0 % │
                 │ Nein       │  3/10  │ 30.0 % │
                 │ Enthaltung │  2/10  │ 20.0 % │
                 └────────────┴────────┴────────┘

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  .count()   │ Listenmethode, die zählt, wie oft ein gesuchter Wert (z. B.
             │ `"Ja"`) exakt in der Liste vorkommt.

  round(x,1) │ Rundet eine Kommazahl auf eine Nachkommastelle für eine saubere
             │ Prozentanzeige ohne lange Nachkomma-Ketten.

  f-String   │ Formatierter Text mit `f"..."`, in dem Variablen wie `{prozent}`
             │ direkt an der passenden Stelle eingesetzt werden.
"""

STIMMEN_BEISPIEL = [
    "Ja", "Ja", "Nein", "Enthaltung", "Ja",
    "Nein", "Ja", "Enthaltung", "Ja", "Nein",
]


# ──────────────────────────────────────────────────────────────────────────────
#  1 · STIMMEN ZÄHLEN, PROZENTE BERECHNEN UND FORMATIERT AUSGEBEN
# ──────────────────────────────────────────────────────────────────────────────
#  Vor der Division prüfen wir `gesamt == 0`, damit eine Abstimmung ohne Stimmen
#  sauber `0.0 %` für alle drei Optionen liefert statt abzustürzen.

def werte_stimmen_aus(stimmen: list[str]) -> dict[str, float]:
    """Berechnet die Prozentanteile für Ja, Nein und Enthaltung, druckt und liefert sie.

    >>> werte_stimmen_aus(STIMMEN_BEISPIEL)
    Ja: 50.0 % (5 von 10)
    Nein: 30.0 % (3 von 10)
    Enthaltung: 20.0 % (2 von 10)
    {'Ja': 50.0, 'Nein': 30.0, 'Enthaltung': 20.0}
    """
    gesamt = len(stimmen)
    if gesamt == 0:
        return {"Ja": 0.0, "Nein": 0.0, "Enthaltung": 0.0}

    ergebnis: dict[str, float] = {}
    for option in ("Ja", "Nein", "Enthaltung"):
        anzahl = stimmen.count(option)
        prozent = round((anzahl / gesamt) * 100, 1)
        ergebnis[option] = prozent
        print(f"{option}: {prozent} % ({anzahl} von {gesamt})")
    return ergebnis


# ──────────────────────────────────────────────────────────────────────────────
#  2 · LIVE-TEST IM TERMINAL
# ──────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    werte_stimmen_aus(STIMMEN_BEISPIEL)


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Feste Reihenfolge durch ein Tuple von Optionen:
#     Die Schleife über `("Ja", "Nein", "Enthaltung")` garantiert eine stabile
#     Ausgabereihenfolge und erfasst auch Optionen mit 0 Stimmen.
#
#  2. Schutz vor Division durch Null:
#     Eine leere Eingabeliste (`len(stimmen) == 0`) wird vor der Prozentformel
#     abgefangen und liefert ein gültiges Dictionary mit `0.0`-Werten.
#
# ══════════════════════════════════════════════════════════════════════════════
