"""Kapitel 10 – Praxisaufgabe 4: Sicherer Passwort-Generator (8–16 Zeichen).

Aufgabenstellung:
Entwickle einen Passwort-Generator, der zufällige Passwörter mit einer
wählbaren Länge zwischen 8 und 16 Zeichen erzeugt. Je nach gewählter
Komplexität kombiniert er Groß- und Kleinbuchstaben sowie Ziffern und ergänzt
bei hoher Komplexität zusätzlich Sonderzeichen.

>>> pw_komplex = generiere_passwort(laenge=14, komplex=True, seed=99)
>>> len(pw_komplex)
14
>>> any(c.isupper() for c in pw_komplex) and any(c.islower() for c in pw_komplex) and any(c.isdigit() for c in pw_komplex)
True
>>> pw_einfach = generiere_passwort(laenge=10, komplex=False, seed=99)
>>> len(pw_einfach) == 10 and pw_einfach.isalnum()
True
>>> generiere_passwort(laenge=6, komplex=True)
Traceback (most recent call last):
    ...
ValueError: Die Passwortlaenge muss zwischen 8 und 16 Zeichen liegen.
"""

import random
import string

SONDERZEICHEN = "!@#$%&*?-_+="


def generiere_passwort(
    laenge: int = 12,
    komplex: bool = True,
    seed: int | None = None,
) -> str:
    """Erzeugt ein zufaelliges Passwort mit garantierter Zeichenvielfalt.

    - ``komplex=True``: enthaelt garantiert mindestens je einen Grossbuchstaben,
      Kleinbuchstaben, eine Ziffer und ein Sonderzeichen.
    - ``komplex=False``: nutzt Gross-/Kleinbuchstaben und Ziffern (ohne Sonderzeichen).
    """
    if not 8 <= laenge <= 16:
        raise ValueError("Die Passwortlaenge muss zwischen 8 und 16 Zeichen liegen.")

    zufall = random.Random(seed)

    # Pflichtzeichen stellen sicher, dass jede gewuenschte Kategorie vorkommt.
    pflichtzeichen = [
        zufall.choice(string.ascii_uppercase),
        zufall.choice(string.ascii_lowercase),
        zufall.choice(string.digits),
    ]
    zeichensatz = string.ascii_uppercase + string.ascii_lowercase + string.digits

    if komplex:
        pflichtzeichen.append(zufall.choice(SONDERZEICHEN))
        zeichensatz += SONDERZEICHEN

    # Restliche Stellen aus dem gesamten Zeichensatz auffuellen und mischen.
    restlaenge = laenge - len(pflichtzeichen)
    zeichen = pflichtzeichen + [zufall.choice(zeichensatz) for _ in range(restlaenge)]
    zufall.shuffle(zeichen)
    return "".join(zeichen)


def starte_interaktiv() -> None:
    """Fragt Laenge (8–16) und Komplexitaet (J/N) in der Konsole ab."""
    laenge_text = input("Passwortlaenge (8-16): ").strip()
    laenge = int(laenge_text)
    komplex_text = input("Komplex? (J/N): ").strip().lower()
    komplex = komplex_text in ("j", "ja", "y", "yes")
    print("Generiertes Passwort:", generiere_passwort(laenge=laenge, komplex=komplex))


if __name__ == "__main__":
    print("Beispiel (12 Zeichen, komplex):", generiere_passwort(12, komplex=True))
    print("Beispiel (10 Zeichen, einfach):", generiere_passwort(10, komplex=False))
