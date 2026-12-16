"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 06 · PRAXIS 6
  Robuste Primzahlprüfung für eine einzelne Ganzzahl mit try/except/else
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Eine Benutzereingabe mit try/except/else sauber gegen Texteingaben
     absichern, sodass die Rechenlogik nur bei gültiger Ganzzahl läuft.
  2. Den Sonderfall zahl < 2 abfangen und alle größeren Zahlen effizient bis
     zur Quadratwurzel prüfen.

Stell dir vor, wir prüfen für ein kleines Mathe-Tool oder einen
Verschlüsselungstest, ob eine einzelne Zahl eine Primzahl ist. Zuerst fangen
wir Tippfehler wie "abc" ab – erst wenn wirklich eine ganze Zahl vorliegt,
startet unsere optimierte Teilersuche.

So verzweigt unsere Prüfung Schritt für Schritt:

  eingabe ──▶ int(eingabe) ──(ValueError)──▶ Fehlermeldung
                   │ gültige Zahl (else)
                   ▼
              zahl < 2 ? ──(ja)──▶ ist_prim = False
                   │ nein
                   ▼
          Teiler 2..√zahl prüfen ──(Fund)──▶ ist_prim = False & break

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  try/except │ Fehlerbehandlung mit sauberem Erfolgszweig: Der else-Block läuft
  /else      │ ausschließlich dann, wenn im try-Block KEIN Fehler auftrat.

  zahl**0.5  │ Berechnet die Quadratwurzel der Zahl. Alle echten Teiler-Paare
             │ haben mindestens einen Partner kleiner oder gleich dieser Grenze.

  break      │ Stoppt die Teilersuche sofort beim ersten gefundenen Teiler,
             │ weil das Ergebnis (keine Primzahl) damit feststeht.
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR LESEN DIE EINGABE EIN UND PRÜFEN SIE PER try / except / else
# ──────────────────────────────────────────────────────────────────────────────
#  Im try-Block steht bewusst nur die eine riskante Zeile int(eingabe).
#  Gelingt die Umwandlung, startet der else-Block: Zahlen unter 2 sind nie
#  Primzahlen; ab 2 testen wir Teiler bis einschließlich zur Quadratwurzel.

eingabe = input("Bitte eine ganze Zahl eingeben: ").strip()

try:
    zahl = int(eingabe)
except ValueError:
    print("Ungültige Eingabe – bitte eine ganze Zahl eingeben.")
else:
    if zahl < 2:
        ist_prim = False
    else:
        ist_prim = True
        for teiler in range(2, int(zahl ** 0.5) + 1):
            if zahl % teiler == 0:
                ist_prim = False
                break

    if ist_prim:
        print(f"{zahl} ist eine Primzahl.")
    else:
        print(f"{zahl} ist KEINE Primzahl.")


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Minimaler try-Block mit else:
#     In den try-Block gehört nur der tatsächlich fehleranfällige Aufruf
#     (int(eingabe)); die weitere Verarbeitung gehört sauber in den else-Block.
#
#  2. Mathematische Sonderfälle abdecken:
#     Negative Zahlen, 0 und 1 sind per Definition keine Primzahlen und werden
#     über "if zahl < 2:" sofort ausgeschlossen.
#
#  3. Effiziente Teilersuche:
#     Durch die Obergrenze int(zahl ** 0.5) + 1 und break beim ersten Teiler
#     bleibt die Prüfung auch für große Zahlen schnell.
#
# ══════════════════════════════════════════════════════════════════════════════
