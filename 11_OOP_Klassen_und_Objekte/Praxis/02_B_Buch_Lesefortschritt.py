"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 11 · PRAXIS AUFGABE 5
  Ein Buch mit sicherem Lesefortschritt und sprechender __str__-Ausgabe
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Eine Klasse Buch mit Titel, Autor, Seitenanzahl und aktuellem Lesestand
     entwerfen und bereits im Konstruktor gegen ungültige Werte absichern.
  2. Den Fortschritt in lesen(seiten) mit min() elegant bei der Gesamtseitenzahl
     begrenzen, damit nie 545/520 Seiten angezeigt werden.
  3. Über __str__ eine kompakte Fortschrittsmeldung für print(buch) liefern.

Stell dir eine E-Book-App vor: Egal wie weit jemand blättert, der Fortschritt
darf niemals negativ werden und niemals über die letzte Seite hinausschießen:

  Start:    0 / 520 Seiten
  + 145 ->  145 / 520 Seiten
  + 400 ->  min(545, 520) = 520 / 520 Seiten   (sauber begrenzt!)

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  min(a, b)      │ Eingebaute Funktion, die den kleineren zweier Werte liefert –
                 │ ideal, um einen Zähler elegant nach oben zu begrenzen.

  Validierung    │ Eingabeprüfung im Konstruktor und in Methoden, damit ein
                 │ Objekt niemals in einen unlogischen Zustand geraten kann.

  __str__        │ Magische Methode, die bei print(buch) oder str(buch) den
                 │ gewünschten Fortschrittstext zurückgibt.

Automatische Beispieltests (Doctests):
>>> buch = Buch("Der Marsianer", "Andy Weir", 520)
>>> buch.lesen(145)
145
>>> str(buch)
'Der Marsianer – 145/520 Seiten gelesen'
>>> buch.lesen(400)
520
>>> str(buch)
'Der Marsianer – 520/520 Seiten gelesen'
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR BAUEN DIE KLASSE "Buch" MIT ZUSTANDSPRÜFUNG UND FORTSCHRITT
# ──────────────────────────────────────────────────────────────────────────────

class Buch:
    """Verwaltet Stammdaten und den aktuellen Lesefortschritt eines Buches."""

    def __init__(
        self,
        titel: str,
        autor: str,
        seitenanzahl: int,
        gelesene_seiten: int = 0,
    ) -> None:
        if seitenanzahl <= 0:
            raise ValueError("Die Seitenanzahl muss größer als 0 sein.")
        if gelesene_seiten < 0 or gelesene_seiten > seitenanzahl:
            raise ValueError("gelesene_seiten muss zwischen 0 und seitenanzahl liegen.")

        self.titel: str = titel
        self.autor: str = autor
        self.seitenanzahl: int = seitenanzahl
        self.gelesene_seiten: int = gelesene_seiten

    def lesen(self, seiten: int) -> int:
        """Erhöht ``gelesene_seiten`` um ``seiten`` (begrenzt auf ``seitenanzahl``)."""
        if seiten < 0:
            raise ValueError("Die Anzahl gelesener Seiten darf nicht negativ sein.")

        self.gelesene_seiten = min(self.gelesene_seiten + seiten, self.seitenanzahl)
        return self.gelesene_seiten

    def __str__(self) -> str:
        """Liefert die geforderte Fortschrittsanzeige als lesbare Zeichenkette."""
        return f"{self.titel} – {self.gelesene_seiten}/{self.seitenanzahl} Seiten gelesen"


# ──────────────────────────────────────────────────────────────────────────────
#  2 · LIVE-TEST IM TERMINAL
# ──────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    buch = Buch("Der Marsianer", "Andy Weir", 520)
    print("Start:", buch)

    buch.lesen(145)
    print("Nach 145 Seiten:", buch)

    buch.lesen(400)
    print("Nach weiteren 400 Seiten (automatisch begrenzt):", buch)


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Invarianten im Konstruktor sichern:
#     Ungültige Startwerte (z. B. Seitenanzahl <= 0) werden direkt in __init__
#     mit ValueError abgewiesen, sodass nur konsistente Objekte entstehen.
#
#  2. Obergrenze mit min():
#     min(aktueller_wert + zuwachs, maximum) begrenzt Zähler klar und ohne
#     verschachtelte if-else-Konstrukte.
#
# ══════════════════════════════════════════════════════════════════════════════
