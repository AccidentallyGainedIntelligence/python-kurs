"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 05 · PRAXIS 6
  Gestaffelte Einkommensteuer mit if, elif und else berechnen
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Ein progressives Stufenmodell sauber als if/elif/else-Kette abbilden.
  2. Verstehen, warum jede Einkommensstufe nur für ihren eigenen Abschnitt gilt
     und nicht auf das gesamte Einkommen angewendet wird.
  3. Geldbeträge im f-String mit Tausendertrennzeichen und zwei
     Nachkommastellen formatieren.

Stell dir vor, wir programmieren einen einfachen Steuer- oder Tarif-Rechner.
Das Wichtigste bei gestaffelten Tarifen: Wenn jemand 47.000 € verdient, zahlt
die Person nicht 20 % auf die kompletten 47.000 €, sondern jede Stufe greift
nur für den Anteil innerhalb ihrer jeweiligen Spanne.

So teilen sich die vier Steuerstufen auf:

  0 € ──── 12.000 € ──── 32.000 € ──── 62.000 € ────▶ weiter
  ┌──────────┬──────────────┬──────────────┬──────────────┐
  │   0 %    │     10 %     │     20 %     │     30 %     │
  │ Freibetr.│ (max 20.000) │ (max 30.000) │ (alles drüber│
  └──────────┴──────────────┴──────────────┴──────────────┘

  Rechenprobe bei 47.000 €:
    0 % auf 12.000 €      =     0 €
   10 % auf 20.000 €      = 2.000 €
   20 % auf 15.000 € Rest = 3.000 €  ──▶ Summe: 5.000 € Steuer

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  float()    │ Wandelt eine Texteingabe in eine Gleitkommazahl (Kommazahl) um,
             │ damit auch Einkommen mit Cent-Beträgen exakt berechnet werden.

  elif-Kette │ Mehrstufige Verzweigung: Die Grenzen werden aufsteigend geprüft;
             │ sobald eine Obergrenze passt, werden alle tieferen Zweige ignoriert.

  :,.2f      │ Formatierungsangabe im f-String: Komma setzt Tausender-
             │ trennzeichen, ".2f" rundet fest auf zwei Nachkommastellen.
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR LESEN DAS JAHRESEINKOMMEN ALS GLEITKOMMAZAHL EIN
# ──────────────────────────────────────────────────────────────────────────────

einkommen = float(input("Einkommen in Euro: "))


# ──────────────────────────────────────────────────────────────────────────────
#  2 · WIR PRÜFEN DIE STEUERSTUFEN AUFSTEIGEND VON UNTEN NACH OBEN
# ──────────────────────────────────────────────────────────────────────────────
#  Durch die aufsteigende Reihenfolge (<= 12000, <= 32000, <= 62000, else)
#  wissen wir in jedem elif-Zweig automatisch, dass die vorherige Grenze
#  überschritten wurde. So rechnen wir die vollen Vorstufen fest mit ein und
#  besteuern nur den übersteigenden Restbetrag mit dem höheren Satz.

if einkommen <= 12000:
    steuer = 0.0
elif einkommen <= 32000:
    steuer = (einkommen - 12000) * 0.10
elif einkommen <= 62000:
    steuer = 20000 * 0.10 + (einkommen - 32000) * 0.20
else:
    steuer = 20000 * 0.10 + 30000 * 0.20 + (einkommen - 62000) * 0.30


# ──────────────────────────────────────────────────────────────────────────────
#  3 · ZUM ABSCHLUSS GEBEN WIR EINKOMMEN UND STEUER SAUBER FORMATIERT AUS
# ──────────────────────────────────────────────────────────────────────────────

print(f"Einkommen: {einkommen:,.2f} € | Steuer: {steuer:,.2f} €")


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Reihenfolge bei Intervallprüfungen:
#     Bei gestaffelten Bereichen (<= 12000, <= 32000, <= 62000) müssen die
#     Grenzen streng geordnet geprüft werden, da der erste wahre Zweig gewinnt.
#
#  2. Progressiver Tarif vs. Pauschalprozentsatz:
#     Jede Stufe gilt nur für den Differenzbetrag innerhalb ihres Intervalls
#     (z. B. einkommen - 32000), zuzüglich der voll ausgeschöpften Vorstufen.
#
#  3. Zahlenformatierung in f-Strings:
#     Der Formatspezifizierer ",.2f" formatiert Gleitkommazahlen einheitlich
#     mit Tausendertrennzeichen und genau zwei Nachkommastellen.
#
# ══════════════════════════════════════════════════════════════════════════════
