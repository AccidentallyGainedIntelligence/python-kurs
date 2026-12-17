"""Kapitel 14 · Praxis Aufgabe 1 (A) – Zustandsautomat für eine PIN-Zutrittskontrolle.

Aufgabenstellung:
Setze das Zustandsdiagramm aus Szenario 1 als PEP-8-konforme Klasse
``Zutrittskontrolle`` um. Maximal 3 Fehlversuche lösen ``GESPERRT_ALARM`` aus;
nur ``admin_entsperren`` mit gültigem Master-Code hebt die Sperre wieder auf.

>>> tuer = Zutrittskontrolle(gueltige_pin="4821", master_code="ADMIN-999")
>>> tuer.zustand
'GESPERRT_BEREIT'
>>> tuer.pin_pruefen("1111")
'GESPERRT_BEREIT'
>>> tuer.pin_pruefen("4821")
'FREIGEGEBEN'
>>> tuer.fehlversuche
0
>>> tuer.tuer_schliessen()
'GESPERRT_BEREIT'
>>> [tuer.pin_pruefen("0000") for _ in range(3)]
['GESPERRT_BEREIT', 'GESPERRT_BEREIT', 'GESPERRT_ALARM']
>>> tuer.pin_pruefen("4821")
'GESPERRT_ALARM'
>>> tuer.admin_entsperren("FALSCH")
'GESPERRT_ALARM'
>>> tuer.admin_entsperren("ADMIN-999")
'GESPERRT_BEREIT'
"""


class Zutrittskontrolle:
    """Bildet eine PIN-Zutrittskontrolle mit 3-Versuche-Alarmsperre ab."""

    # Zustands-Konstanten in GROSSBUCHSTABEN (PEP 8)
    GESPERRT_BEREIT = "GESPERRT_BEREIT"
    FREIGEGEBEN = "FREIGEGEBEN"
    GESPERRT_ALARM = "GESPERRT_ALARM"
    MAX_FEHLVERSUCHE = 3

    def __init__(
        self,
        gueltige_pin: str = "4821",
        master_code: str = "ADMIN-999",
    ) -> None:
        """Initialisiert die Anlage im Zustand ``GESPERRT_BEREIT``."""
        self._gueltige_pin = gueltige_pin
        self._master_code = master_code
        self.zustand: str = self.GESPERRT_BEREIT
        self.fehlversuche: int = 0

    def pin_pruefen(self, eingabe: str) -> str:
        """Prüft eine eingegebene PIN und führt den passenden Übergang aus."""
        # Im Alarmzustand oder bei bereits offener Tür ändert eine PIN nichts
        if self.zustand != self.GESPERRT_BEREIT:
            return self.zustand

        if eingabe == self._gueltige_pin:
            self.fehlversuche = 0
            self.zustand = self.FREIGEGEBEN
        else:
            self.fehlversuche += 1
            if self.fehlversuche >= self.MAX_FEHLVERSUCHE:
                self.zustand = self.GESPERRT_ALARM
        return self.zustand

    def tuer_schliessen(self) -> str:
        """Verriegelt eine freigegebene Tür wieder zurück in die Bereitschaft."""
        if self.zustand == self.FREIGEGEBEN:
            self.zustand = self.GESPERRT_BEREIT
        return self.zustand

    def admin_entsperren(self, master_code: str) -> str:
        """Hebt eine Alarmsperre bei korrektem Master-Code wieder auf."""
        if master_code == self._master_code:
            self.fehlversuche = 0
            self.zustand = self.GESPERRT_BEREIT
        return self.zustand


if __name__ == "__main__":
    kontrolle = Zutrittskontrolle()
    print("Startzustand:            ", kontrolle.zustand)
    print("Nach korrekter PIN:      ", kontrolle.pin_pruefen("4821"))
    print("Nach Tür schließen:      ", kontrolle.tuer_schliessen())
    for versuch in range(1, 4):
        ergebnis = kontrolle.pin_pruefen("9999")
        print(f"Fehlversuch {versuch}:           ", ergebnis)
    print("Nach Admin-Entsperrung:  ", kontrolle.admin_entsperren("ADMIN-999"))
