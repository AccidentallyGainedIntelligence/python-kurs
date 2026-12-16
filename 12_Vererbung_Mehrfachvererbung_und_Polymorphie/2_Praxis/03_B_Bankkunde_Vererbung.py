"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 12 · PRAXIS AUFGABE 3
  Bankkunden-Hierarchie: Kunde, Privatkunde und Geschäftskunde sauber trennen
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Gemeinsame Attribute (Kontonummer, Kontostand, Adresse, Telefonnummer)
     und Buchungslogik zentral in der Basisklasse Kunde bündeln.
  2. Spezifische Merkmale begründet auf Privatkunde (Anrede, Geburtsdatum)
     und Geschaeftskunde (Firmenart, Umsatzsteuer-ID) aufteilen.
  3. Kontobuchungen gegen ungültige Beträge und Überziehung absichern und
     __str__() per super().__str__() sauber erweitern.

In jeder Bank- oder CRM-Software stehen gemeinsame Daten oben in der
Basisklasse und kundentypspezifische Daten in den jeweiligen Unterklassen:

                      ┌───────────────────────────────────────┐
                      │         Kunde (Basisklasse)           │
                      │ kontonummer, kontostand, adresse, tel │
                      │ einzahlen(), auszahlen(), __str__()   │
                      └──────────────────┬────────────────────┘
                         ┌───────────────┴───────────────┐
                         v                               v
            ┌─────────────────────────┐     ┌────────────────────────────┐
            │      Privatkunde        │     │      Geschaeftskunde       │
            │ anrede, vorname,        │     │ firmenname, firmenart,     │
            │ nachname, geburtsdatum  │     │ ansprechpartner, ust_id    │
            └─────────────────────────┘     └────────────────────────────┘

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  Generalisierung│ Gemeinsame Daten (adresse, telefonnummer) wandern nach oben
                 │ in Kunde, damit nichts doppelt gepflegt werden muss.

  random.Random()│ Erzeugt einen lokalen Zufallsgenerator mit optionalem seed –
                 │ ideal für reproduzierbare 7-stellige Kontonummern im Test.

  super().__str__│ Ruft die Textdarstellung der Basisklasse auf, sodass die
                 │ Unterklasse nur ihren eigenen Vorspann ergänzen muss.

Automatische Beispieltests (Doctests):
>>> pk = Privatkunde("Herr", "Lukas", "Keller", "1992-08-19", "Lindenweg 14", "040-55120", kontostand=750.0, seed=31)
>>> len(str(pk.kontonummer))
7
>>> pk.einzahlen(220.0)
970.0
>>> pk.auszahlen(120.0)
850.0
>>> pk.kontostand_einsehen()
850.0
>>> gk = Geschaeftskunde("SuedTech", "UG", "Frau Richter", "DE987654321", "Industriestr. 22", "040-88300", kontostand=3500.0, seed=19)
>>> "SuedTech" in str(gk) and "DE987654321" in str(gk)
True
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR LADEN "random" UND BAUEN DIE BASISKLASSE "Kunde"
# ──────────────────────────────────────────────────────────────────────────────

import random


class Kunde:
    """Basisklasse für Bankkunden mit gemeinsamer Konto- und Kontaktverwaltung."""

    def __init__(
        self,
        adresse: str,
        telefonnummer: str,
        kontostand: float = 0.0,
        seed: int | None = None,
    ) -> None:
        zufall = random.Random(seed)
        self.kontonummer: int = zufall.randint(1_000_000, 9_999_999)
        self.kontostand: float = float(kontostand)
        self.adresse: str = adresse
        self.telefonnummer: str = telefonnummer

    def einzahlen(self, betrag: float) -> float:
        """Erhöht den Kontostand um einen positiven Einzahlungsbetrag."""
        if betrag <= 0:
            raise ValueError("Der Einzahlungsbetrag muss groesser als 0 sein.")
        self.kontostand += betrag
        return self.kontostand

    def auszahlen(self, betrag: float) -> float:
        """Zieht einen Betrag ab, sofern ausreichend Deckung vorhanden ist."""
        if betrag <= 0:
            raise ValueError("Der Auszahlungsbetrag muss groesser als 0 sein.")
        if betrag > self.kontostand:
            raise ValueError("Nicht genuegend Guthaben fuer diese Auszahlung.")
        self.kontostand -= betrag
        return self.kontostand

    def kontostand_einsehen(self) -> float:
        """Gibt den aktuellen Kontostand zurück."""
        return self.kontostand

    def __str__(self) -> str:
        return (
            f"Konto {self.kontonummer} | Stand: {self.kontostand:.2f} EUR | "
            f"Adresse: {self.adresse} | Tel: {self.telefonnummer}"
        )


