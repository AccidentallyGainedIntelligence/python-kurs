"""Kapitel 11 – Theorie 3: Der Konstruktor ``__init__`` und ``self``.

Fachbegriffe im Überblick:
- **Konstruktor (``__init__``):** Spezielle Dunder-Methode (Double Underscore),
  die von Python automatisch bei jeder Instanziierung aufgerufen wird, um das
  neue Objekt direkt in einen gültigen Anfangszustand zu versetzen.
- **Selbstreferenz (``self``):** Erster Übergabeparameter jeder Instanzmethode;
  zeigt auf genau das Objekt, das gerade erzeugt oder angesprochen wird.
- **Standard-Übergabeparameter (Default-Parameter):** Parameter mit festem
  Vorgabewert (z. B. ``kilometerstand: int = 0``), der verwendet wird, wenn
  beim Aufruf kein eigenes Argument übergeben wird.
- **Vorteil gegenüber normaler Methode:** Alle Pflichtattribute existieren ab
  der ersten Millisekunde nach der Erstellung – ein undefinierter Zustand oder
  ein ``AttributeError`` durch einen vergessenen Zusatzaufruf wird verhindert.

>>> auto_neu = Auto("Ford", "Blau")
>>> (auto_neu.hersteller, auto_neu.farbe, auto_neu.kilometerstand)
('Ford', 'Blau', 0)
>>> auto_gebraucht = Auto("BMW", "Schwarz", kilometerstand=45000)
>>> auto_gebraucht.fahren(250)
45250
>>> unsicher = AutoOhneKonstruktor()
>>> try:
...     unsicher.fahren(10)
... except AttributeError:
...     "AttributeError abgefangen"
'AttributeError abgefangen'
"""

# =============================================================================
# KERNTHEMA: KONSTRUKTOR `__init__`, `self` UND SAUBERE INITIALISIERUNG
# -----------------------------------------------------------------------------
# Praxisbezug:
# Wenn ein Bestellsystem ein neues Kunden- oder Rechnungs-Objekt anlegt, müssen
# Kundennummer, Name und Startbetrag sofort gesetzt sein. Müsste man danach erst
# noch eine separate Methode `initialisiere()` aufrufen, könnte ein Entwickler
# diesen Schritt vergessen und das Programm würde später abstürzen.
# =============================================================================


# EMPFOHLENE UMSETZUNG (Best Practice mit Konstruktor __init__):
class Auto:
    """Saubere Klasse mit Konstruktor und Standard-Übergabeparameter."""

    # Konstruktor:
    # - `hersteller` und `farbe` sind Pflicht-Übergabeparameter.
    # - `kilometerstand=0` ist ein optionaler Standard-Übergabeparameter.
    # - Rückgabewert von __init__ ist in Python immer None.
    def __init__(self, hersteller: str, farbe: str, kilometerstand: int = 0) -> None:
        self.hersteller: str = hersteller
        self.farbe: str = farbe
        self.kilometerstand: int = kilometerstand

    def fahren(self, strecke: int) -> int:
        """Erhöht den Kilometerstand um ``strecke`` und gibt den neuen Stand zurück."""
        self.kilometerstand += strecke
        return self.kilometerstand


# GEGENBEISPIEL (warum eine normale Methode den Konstruktor nicht ersetzt):
class AutoOhneKonstruktor:
    """Negativbeispiel: Attribute entstehen erst nach manuellem Aufruf von ``starten``."""

    def starten(self, km: int = 0) -> None:
        """Setzt ``kilometerstand`` verspätet – riskant, falls der Aufruf vergessen wird."""
        self.kilometerstand: int = km

    def fahren(self, strecke: int) -> int:
        """Scheitert mit ``AttributeError``, wenn ``starten()`` vorher nicht lief."""
        self.kilometerstand += strecke
        return self.kilometerstand


if __name__ == "__main__":
    # 1. Mit Konstruktor: sofort einsatzbereit (Neuwagen nutzt Standardwert 0):
    neuwagen = Auto("Ford", "Blau")
    gebrauchtwagen = Auto("BMW", "Schwarz", kilometerstand=45000)

    print(f"Neuwagen: {neuwagen.hersteller} ({neuwagen.farbe}), {neuwagen.kilometerstand} km")
    print(f"Gebraucht: {gebrauchtwagen.hersteller} ({gebrauchtwagen.farbe}), {gebrauchtwagen.kilometerstand} km")

    # 2. Ohne Konstruktor: vergisst man starten(), stürzt fahren() ab:
    riskantes_auto = AutoOhneKonstruktor()
    try:
        riskantes_auto.fahren(50)
    except AttributeError as fehler:
        print("Erwarteter Fehler ohne Konstruktor:", fehler)
