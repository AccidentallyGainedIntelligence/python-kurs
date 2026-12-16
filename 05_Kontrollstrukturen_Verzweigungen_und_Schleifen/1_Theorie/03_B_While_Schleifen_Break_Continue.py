"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 05 · THEORIE 3
  Bedingte Wiederholungen mit while sowie gezieltes Steuern mit break/continue
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Verstehen, wann wir eine while-Schleife statt einer for-Schleife nutzen
     und wie wir Endlosschleifen vermeiden.
  2. Mit continue einzelne Durchläufe sauber überspringen.
  3. Mit break eine Schleife sofort beenden, sobald unser Ziel erreicht ist.

Manchmal wissen wir vorab gar nicht, wie viele Runden ein Programm drehen
muss – etwa bei einem Countdown, einer Benutzereingabe oder einer Suche in
einer langen Liste. Dafür brauchen wir while, continue und break.

Der Unterschied zwischen continue und break auf einen Blick:

  continue  ──▶ Rest der AKTUELLEN Runde überspringen, weiter mit nächster Runde
  break     ──▶ Schleife SOFORT komplett verlassen und dahinter weitermachen

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  while      │ Kopfgesteuerte Schleife: Prüft vor jedem Durchlauf eine
             │ Bedingung und wiederholt den Block, solange sie True bleibt.

  zaehler-=1 │ Kurzschreibweise für "zaehler = zaehler - 1": Verringert den
             │ aktuellen Wert um 1, damit die Bedingung irgendwann False wird.

  Modulo (%) │ Gibt den ganzzahligen Rest einer Division zurück. "zahl % 2 == 0"
             │ ist genau dann True, wenn die Zahl gerade (durch 2 teilbar) ist.

  continue   │ Sprunganweisung innerhalb einer Schleife: Bricht nur den
             │ laufenden Durchlauf ab und springt direkt zum Schleifenkopf.

  break      │ Sprunganweisung innerhalb einer Schleife: Beendet die gesamte
             │ umgebende Schleife sofort, ohne restliche Elemente zu prüfen.
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR BAUEN EINEN COUNTDOWN MIT EINER while-SCHLEIFE
# ──────────────────────────────────────────────────────────────────────────────
#  Unsere while-Schleife läuft so lange, wie zaehler größer als 0 ist.
#  Entscheidend ist die Zeile "zaehler -= 1": Ohne sie bliebe zaehler für
#  immer auf 5 und das Programm hinge in einer Endlosschleife fest:
#
#    5 ──▶ 4 ──▶ 3 ──▶ 2 ──▶ 1 ──▶ 0 (Bedingung False -> Schleife endet)

zaehler = 5
print("Countdown:")
while zaehler > 0:
    print(zaehler, end=" ")
    zaehler -= 1  # wichtig, sonst entsteht eine Endlosschleife!
print("Start!")


# ──────────────────────────────────────────────────────────────────────────────
#  2 · MIT continue ÜBERSPRINGEN WIR UNGEWÜNSCHTE DURCHLÄUFE
# ──────────────────────────────────────────────────────────────────────────────
#  Jetzt wollen wir aus den Zahlen 1 bis 10 nur die ungeraden ausgeben.
#  Sobald eine Zahl gerade ist (zahl % 2 == 0), springt continue direkt zur
#  nächsten Zahl, sodass das print() darunter für diese Runde ausgelassen wird.

print("\nUngerade Zahlen von 1 bis 10 (mit continue):")
for zahl in range(1, 11):
    if zahl % 2 == 0:
        continue
    print(zahl, end=" ")
print()


# ──────────────────────────────────────────────────────────────────────────────
#  3 · MIT break STOPPEN WIR EINE SUCHE SOFORT BEIM ERSTEN TREFFER
# ──────────────────────────────────────────────────────────────────────────────
#  Wenn wir in einer Liste nach der Zahl 16 suchen, müssen wir nach dem Fund
#  die restlichen Einträge (23 und 42) nicht mehr sinnlos prüfen. Sobald z
#  gleich gesucht ist, melden wir den Treffer und verlassen die Schleife mit
#  break auf der Stelle.

zahlen = [4, 8, 15, 16, 23, 42]
gesucht = 16

print("\nSuche mit break:")
for z in zahlen:
    if z == gesucht:
        print(f"Gefunden: {z} – Schleife wird beendet.")
        break
    print(f"Geprüft: {z}")


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Kopfgesteuerte Schleife (while):
#     Die Laufbedingung wird vor jedem Durchlauf geprüft. Ist sie bereits zu
#     Beginn False, wird der Schleifenkörper kein einziges Mal ausgeführt.
#
#  2. Terminierung sicherstellen:
#     Innerhalb einer while-Schleife muss sich mindestens eine Variable der
#     Laufbedingung so verändern, dass die Schleife sicher endet (oder per
#     break abgebrochen wird).
#
#  3. Gezielte Ablaufsteuerung mit continue und break:
#     continue überspringt den restlichen Code des aktuellen Schleifendurchlaufs;
#     break terminiert die Schleife sofort vollständig.
#
# ══════════════════════════════════════════════════════════════════════════════
