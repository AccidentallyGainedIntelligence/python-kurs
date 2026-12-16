"""Kapitel 12 – Aufgabe 3: Bankkunde, Privatkunde und Geschaeftskunde.

Aufgabenstellung:
Entwerfen Sie eine Basisklasse ``Kunde`` fuer Bankkunden mit einer zufaelligen
siebenstelligen Kontonummer, einem Kontostand sowie den Methoden
``einzahlen()``, ``auszahlen()``, ``kontostand_einsehen()`` und ``__str__()``.
Leiten Sie daraus die Unterklassen ``Privatkunde`` (Vorname, Nachname) und
``Geschaeftskunde`` (Firmenname, Ansprechpartner) ab. Ordnen Sie die
zusaetzlichen Attribute Adresse, Geburtsdatum, Telefonnummer, Anrede,
Umsatzsteuer-ID und Firmenart begründet den passenden Klassen zu.

Dokumentation der Attribut-Zuordnung (Generalisierung vs. Spezialisierung):
1. Basisklasse ``Kunde``: ``adresse`` und ``telefonnummer`` — weil sowohl
   Privat- als auch Geschaeftskunden eine postalische Anschrift und eine
   Erreichbarkeitsnummer benoetigen (vermeidet doppelten Code).
2. Unterklasse ``Privatkunde``: ``anrede`` und ``geburtsdatum`` — gelten nur
   fuer natuerliche Personen (z. B. Alterspruefung / persoenliche Ansprache).
3. Unterklasse ``Geschaeftskunde``: ``umsatzsteuer_id`` und ``firmenart`` —
   gelten ausschliesslich fuer Unternehmen (z. B. GmbH, UG, AG) und deren
   steuerliche Abrechnung.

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

# =============================================================================
# KERNTHEMA: GENERALISIERUNG VS. SPEZIALISIERUNG, VALIDIERUNG UND __str__()
# -----------------------------------------------------------------------------
# Praxisbezug:
# In Banksoftware, ERP- (Warenwirtschaft) und CRM-Systemen (Kundenverwaltung)
# existieren immer gemeinsame Stammdaten und Kernprozesse (Konto, Einzahlung,
# Auszahlung, Adresse) sowie kundentypspezifische Daten (Geburtsdatum für
# Privatpersonen, Umsatzsteuer-ID für Unternehmen). Durch Vererbung bleibt die
# Buchungslogik an einer einzigen zentralen Stelle wartbar.
# =============================================================================

# Standardbibliothek-Modul für Zufallszahlen (wird für die 7-stellige Kontonummer genutzt).
import random


# Basisklasse (Oberklasse) — Ergebnis der Generalisierung:
# Enthält alle Attribute und Methoden, die für JEDEN Bankkunden gelten.
class Kunde:
    """Basisklasse fuer Bankkunden mit gemeinsamer Konto- und Kontaktverwaltung."""

    # Konstruktor (__init__):
    # Übergabeparameter:
    # - adresse, telefonnummer: Pflichtdaten für Kontakt und Postanschrift.
    # - kontostand: float = 0.0 -> Fließkommazahl (Euro-Betrag), Standardwert 0.0.
    # - seed: int | None = None -> optionaler Startwert für den Zufallsgenerator.
    #   (int | None bedeutet: entweder eine ganze Zahl oder None = echtes Zufallsergebnis).
    #   Praxisbezug: Mit festem seed sind automatisierte Tests (Doctests) jederzeit
    #   reproduzierbar, ohne im Echtbetrieb die Zufälligkeit zu verlieren.
    def __init__(
        self,
        adresse: str,
        telefonnummer: str,
        kontostand: float = 0.0,
        seed: int | None = None,
    ) -> None:
        # Eigener lokaler Zufallsgenerator statt globalem random.seed(), damit
        # andere Programmteile nicht unbeabsichtigt beeinflusst werden.
        zufall = random.Random(seed)

        # Zufällige siebenstellige Kontonummer zwischen 1.000.000 und 9.999.999.
        # Die Unterstriche (1_000_000) sind in Python nur optische Tausender-Trenner
        # für bessere Lesbarkeit und ändern den Zahlenwert nicht.
        self.kontonummer: int = zufall.randint(1_000_000, 9_999_999)

        # float(kontostand) stellt sicher, dass selbst bei Übergabe einer ganzen
        # Zahl (z. B. 500) intern sauber mit einer Kommazahl (500.0) gerechnet wird.
        self.kontostand: float = float(kontostand)

        # Gemeinsame Kontakt-Attribute für alle Kundenarten:
        self.adresse: str = adresse
        self.telefonnummer: str = telefonnummer

    # Methode zum Einzahlen mit Eingabevalidierung (Schutz gegen ungültige Buchungen):
    def einzahlen(self, betrag: float) -> float:
        """Erhoeht den Kontostand um einen positiven Einzahlungsbetrag."""
        # Kontrollstruktur zur Eingabeprüfung:
        # Eine Einzahlung von 0 EUR oder einem negativen Betrag wäre fachlich unsinnig
        # bzw. eine versteckte Auszahlung. raise ValueError bricht die Methode sauber
        # mit einer klaren Fehlermeldung (Exception / Ausnahme) ab.
        if betrag <= 0:
            raise ValueError("Der Einzahlungsbetrag muss groesser als 0 sein.")

        # Neuen Kontostand verbuchen und als Rückgabewert zurückliefern.
        self.kontostand += betrag
        return self.kontostand

    # Methode zum Auszahlen mit doppelter Sicherheitsprüfung (Betrag und Deckung):
    def auszahlen(self, betrag: float) -> float:
        """Zieht einen Betrag ab, sofern ausreichend Deckung vorhanden ist."""
        # Erste Prüfung: Auszahlungsbetrag muss positiv sein.
        if betrag <= 0:
            raise ValueError("Der Auszahlungsbetrag muss groesser als 0 sein.")

        # Zweite Prüfung: Kontodeckung (verhindert unerlaubte Überziehung).
        # Praxisbezug: Geschäftsregeln (Business Rules) gehören direkt in die
        # Fachklasse, damit kein Aufrufer sie versehentlich umgehen kann.
        if betrag > self.kontostand:
            raise ValueError("Nicht genuegend Guthaben fuer diese Auszahlung.")

        # Betrag abziehen und aktuellen Kontostand zurückgeben.
        self.kontostand -= betrag
        return self.kontostand

    # Lese-Methode (Getter) für den Kontostand:
    def kontostand_einsehen(self) -> float:
        """Gibt den aktuellen Kontostand zurueck."""
        return self.kontostand

    # Dunder-Methode __str__ (von "double underscore"):
    # Wird von Python automatisch aufgerufen, sobald ein Objekt in Text umgewandelt
    # wird — z. B. bei print(kunde) oder str(kunde).
    # :.2f formatiert den Kontostand kaufmännisch auf genau 2 Nachkommastellen.
    def __str__(self) -> str:
        return (
            f"Konto {self.kontonummer} | Stand: {self.kontostand:.2f} EUR | "
            f"Adresse: {self.adresse} | Tel: {self.telefonnummer}"
        )


# Unterklasse (Subklasse) Privatkunde — Spezialisierung für natürliche Personen:
# Erbt Kontonummer, Kontostand, Adresse, Telefonnummer sowie einzahlen(),
# auszahlen() und kontostand_einsehen() vollständig von Kunde.
class Privatkunde(Kunde):
    """Spezialisierung fuer natuerliche Personen (Anrede, Name, Geburtsdatum)."""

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
        # Alle gemeinsamen Bankkunden-Daten an den Konstruktor der Oberklasse weiterreichen.
        super().__init__(adresse, telefonnummer, kontostand=kontostand, seed=seed)

        # Nur die privatkunden-spezifischen Attribute werden hier zusätzlich gespeichert:
        self.anrede = anrede
        self.vorname = vorname
        self.nachname = nachname
        self.geburtsdatum = geburtsdatum

    # Methodenüberschreibung (Override) von __str__:
    # Ergänzt die Privatkunden-Daten und hängt per super().__str__() den
    # fertigen Basistext der Oberklasse an (keine doppelte Formatierungslogik).
    def __str__(self) -> str:
        return (
            f"Privatkunde: {self.anrede} {self.vorname} {self.nachname} "
            f"(geb. {self.geburtsdatum}) | {super().__str__()}"
        )


# Unterklasse (Subklasse) Geschaeftskunde — Spezialisierung für Unternehmen:
class Geschaeftskunde(Kunde):
    """Spezialisierung fuer Unternehmen (Firmenname, Firmenart, USt-ID)."""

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
        # Gemeinsame Konto- und Kontaktdaten über die Oberklasse Kunde initialisieren.
        super().__init__(adresse, telefonnummer, kontostand=kontostand, seed=seed)

        # Unternehmensspezifische Attribute (z. B. für Rechnungen und Steuerrecht):
        self.firmenname = firmenname
        self.firmenart = firmenart
        self.ansprechpartner = ansprechpartner
        self.umsatzsteuer_id = umsatzsteuer_id

    # Methodenüberschreibung (Override) von __str__ mit Wiederverwendung von super().__str__():
    def __str__(self) -> str:
        return (
            f"Geschaeftskunde: {self.firmenname} {self.firmenart} "
            f"(Ansprechpartner: {self.ansprechpartner}, USt-ID: {self.umsatzsteuer_id}) | "
            f"{super().__str__()}"
        )


# Beispielablauf bei direktem Ausführen dieser Datei:
if __name__ == "__main__":
    # Zwei konkrete Objekte (Instanzen) aus beiden Unterklassen anlegen:
    pk = Privatkunde("Herr", "Lukas", "Keller", "1992-08-19", "Lindenweg 14", "040-55120", kontostand=750.0)
    gk = Geschaeftskunde("SuedTech", "UG", "Frau Richter", "DE987654321", "Industriestr. 22", "040-88300", kontostand=3500.0)

    # Beide nutzen die geerbten Buchungsmethoden aus der Basisklasse Kunde:
    pk.einzahlen(220.0)
    gk.auszahlen(450.0)

    # print() ruft automatisch die jeweils überschriebene __str__()-Methode auf (Polymorphie):
    print(pk)
    print(gk)
