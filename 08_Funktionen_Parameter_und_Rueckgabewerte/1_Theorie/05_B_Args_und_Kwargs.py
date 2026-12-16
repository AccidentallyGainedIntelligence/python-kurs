"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 08 · THEORIE 5
  Beliebig viele Argumente mit `*args` und `**kwargs` flexibel verarbeiten
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Verstehen, wie `*args` beliebig viele positionelle Argumente als Tuple
     einsammelt.
  2. Verstehen, wie `**kwargs` beliebig viele benannte Argumente (`key=wert`)
     als Dictionary sammelt.
  3. Beide Formen in einem praxisnahen Werkzeug kombinieren und dabei die
     Typ-Falle zwischen `bool` und `int` sauber abfangen.

Stell dir ein kleines Konsolen-Werkzeug vor, das beliebig viele Messwerte
aufaddiert und gleichzeitig optionale Schalter wie `upload=True` oder
`quality="high"` versteht – ohne dass wir vorher jede Anzahl festlegen müssen:

  Aufruf:  verarbeite(1, 2, 3, upload=True, quality="high")
                      └──┬──┘  └────────────┬─────────────┘
                         ▼                  ▼
           args = (1, 2, 3)       kwargs = {"upload": True, "quality": "high"}
           (Tuple)                (Dictionary)

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  *args      │ Der einzelne Stern `*` sammelt alle übrigen positionellen
             │ Argumente in einem Tuple; der Name `args` ist Konvention.

  **kwargs   │ Der Doppelstern `**` sammelt alle übrigen benannten Argumente
             │ ("keyword arguments") in einem Dictionary aus Schlüssel-Wert-Paaren.

  .items()   │ Eine Dictionary-Methode, die uns in einer Schleife gleichzeitig
             │ jeden Schlüssel und den zugehörigen Wert liefert.

  isinstance │ Eingebaute Prüffunktion (`isinstance(wert, int)`), die klärt,
             │ ob ein Objekt zu einem bestimmten Datentyp gehört.

  bool/int   │ In Python erbt `bool` (`True`/`False`) von `int` (`1`/`0`).
             │ Deshalb schließen wir `bool` beim Zählen echter Ganzzahlen aus.
"""


# ──────────────────────────────────────────────────────────────────────────────
#  1 · BELIEBIG VIELE POSITIONELLE ARGUMENTE MIT `*args`
# ──────────────────────────────────────────────────────────────────────────────
#  Wir starten schlank: `summiere_alle` akzeptiert 0, 2 oder 50 Zahlen.
#  Hinter den Kulissen stecken alle übergebenen Werte als Tuple in `args`,
#  sodass wir sie direkt an `sum(args)` weitergeben können.

def summiere_alle(*args: float) -> float:
    """Summiert beliebig viele übergebene Zahlen (als Tuple in `args`).

    >>> summiere_alle(1, 2, 3, 4, 5)
    15
    >>> summiere_alle()
    0
    """
    return sum(args)


# ──────────────────────────────────────────────────────────────────────────────
#  2 · KOMBINATION AUS `*args` UND `**kwargs` IN DER PRAXIS
# ──────────────────────────────────────────────────────────────────────────────
#  Jetzt kombinieren wir beide Welten. Wichtig für die Reihenfolge in der
#  Funktionssignatur: `*args` steht immer vor `**kwargs`.
#  Zuerst werten wir die benannten Schalter aus `kwargs` aus und sammeln passende
#  Statusmeldungen; danach summieren wir alle echten Ganzzahlen aus `args`.

def verarbeite(*args: object, **kwargs: object) -> tuple[int, list[str]]:
    """Praxisbeispiel: Verarbeitet optionale Schalter und ganzzahlige Werte.

    >>> verarbeite(1, 2, 3, upload=True, quality="high")
    (6, ['upload aktiviert', 'Qualität: high'])
    >>> verarbeite(exit=True)
    (0, ['Programm soll stoppen'])
    """
    meldungen: list[str] = []
    for schluessel, wert in kwargs.items():
        if schluessel == "exit" and wert:
            meldungen.append("Programm soll stoppen")
        elif schluessel == "upload" and wert:
            meldungen.append("upload aktiviert")
        elif schluessel == "quality" and wert in ("low", "medium", "high"):
            meldungen.append(f"Qualität: {wert}")

    # Nur echte Ganzzahlen summieren (bool ist in Python Unterklasse von int -> ausschließen!)
    summe = 0
    for eintrag in args:
        if isinstance(eintrag, int) and not isinstance(eintrag, bool):
            summe += eintrag
    return summe, meldungen


# ──────────────────────────────────────────────────────────────────────────────
#  3 · LIVE-TEST IM TERMINAL
# ──────────────────────────────────────────────────────────────────────────────
#  Wir testen sowohl die reine Summe über `*args` als auch die kombinierte
#  Auswertung mit drei aktivierten Schaltern in `**kwargs`.

if __name__ == "__main__":
    print("Summe:", summiere_alle(1, 2, 3, 4, 5))
    summe, hinweise = verarbeite(1, 2, 3, 4, 5, upload=True, quality="high", exit=True)
    print("Verarbeitet:", summe, "| Hinweise:", hinweise)


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. `*args` (Tuple) vs. `**kwargs` (Dictionary):
#     `*args` bündelt beliebig viele positionelle Argumente als Tuple.
#     `**kwargs` bündelt beliebig viele bezeichnete Argumente als Dictionary.
#
#  2. Entscheidend sind die Sterne, nicht die Namen:
#     Die Operatoren `*` und `**` bestimmen das Verhalten; `args` und `kwargs`
#     sind lediglich die etablierte Namenskonvention.
#
#  3. Feste Reihenfolge in der Funktionsdefinition:
#     Bei gemeinsamer Verwendung steht `*args` immer vor `**kwargs`
#     (`def f(pflicht, standard=0, *args, **kwargs):`).
#
# ══════════════════════════════════════════════════════════════════════════════
