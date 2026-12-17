"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 14 · THEORIE 3
  Best Practices: KISS, DRY, YAGNI, SOLID und robuste Fehlerbehandlung
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Verstehen, warum "Code is Communication" gilt und wie KISS, DRY und
     YAGNI unseren Code schlank, verständlich und wartbar halten.
  2. Docstrings, Typannotationen und gezielte Fehlerbehandlung mit
     try / except ValueError sicher in eigenen Funktionen einsetzen.
  3. Die fünf SOLID-Prinzipien kompakt an alltagsnaher Geschäftslogik
     (Umsatz- und Eingabeprüfung) einordnen können.

Stell dir vor, wir pflegen ein kleines Bestell- und Umsatzprogramm. Code wird
im Alltag viel öfter gelesen und erweitert als neu geschrieben. Genau deshalb
sagt die wichtigste Regel der Softwareentwicklung: "Code is Communication".

Die wichtigsten Leitprinzipien auf einen Blick:

  Kern-Prinzipien für jeden Tag:
  ┌─────────┬───────────────────────────────────────────────────────────────┐
  │ KISS    │ Keep It Simple, Stupid – einfache, klare Lösung bevorzugen    │
  │ DRY     │ Don't Repeat Yourself – Rechenlogik einmal zentral kapseln    │
  │ YAGNI   │ You Ain't Gonna Need It – keine Vorrats-Features einbauen     │
  └─────────┴───────────────────────────────────────────────────────────────┘

  Die 5 SOLID-Prinzipien (am Beispiel Umsatz- und Eingabeprüfung):
  ┌───┬──────────────────────────┬──────────────────────────────────────────┐
  │ S │ Single Responsibility    │ Eine Funktion = eine klare Aufgabe       │
  │ O │ Open/Closed              │ Erweiterbar (z. B. neuer Rabatt), ohne   │
  │   │                          │ funktionierenden Kern umzuschreiben      │
  │ L │ Liskov Substitution      │ Unterklassen ersetzen die Basisklasse    │
  │   │                          │ ohne überraschende Fehler                │
  │ I │ Interface Segregation    │ Kleine, gezielte Schnittstellen statt    │
  │   │                          │ einer überladenen Allzweck-Vorlage       │
  │ D │ Dependency Inversion     │ Geschäftslogik hängt von Abstraktionen   │
  │   │                          │ ab, nicht von einer starren Datenbank    │
  └───┴──────────────────────────┴──────────────────────────────────────────┘

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  KISS       │ "Keep It Simple, Stupid": Wähle die schlichteste Lösung, die
             │ sauber funktioniert, statt unnötig verschachtelter Tricks.

  DRY        │ "Don't Repeat Yourself": Schreibe wiederkehrende Berechnung
             │ genau einmal in eine Funktion statt an fünf Stellen zu kopieren.

  YAGNI      │ "You Ain't Gonna Need It": Baue nur Funktionen, die das Team
             │ heute wirklich braucht – keine spekulativen Zusatzschichten.

  Docstring  │ Der dreifach angeführte Erklärungstext direkt unter def/class;
             │ Python zeigt ihn automatisch über help(funktionsname) an.

  Typ-       │ Freiwillige Hinweise wie "anzahl: int -> float", die Mensch
  annotation │ und Editor vorab zeigen, welche Datentypen erwartet werden.

  try/except │ Kontrollstruktur für erwartbare Laufzeitfehler: Im try-Block
             │ läuft die Aktion, im except-Block fangen wir Fehler sauber ab.

  ValueError │ Eingebaute Ausnahme (Exception) in Python, wenn ein Wert zwar
             │ den passenden Typ hat, aber fachlich ungültig ist (z. B. "abc").

  SOLID      │ Merkwort aus fünf bewährten Entwurfsprinzipien (S, O, L, I, D),
             │ mit denen größere Programme langfristig änderbar bleiben.

