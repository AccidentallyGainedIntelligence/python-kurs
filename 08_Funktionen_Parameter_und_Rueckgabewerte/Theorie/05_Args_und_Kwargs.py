"""
Kapitel 08 – Theorie 05: Variable Argumente mit `*args` und `**kwargs`.

Merksätze:
- `*args` sammelt beliebig viele positionelle Argumente als Tuple ein.
- `**kwargs` sammelt beliebig viele bezeichnete Argumente (Schlüssel=Wert) als Dictionary ein.
- Entscheidend sind die Sterne (`*` und `**`), die Namen `args` und `kwargs` sind Konvention.
- Wenn beide kombiniert werden, steht `*args` immer vor `**kwargs`.

# Praxisbeispiel:
# Ein flexibles Konsolen-Werkzeug, das beliebig viele Messwerte summiert (`*args`) und
# optionale Schalter wie `upload=True`, `quality="high"` oder `exit=True` (`**kwargs`)
# verarbeitet.
"""


def summiere_alle(*args: float) -> float:
    """Summiert beliebig viele übergebene Zahlen (als Tuple in `args`).

    >>> summiere_alle(1, 2, 3, 4, 5)
    15
    >>> summiere_alle()
    0
    """
    return sum(args)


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


if __name__ == "__main__":
    print("Summe:", summiere_alle(1, 2, 3, 4, 5))
    summe, hinweise = verarbeite(1, 2, 3, 4, 5, upload=True, quality="high", exit=True)
    print("Verarbeitet:", summe, "| Hinweise:", hinweise)
