"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 14 · PRAXIS AUFGABE 1
  Zustandsautomat für eine PIN-Zutrittskontrolle sauber in Python umsetzen
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Das UML-Zustandsdiagramm aus Szenario 1 direkt in eine PEP-8-konforme
     Python-Klasse übersetzen.
  2. Zustände als Konstanten pflegen, damit Tippfehler in Strings keine
     stillen Logikfehler verursachen.
  3. Verstehen, wie Sicherheitsregeln (3 Fehlversuche → Alarmsperre, nur
     Master-Code entsperrt) als klare Übergangsbedingungen programmiert werden.

AUFGABENSTELLUNG:
  Erstelle eine Klasse ``Zutrittskontrolle`` mit den drei Zuständen
  ``"GESPERRT_BEREIT"``, ``"FREIGEGEBEN"`` und ``"GESPERRT_ALARM"``.
  - ``pin_pruefen(eingabe: str) -> str`` prüft eine eingegebene PIN. Bei
    korrekter PIN wechselt das System auf ``"FREIGEGEBEN"`` und setzt die
    Fehlversuche auf 0. Nach 3 falschen Versuchen sperrt sich das System im
    Zustand ``"GESPERRT_ALARM"`` und blockiert alle weiteren PIN-Versuche.
  - ``tuer_schliessen() -> str`` führt aus ``"FREIGEGEBEN"`` zurück in
    ``"GESPERRT_BEREIT"`` (eine Alarmsperre darf dadurch nicht umgangen werden).
  - ``admin_entsperren(master_code: str) -> str`` setzt bei gültigem
    Master-Code Fehlversuche auf 0 und kehrt in ``"GESPERRT_BEREIT"`` zurück.

Stell dir vor, wir programmieren die Steuerung für eine gesicherte Bürotür.
Unser Zustandsdiagramm aus ``01_UML_Diagramme_Drei_Szenarien.md`` gibt uns
exakt vor, welche Übergänge erlaubt sind:

  ┌───────────────────┐   PIN korrekt   ┌───────────────┐
  │  GESPERRT_BEREIT  │ ──────────────▶ │  FREIGEGEBEN  │
  └─────────┬─────────┘ ◀────────────── └───────────────┘
            │            tuer_schliessen
            │ 3. Fehlversuch
            ▼
  ┌───────────────────┐   admin_entsperren(master_code)
  │  GESPERRT_ALARM   │ ───────────────────────────────▶ GESPERRT_BEREIT
  └───────────────────┘

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  Zustandsautomat │ Programmmodell mit einer festen Liste möglicher Zustände
                  │ und eindeutigen Regeln, welches Ereignis welchen Wechsel
                  │ auslöst.

  PEP 8           │ Offizieller Stil-Leitfaden für Python: Klassen in
                  │ CapWords (Zutrittskontrolle), Methoden in snake_case
                  │ (pin_pruefen) und Konstanten in GROSSBUCHSTABEN.

  Guard-Bedingung │ Eine Prüfbedingung am Zustandsübergang (z. B.
                  │ ``fehlversuche >= 3``), die entscheidet, ob gewechselt wird.

  Kapselung       │ Sensible Attribute wie ``_gueltige_pin`` und
                  │ ``_master_code`` beginnen mit einem Unterstrich, um sie
                  │ als intern zu kennzeichnen.

Automatische Beispieltests (Doctests):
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


# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR BAUEN DIE KLASSE UND LEGEN ALLE ZUSTÄNDE ALS KONSTANTEN FEST
# ──────────────────────────────────────────────────────────────────────────────
#  Statt die Zustandsnamen an vielen Stellen per Hand neu zu tippen, sammeln
#  wir sie als Klassenkonstanten ganz oben. Das verhindert Tippfehler und folgt
#  direkt den PEP-8-Namensregeln.

