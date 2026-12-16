"""
Kapitel 08 – Zusatzaufgabe 3: Abstimmungsergebnis in Prozenten auswerten.

Aufgabenstellung:
Erstelle eine Funktion, die eine Liste aus abgegebenen Stimmen („Ja“, „Nein“,
„Enthaltung“) zählt, die prozentualen Anteile je Antwort berechnet, auf der
Konsole ausgibt und als Dictionary zurückliefert.

# Praxisbeispiel:
# Automatische Auswertung einer Umfrage oder Abstimmung in einem Team-Chat mit klarer
# Prozentanzeige je Option.
"""

STIMMEN_BEISPIEL = [
    "Ja", "Ja", "Nein", "Enthaltung", "Ja",
    "Nein", "Ja", "Enthaltung", "Ja", "Nein",
]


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


if __name__ == "__main__":
    werte_stimmen_aus(STIMMEN_BEISPIEL)
