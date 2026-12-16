"""Kapitel 11 – Aufgabe 5: Klasse ``Buch`` mit Lesefortschritt. (Slim)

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
        """Erhöht ``gelesene_seiten`` um ``seiten`` (begrenzt auf ``seitenanzahl``).

        Übergabeparameter:
        - ``seiten``: Anzahl neu gelesener Seiten (muss >= 0 sein).

        Rückgabewert:
        - Aktueller Gesamtstand an gelesenen Seiten nach dem Lesevorgang.
        """
        if seiten < 0:
            raise ValueError("Die Anzahl gelesener Seiten darf nicht negativ sein.")

        self.gelesene_seiten = min(self.gelesene_seiten + seiten, self.seitenanzahl)
        return self.gelesene_seiten

    def __str__(self) -> str:
        """Liefert die geforderte Fortschrittsanzeige als lesbare Zeichenkette."""
        return f"{self.titel} – {self.gelesene_seiten}/{self.seitenanzahl} Seiten gelesen"


if __name__ == "__main__":
    buch = Buch("Der Marsianer", "Andy Weir", 520)
    print("Start:", buch)

    buch.lesen(145)
    print("Nach 145 Seiten:", buch)

    buch.lesen(400)
    print("Nach weiteren 400 Seiten (automatisch begrenzt):", buch)