class Zutrittskontrolle:
    """Bildet eine PIN-Zutrittskontrolle mit 3-Versuche-Alarmsperre ab."""

    GESPERRT_BEREIT = "GESPERRT_BEREIT"
    FREIGEGEBEN = "FREIGEGEBEN"
    GESPERRT_ALARM = "GESPERRT_ALARM"
    MAX_FEHLVERSUCHE = 3

    # ──────────────────────────────────────────────────────────────────────────
    #  2 · KONSTRUKTOR: SYSTEMSTART IM SICHEREN AUSGANGSZUSTAND
    # ──────────────────────────────────────────────────────────────────────────
    #  Jede neue Instanz startet geschlossen und einsatzbereit (GESPERRT_BEREIT)
    #  mit genau 0 Fehlversuchen. Die geheimen Codes markieren wir per führendem
    #  Unterstrich als interne Attribute.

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

    # ──────────────────────────────────────────────────────────────────────────
    #  3 · EREIGNIS 1: PIN PRÜFEN UND FEHLVERSUCHE ZÄHLEN
    # ──────────────────────────────────────────────────────────────────────────
    #  Zuerst prüfen wir den aktuellen Zustand (Guard): Nur aus GESPERRT_BEREIT
    #  darf eine PIN verarbeitet werden. Im Alarmzustand hilft selbst die echte
    #  PIN nicht mehr weiter – genau wie im Zustandsdiagramm vorgesehen.

    def pin_pruefen(self, eingabe: str) -> str:
        """Prüft eine eingegebene PIN und führt den passenden Übergang aus."""
        if self.zustand != self.GESPERRT_BEREIT:
            return self.zustand

        if eingabe == self._gueltige_pin:
            # Korrekte PIN setzt den Zähler zurück und entriegelt die Tür
            self.fehlversuche = 0
            self.zustand = self.FREIGEGEBEN
        else:
            # Falsche PIN erhöht den Zähler; beim 3. Mal greift die Alarmsperre
            self.fehlversuche += 1
            if self.fehlversuche >= self.MAX_FEHLVERSUCHE:
                self.zustand = self.GESPERRT_ALARM

        return self.zustand

    # ──────────────────────────────────────────────────────────────────────────
    #  4 · EREIGNIS 2: TÜR SCHLIESSEN (NUR AUS FREIGEGEBEN)
    # ──────────────────────────────────────────────────────────────────────────
    #  Die Prüfung ``if self.zustand == self.FREIGEGEBEN`` stellt sicher, dass
    #  ein bloßes Schließen der Tür niemals einen aktiven Alarm löscht.

    def tuer_schliessen(self) -> str:
        """Verriegelt eine freigegebene Tür wieder zurück in die Bereitschaft."""
        if self.zustand == self.FREIGEGEBEN:
            self.zustand = self.GESPERRT_BEREIT
        return self.zustand

    # ──────────────────────────────────────────────────────────────────────────
    #  5 · EREIGNIS 3: ADMINISTRATOR-ENTSPERRUNG PER MASTER-CODE
    # ──────────────────────────────────────────────────────────────────────────
    #  Stimmt der Master-Code, werden Zähler und Alarmsperre sauber zurückgesetzt.

    def admin_entsperren(self, master_code: str) -> str:
        """Hebt eine Alarmsperre bei korrektem Master-Code wieder auf."""
        if master_code == self._master_code:
            self.fehlversuche = 0
            self.zustand = self.GESPERRT_BEREIT
        return self.zustand


# ──────────────────────────────────────────────────────────────────────────────
#  6 · LIVE-DURCHLAUF IM TERMINAL
# ──────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    kontrolle = Zutrittskontrolle()
    print("Startzustand:            ", kontrolle.zustand)
    print("Nach korrekter PIN:      ", kontrolle.pin_pruefen("4821"))
    print("Nach Tür schließen:      ", kontrolle.tuer_schliessen())
    for versuch in range(1, 4):
        ergebnis = kontrolle.pin_pruefen("9999")
        print(f"Fehlversuch {versuch}:           ", ergebnis)
    print("Nach Admin-Entsperrung:  ", kontrolle.admin_entsperren("ADMIN-999"))


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Zustandsdiagramm eins zu eins als Klasse:
#     Jeder stabile Zustand wird als Attributwert gespeichert, jedes Ereignis
#     entspricht einer Methode mit klarem Übergabeparameter und Rückgabewert.
#
#  2. Zustandsprüfung vor der Fachlogik (Guard-Bedingung):
#     Ein früher Ausstieg (``if self.zustand != self.GESPERRT_BEREIT``) hält
#     die Methode flach, lesbar und verhindert unerlaubte Übergänge.
#
#  3. PEP-8-Konventionen für Klassen:
#     Klassenname in CapWords (``Zutrittskontrolle``), Methoden und Attribute
#     in snake_case (``pin_pruefen``), feste Konstanten in GROSSBUCHSTABEN.
#
# ══════════════════════════════════════════════════════════════════════════════
