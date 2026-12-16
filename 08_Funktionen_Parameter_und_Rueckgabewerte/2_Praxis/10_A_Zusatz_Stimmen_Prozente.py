"""Kapitel 08 – Zusatzaufgabe 3: Abstimmungsergebnis in Prozenten auswerten."""

STIMMEN_BEISPIEL = [
    "Ja", "Ja", "Nein", "Enthaltung", "Ja",
    "Nein", "Ja", "Enthaltung", "Ja", "Nein",
]


# 1. Stimmen je Option zählen, Prozentanteil runden, ausgeben und zurückgeben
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


# 2. Demo-Auswertung mit den Beispielstimmen
if __name__ == "__main__":
    werte_stimmen_aus(STIMMEN_BEISPIEL)