# ──────────────────────────────────────────────────────────────────────────────
#  2 · UNTERKLASSEN: PRIVATKUNDE UND GESCHÄFTSKUNDE
# ──────────────────────────────────────────────────────────────────────────────

class Privatkunde(Kunde):
    """Spezialisierung für natürliche Personen (Anrede, Name, Geburtsdatum)."""

    def __init__(
        self,
        anrede: str,
        vorname: str,
        nachname: str,
        geburtsdatum: str,
        adresse: str,
        telefonnummer: str,
        kontostand: float = 0.0,
        seed: int | None = None,
    ) -> None:
        super().__init__(adresse, telefonnummer, kontostand=kontostand, seed=seed)
        self.anrede = anrede
        self.vorname = vorname
        self.nachname = nachname
        self.geburtsdatum = geburtsdatum

    def __str__(self) -> str:
        return (
            f"Privatkunde: {self.anrede} {self.vorname} {self.nachname} "
            f"(geb. {self.geburtsdatum}) | {super().__str__()}"
        )


class Geschaeftskunde(Kunde):
    """Spezialisierung für Unternehmen (Firmenname, Firmenart, USt-ID)."""

    def __init__(
        self,
        firmenname: str,
        firmenart: str,
        ansprechpartner: str,
        umsatzsteuer_id: str,
        adresse: str,
        telefonnummer: str,
        kontostand: float = 0.0,
        seed: int | None = None,
    ) -> None:
        super().__init__(adresse, telefonnummer, kontostand=kontostand, seed=seed)
        self.firmenname = firmenname
        self.firmenart = firmenart
        self.ansprechpartner = ansprechpartner
        self.umsatzsteuer_id = umsatzsteuer_id

    def __str__(self) -> str:
        return (
            f"Geschaeftskunde: {self.firmenname} {self.firmenart} "
            f"(Ansprechpartner: {self.ansprechpartner}, USt-ID: {self.umsatzsteuer_id}) | "
            f"{super().__str__()}"
        )


# ──────────────────────────────────────────────────────────────────────────────
#  3 · LIVE-BUCHUNG BEIDER KUNDENTYPEN IM TERMINAL
# ──────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    pk = Privatkunde("Herr", "Lukas", "Keller", "1992-08-19", "Lindenweg 14", "040-55120", kontostand=750.0)
    gk = Geschaeftskunde("SuedTech", "UG", "Frau Richter", "DE987654321", "Industriestr. 22", "040-88300", kontostand=3500.0)

    pk.einzahlen(220.0)
    gk.auszahlen(450.0)

    print(pk)
    print(gk)


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Begründete Attribut-Zuordnung:
#     Was für alle Unterklassen gilt (adresse, telefonnummer, kontostand),
#     gehört in die Basisklasse; fachlich exklusive Attribute (geburtsdatum
#     bzw. umsatzsteuer_id) gehören in die jeweilige Unterklasse.
#
#  2. Zentrale Geschäftsregeln:
#     Einzahlungs- und Auszahlungsprüfungen in Kunde schützen automatisch alle
#     abgeleiteten Kundentypen vor negativen Beträgen oder Überziehung.
#
# ══════════════════════════════════════════════════════════════════════════════
