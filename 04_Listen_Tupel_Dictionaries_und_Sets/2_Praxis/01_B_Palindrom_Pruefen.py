"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 04 · PRAXIS 1
  Palindrom-Prüfung: Vorwärts gleich rückwärts in drei Zeilen
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Eine Benutzereingabe mit .strip() und .lower() sauber normalisieren.
  2. Mit Slicing ([::-1]) die Zeichenkette umdrehen und per == prüfen, ob
     ein Palindrom vorliegt (True/False).

Stell dir vor, ein Nutzer tippt " Radar " in ein Suchfeld ein. Ohne Bereinigung
würden das Leerzeichen und das große "R" den Vergleich verfälschen — mit
.strip() und .lower() klappt die Prüfung zuverlässig:

  " Radar " ──► .strip() ──► "Radar" ──► .lower() ──► "radar"
                                                         │
                                     "radar" == "radar"[::-1]  ──►  True

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  .strip()   │ Entfernt versehentliche Leerzeichen am Anfang und Ende der
             │ Benutzereingabe.

  .lower()   │ Wandelt alle Buchstaben in Kleinbuchstaben um, damit "R" und
             │ "r" beim Vergleich als identisch gelten.

  [::-1]     │ Slicing mit negativer Schrittweite -1: Liest die gesamte
             │ Zeichenkette exakt rückwärts von hinten nach vorn.
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR LESEN DAS WORT EIN UND BEREINIGEN ES
# ──────────────────────────────────────────────────────────────────────────────
#  Wir entfernen mit .strip() Rand-Leerzeichen und wandeln mit .lower() alles
#  in Kleinbuchstaben um.

eingabe = input("Gib ein Wort ein (z. B. Radar): ").strip()
klein = eingabe.lower()


# ──────────────────────────────────────────────────────────────────────────────
#  2 · WIR VERGLEICHEN VORWÄRTS UND RÜCKWÄRTS
# ──────────────────────────────────────────────────────────────────────────────
#  Der Vergleichsoperator == prüft, ob klein und klein[::-1] exakt identisch
#  sind, und liefert direkt einen Wahrheitswert (True oder False).

ist_palindrom = klein == klein[::-1]
print(ist_palindrom)


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Normalisierung vor Textvergleichen:
#     .strip() und .lower() stellen sicher, dass Leerzeichen und Groß-/Klein-
#     schreibung einen Zeichenkettenvergleich nicht verfälschen.
#
#  2. Umkehrung per Slicing:
#     s[::-1] erzeugt eine invertierte Kopie der Zeichenkette; der Ausdruck
#     s == s[::-1] liefert unmittelbar den booleschen Prüfwert (True/False).
#
# ══════════════════════════════════════════════════════════════════════════════
