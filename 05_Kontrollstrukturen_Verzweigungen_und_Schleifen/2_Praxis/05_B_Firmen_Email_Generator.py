"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 05 · PRAXIS 5
  Automatischer Firmen-E-Mail-Generator mit Eingabebereinigung
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Mehrere Texteingaben über input() einlesen und sofort in einem Schritt
     mit verketteten String-Methoden bereinigen (.strip().lower()).
  2. Die bereinigten Bausteine über einen f-String nach einer festen
     Namenskonvention zusammensetzen.

Stell dir vor, in einer Firma starten neue Mitarbeitende und die IT-Abteilung
legt automatisch ihre Konten an. Damit aus " Clara " und " Support " keine
fehlerhafte Adresse entsteht, bereinigen wir jede Eingabe sofort beim Einlesen.

So entsteht aus drei Roheingaben die fertige Adresse:

  ┌───────────┐  .strip().lower()  ┌─────────┐
  │ " Clara " │ ─────────────────▶ │ "clara" │──┐
  └───────────┘                    └─────────┘  │
  ┌─────────────┐                  ┌───────────┐├──▶ clara.lindner-support@beispiel-gmbh.de
  │ "Lindner "  │ ───────────────▶ │ "lindner" │┤
  └─────────────┘                  └───────────┘│
  ┌───────────┐                    ┌───────────┐│
  │ "Support" │ ─────────────────▶ │ "support" │┘
  └───────────┘                    └───────────┘

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  .strip()   │ Entfernt überflüssige Leerzeichen (und Zeilenumbrüche) am Anfang
             │ und am Ende einer Zeichenkette.

  .lower()   │ Wandelt alle Großbuchstaben in Kleinbuchstaben um – wichtig für
             │ einheitliche E-Mail-Adressen.

  Verkettung │ Mehrere Methoden direkt hintereinander aufrufen (Method
             │ Chaining): input(...).strip().lower() läuft von links nach rechts.

  f-String   │ Formatierte Zeichenkette mit f"...", die Variablennamen in
             │ geschweiften Klammern sauber in einen Text einsetzt.
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR LESEN ALLE DREI ANGABEN EIN UND BEREINIGEN SIE DIREKT
# ──────────────────────────────────────────────────────────────────────────────
#  Jeder input()-Aufruf liefert einen String. Direkt dahinter hängen wir
#  .strip() gegen versehentliche Randleerzeichen und .lower() für einheitliche
#  Kleinschreibung.

vorname = input("Vorname: ").strip().lower()
nachname = input("Nachname: ").strip().lower()
abteilung = input("Abteilung (z. B. IT, Support, Vertrieb): ").strip().lower()


# ──────────────────────────────────────────────────────────────────────────────
#  2 · WIR SETZEN DIE E-MAIL-ADRESSE NACH DEM FIRMENMUSTER ZUSAMMEN
# ──────────────────────────────────────────────────────────────────────────────
#  Der f-String verbindet Vorname, Punkt, Nachname, Bindestrich, Abteilung und
#  die feste Firmendomain zu einer einzigen, sauber formatierten Adresse.

email = f"{vorname}.{nachname}-{abteilung}@beispiel-gmbh.de"

print("Generierte E-Mail-Adresse:", email)


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Eingabebereinigung (Normalisierung):
#     Benutzereingaben enthalten oft Großbuchstaben oder Randleerzeichen. Mit
#     .strip().lower() werden Daten direkt beim Einlesen standardisiert.
#
#  2. Methodenverkettung (Method Chaining):
#     Weil .strip() wieder einen String zurückgibt, kann direkt im selben
#     Ausdruck .lower() auf das Zwischenergebnis angewendet werden.
#
#  3. Lesbare Textmontage mit f-Strings:
#     f-Strings ersetzen umständliches Zusammensetzen mit "+" und machen feste
#     Zeichenmuster (wie E-Mail-Adressen) sofort auf einen Blick erkennbar.
#
# ══════════════════════════════════════════════════════════════════════════════
