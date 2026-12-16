"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 11 · THEORIE 3
  Der Konstruktor __init__: Warum jedes Objekt sofort startklar sein muss
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Verstehen, wie Python den Konstruktor __init__ bei jeder Instanziierung
     automatisch aufruft.
  2. Pflicht-Übergabeparameter mit optionalen Standardwerten (z. B.
     kilometerstand=0) kombinieren können.
  3. Am direkten Gegenbeispiel sehen, warum das Weglassen von __init__ rasch
     zu einem AttributeError führt.

Stell dir vor, in einem Bestellsystem wird ein neues Fahrzeug oder eine neue
Rechnung angelegt. Mit einem Konstruktor sind alle wichtigen Felder ab der
ersten Millisekunde vorhanden – ohne Risiko, einen Start-Aufruf zu vergessen:

  Mit __init__:
  Auto("Ford", "Blau") ──> sofort gültig (hersteller, farbe, kilometerstand=0)

  Ohne __init__:
  AutoOhneKonstruktor() ──> fahren(50) ──> ABSTURZ (AttributeError)!

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  Konstruktor    │ Die spezielle Methode __init__, die Python direkt beim
                 │ Erzeugen eines neuen Objekts automatisch ausführt.

  Default-Wert   │ Ein Standard-Übergabeparameter wie kilometerstand=0, der
                 │ greift, wenn beim Aufruf kein eigener Wert mitgegeben wird.

  AttributeError │ Laufzeitfehler in Python, wenn auf ein Attribut zugegriffen
                 │ wird, das am Objekt noch gar nicht angelegt wurde.

  None           │ Der vorgeschriebene Rückgabewert von __init__ – ein
                 │ Konstruktor richtet das Objekt ein, gibt aber nichts zurück.

Automatische Beispieltests (Doctests):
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

# ──────────────────────────────────────────────────────────────────────────────
#  1 · EMPFOHLENE UMSETZUNG: SAUBERER KONSTRUKTOR MIT STANDARDWERT
# ──────────────────────────────────────────────────────────────────────────────
#  Hersteller und Farbe müssen beim Erstellen immer angegeben werden; der
#  Kilometerstand startet bequem bei 0, kann für Gebrauchtwagen aber direkt
#  übergeben werden.

class Auto:
    """Saubere Klasse mit Konstruktor und Standard-Übergabeparameter."""

    def __init__(self, hersteller: str, farbe: str, kilometerstand: int = 0) -> None:
        self.hersteller: str = hersteller
        self.farbe: str = farbe
        self.kilometerstand: int = kilometerstand

    def fahren(self, strecke: int) -> int:
        """Erhöht den Kilometerstand um ``strecke`` und gibt den neuen Stand zurück."""
        self.kilometerstand += strecke
        return self.kilometerstand


# ──────────────────────────────────────────────────────────────────────────────
#  2 · GEGENBEISPIEL: WARUM EINE NORMALE METHODE __init__ NICHT ERSETZT
# ──────────────────────────────────────────────────────────────────────────────
#  Hier entsteht self.kilometerstand erst, wenn jemand manuell starten() aufruft.
#  Vergisst man diesen Schritt, bricht fahren() sofort mit AttributeError ab.

class AutoOhneKonstruktor:
    """Negativbeispiel: Attribute entstehen erst nach manuellem Aufruf von ``starten``."""

    def starten(self, km: int = 0) -> None:
        """Setzt ``kilometerstand`` verspätet – riskant, falls der Aufruf vergessen wird."""
        self.kilometerstand: int = km

    def fahren(self, strecke: int) -> int:
        """Scheitert mit ``AttributeError``, wenn ``starten()`` vorher nicht lief."""
        self.kilometerstand += strecke
        return self.kilometerstand


# ──────────────────────────────────────────────────────────────────────────────
#  3 · LIVE-VERGLEICH IM TERMINAL
# ──────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    neuwagen = Auto("Ford", "Blau")
    gebrauchtwagen = Auto("BMW", "Schwarz", kilometerstand=45000)

    print(f"Neuwagen: {neuwagen.hersteller} ({neuwagen.farbe}), {neuwagen.kilometerstand} km")
    print(f"Gebraucht: {gebrauchtwagen.hersteller} ({gebrauchtwagen.farbe}), {gebrauchtwagen.kilometerstand} km")

    riskantes_auto = AutoOhneKonstruktor()
    try:
        riskantes_auto.fahren(50)
    except AttributeError as fehler:
        print("Erwarteter Fehler ohne Konstruktor:", fehler)


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Aufgabe des Konstruktors __init__:
#     Der Konstruktor versetzt jedes neue Objekt unmittelbar bei der
#     Instanziierung in einen vollständigen, gültigen Anfangszustand und liefert
#     immer None zurück.
#
#  2. Pflicht- vs. Standard-Übergabeparameter:
#     Parameter ohne Vorgabewert stehen links, optionale Parameter mit
#     Standardwert (z. B. kilometerstand: int = 0) dahinter.
#
# ══════════════════════════════════════════════════════════════════════════════