Automatische Beispieltests (Doctests):
>>> berechne_umsatz(4, 19.99)
79.96
>>> filtere_positive_werte([-5, 0, 12, 7, -1])
[12, 7]
>>> sichere_ganzzahl(" 42 ")
42
>>> sichere_ganzzahl("abc", standard=-1)
-1
"""


# ────────────────────────────────────────────────────────────────────────────
#  1 · DRY & SINGLE RESPONSIBILITY: EINE KLARE RECHENFUNKTION FÜR UMSÄTZE
# ────────────────────────────────────────────────────────────────────────────
#  Stell dir vor, wir brauchen die Umsatzberechnung auf der Rechnung, im
#  Tagesbericht und in der Export-Datei. Statt "round(anzahl * preis, 2)"
#  überall neu zu tippen (Verstoß gegen DRY), kapseln wir sie genau einmal.
#
#  Gleichzeitig achten wir auf vier Best Practices auf einmal:
#  - Typannotationen ("anzahl: int, stueckpreis: float -> float")
#  - Ein klarer Docstring für help(berechne_umsatz)
#  - Single Responsibility: Diese Funktion prüft und berechnet nur den Umsatz
#    (sie druckt nichts aus und speichert keine Datei).
#  - YAGNI: Keine spekulative Währungsumrechnung, solange sie niemand verlangt.

def berechne_umsatz(anzahl: int, stueckpreis: float) -> float:
    """Berechnet den Gesamtumsatz (DRY + Single Responsibility)."""

    # Ungültige negative Werte melden wir sofort und eindeutig per ValueError,
    # statt stillschweigend falsche Minus-Umsätze weiterzureichen.

    if anzahl < 0 or stueckpreis < 0:
        raise ValueError("Anzahl und Stückpreis dürfen nicht negativ sein.")

    # Danach erledigen wir die eigentliche Berechnung sauber gerundet auf Cent.
    return round(anzahl * stueckpreis, 2)


# ────────────────────────────────────────────────────────────────────────────
#  2 · KISS: KURZ, DIREKT UND OHNE UNNÖTIGE VERSCHACHTELUNG
# ────────────────────────────────────────────────────────────────────────────
#  Jetzt schauen wir gemeinsam auf ein Beispiel für KISS. Wir wollen aus einer
#  Liste von Buchungsbeträgen nur die positiven Werte herausfiltern.
#  Statt einer komplizierten Hilfsklasse reicht eine einzelne, glasklare
#  Listen-Komprehension, die man in zwei Sekunden vollständig versteht.

def filtere_positive_werte(werte: list[int]) -> list[int]:
    """Gibt alle positiven Zahlen zurück (KISS ohne unnötige Komplexität)."""
    return [wert for wert in werte if wert > 0]


# ────────────────────────────────────────────────────────────────────────────
#  3 · ROBUSTE FEHLERBEHANDLUNG MIT TRY / EXCEPT VALUEERROR
# ────────────────────────────────────────────────────────────────────────────
#  Eingaben von Menschen oder aus CSV-Dateien sind oft unsauber – etwa " 42 "
#  mit Leerzeichen oder versehentlich "abc". Würden wir einfach int("abc")
#  aufrufen, stürzt das gesamte Programm ab.
#
#  Mit try / except ValueError fangen wir gezielt nur diesen Umwandlungsfehler
#  ab (niemals ein blindes "except:" ohne Fehlertyp!) und liefern im Fehlerfall
#  einen sauberen Standardwert zurück.

def sichere_ganzzahl(eingabe: str, standard: int = 0) -> int:
    """Wandelt Text robust per try/except ValueError in eine Ganzzahl um."""
    try:
        # .strip() entfernt harmlose Leerzeichen vor und nach der Zahl.
        return int(eingabe.strip())
    except ValueError:
        # Lässt sich der Text nicht in eine Ganzzahl umwandeln, bleibt das
        # Programm stabil und nutzt den vereinbarten Ersatzwert.
        return standard


# ────────────────────────────────────────────────────────────────────────────
#  4 · ZUM ABSCHLUSS PROBIEREN WIR ALLES LIVE IM TERMINAL AUS
# ────────────────────────────────────────────────────────────────────────────
#  Und wie greifen die weiteren SOLID-Ideen im größeren Programm?
#  - Open/Closed: Neue Rabattregeln hängen wir als neue Funktion an, statt
#    berechne_umsatz ständig umzubauen.
#  - Liskov Substitution: Jede spezialisierte Preisregel liefert genauso eine
#    gültige float-Summe wie die Grundregel.
#  - Interface Segregation & Dependency Inversion: Unsere Rechenlogik arbeitet
#    mit einfachen Eingabewerten statt fest an ein einzelnes Datenformat
#    gebunden zu sein.

if __name__ == "__main__":
    print("Umsatz (4 x 19,99 €):", berechne_umsatz(4, 19.99))
    print("Positive Werte:", filtere_positive_werte([-10, 0, 15, 25]))
    print("Gültige Eingabe:", sichere_ganzzahl("250"))
    print("Ungültige Eingabe:", sichere_ganzzahl("unbekannt", standard=0))


# ════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ════════════════════════════════════════════════════════════════════════════
#
#  1. Lesbarkeit vor Cleverness ("Code is Communication"):
#     KISS vermeidet unnötige Komplexität, DRY verhindert doppelte Logik durch
#     zentrale Funktionen und YAGNI schützt vor ungenutztem Vorrats-Code.
#
#  2. Dokumentierte und typisierte Schnittstellen:
#     Docstrings erklären Zweck und Verhalten (abrufbar über help());
#     Typannotationen dokumentieren Übergabeparameter und Rückgabewert.
#
#  3. Gezielte Ausnahmebehandlung statt Programmabsturz:
#     Mit try / except ValueError werden erwartbare Eingabefehler konkret
#     abgefangen; unspezifische "except:"-Blöcke ohne Fehlertyp sind zu meiden.
#
#  4. SOLID als Architektur-Kompass:
#     Single Responsibility, Open/Closed, Liskov Substitution, Interface
#     Segregation und Dependency Inversion halten wachsende Software modular
#     und testbar.
#
# ════════════════════════════════════════════════════════════════════════════
