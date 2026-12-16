"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 04 · THEORIE 1
  Slicing bei Strings und Listen: Teilbereiche, Schritte und Palindrome
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Die Slicing-Formel sequenz[start : stop : step] sicher verstehen —
     inklusive der Regel "start inklusive, stop exklusive".
  2. Mit [::-1] Texte oder Listen umdrehen und einen Palindrom-Check bauen.
  3. Listen per [:] sicher kopieren und mit [::2] gezielt jedes zweite
     Element herausfiltern.

Stell dir vor, wir schneiden aus einer langen Messreihe genau die Einträge
für eine Seite heraus oder kehren ein Wort für eine Prüfung um. Die Formel
sequenz[start : stop : step] funktioniert identisch für Strings und Listen:

  "Hallo"[1:4]
  ┌───┬───┬───┬───┬───┐
  │ H │ a │ l │ l │ o │
  └───┴───┴───┴───┴───┘
    0   1   2   3   4
        ▲           ▲
     start=1     stop=4 (exklusive!)   ──►  Ergebnis: "all"

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  Slicing    │ Ausschneiden eines Teilbereichs mit [start:stop:step]. Das
             │ Original bleibt dabei immer unangetastet.

  stop       │ Der End-Index ist in Python IMMER exklusive — es wird genau
  exklusive  │ ein Element VOR stop aufgehört (z. B. [:5] = Indizes 0 bis 4).

  step       │ Die Schrittweite: 1 = jedes Element, 2 = jedes zweite Element,
             │ -1 = komplette Sequenz rückwärts von hinten nach vorn.

  Palindrom  │ Ein Wort, das vorwärts und rückwärts identisch ist (z. B.
             │ "Anna", "Radar") — geprüft durch wort.lower() == wort.lower()[::-1].
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR SCHNEIDEN TEXTE ZU UND PRÜFEN EIN PALINDROM
# ──────────────────────────────────────────────────────────────────────────────
#  Lassen wir start leer, startet Python bei 0; lassen wir stop leer, läuft
#  Python bis zum Ende. Und mit [::-1] drehen wir den Text komplett um.

wort = "Programmieren"
print("Erste 5 Zeichen [:5]:", wort[:5])
print("Ab Index 5 [5:]:", wort[5:])
print("Ausschnitt 'Hallo'[1:4]:", "Hallo"[1:4])
print("Jedes 2. Zeichen [::2]:", wort[::2])
print("Komplett rückwärts [::-1]:", wort[::-1])

#  Für den Palindrom-Vergleich normalisieren wir zuerst mit .lower(), damit
#  großes "A" und kleines "a" als gleich erkannt werden:
testwort = "Anna"
ist_palindrom = testwort.lower() == testwort.lower()[::-1]
print(f"Ist '{testwort}' ein Palindrom? -> {ist_palindrom}")


# ──────────────────────────────────────────────────────────────────────────────
#  2 · WIR WENDEN SLICING AUF LISTEN AN
# ──────────────────────────────────────────────────────────────────────────────
#  Genau dieselben Regeln gelten für Listen: Ausschnitte, 2er-Schritte und
#  Rückwärts-Bereiche (bei negativem step muss start größer als stop sein).

zahlen = [9, 0, -1, 7, 1, 2, 5, 3, 7, 2, 54, 66, 77, 12, 17]
print("\nListe komplett:", zahlen)
print("Index 2 bis 8 [2:9]:", zahlen[2:9])
print("Vom Anfang bis Index 8 [:9]:", zahlen[:9])
print("Ab Index 5 bis Ende [5:]:", zahlen[5:])
print("Index 2 bis 9 in 2er-Schritten [2:10:2]:", zahlen[2:10:2])
print("Rückwärts von Index 10 bis 3 [10:2:-1]:", zahlen[10:2:-1])


# ──────────────────────────────────────────────────────────────────────────────
#  3 · WIR KOPIEREN MIT [:] UND SUMMIEREN JEDES ZWEITE ELEMENT
# ──────────────────────────────────────────────────────────────────────────────
#  Mit zahlen[:] erstellen wir eine eigenständige Kopie, sodass kopie.sort()
#  die ursprüngliche Liste zahlen unverändert lässt. Danach summieren wir mit
#  sum() jedes zweite Element einer Beispiel-Liste.

kopie = zahlen[:]
kopie.sort()
print("Aufsteigend sortiert:", kopie)
print("Absteigend per [::-1]:", kopie[::-1])

beispiel = [10, 20, 30, 40, 50, 60]
print("\nJedes zweite Element [::2]:", beispiel[::2])
print("Summe davon mit sum():", sum(beispiel[::2]))


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Slicing-Syntax sequenz[start:stop:step]:
#     start ist inklusive (Standard 0), stop ist exklusive (Standard Länge),
#     step legt die Schrittweite fest (Standard 1). Slicing erzeugt stets ein
#     neues Objekt ohne das Original zu verändern.
#
#  2. Umkehrung und Palindrom-Prüfung:
#     Mit [::-1] wird eine Sequenz vollständig invertiert; vor einem
#     Groß-/Kleinschreibungs-unabhängigen Vergleich normalisiert man per .lower().
#
#  3. Flache Kopie per Slicing:
#     kopie = liste[:] legt eine unabhängige Kopie der Liste an, sodass
#     in-place-Operationen wie kopie.sort() keinen Seiteneffekt auf das Original
#     ausüben.
#
# ══════════════════════════════════════════════════════════════════════════════
