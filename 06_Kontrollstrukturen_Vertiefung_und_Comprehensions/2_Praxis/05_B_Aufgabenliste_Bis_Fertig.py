"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 06 · PRAXIS 5
  Interaktive Aufgabenliste sammeln bis zum Stopp-Wort "Fertig"
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Einträge in einer offenen while-True-Schleife sammeln, bis ein
     Abbruchwort ("Fertig", egal ob groß oder klein) eingegeben wird.
  2. Leere Eingaben elegant über Truthy/Falsy ("if not eintrag:") abweisen.
  3. Die fertige Liste mit enumerate(..., start=1) sauber nummeriert ausgeben.

Stell dir vor, wir bauen eine kleine To-Do-App im Terminal: Solange neue Punkte
eingegeben werden, hängen wir sie an unsere Liste an. Drückt jemand versehentlich
nur auf Enter, überspringen wir die leere Eingabe – erst beim Wort "Fertig"
drucken wir die vollständige, nummerierte Liste aus.

Der Ablauf pro Eingabe:

  input().strip()
     ├── == "fertig" (klein) ──▶ break (Eingabe beendet)
     ├── leer ("")           ──▶ continue (überspringen)
     └── sonst               ──▶ aufgaben.append(eintrag)

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  if not     │ Nutzt Truthy/Falsy: Ein leerer String "" gilt als False, daher
  eintrag:   │ erkennt "if not eintrag:" leere Eingaben sofort ohne len() == 0.

  .append()  │ Hängt eine neue, gültige Aufgabe ans Ende der Liste aufgaben an.

  enumerate()│ Eingebaute Funktion, die zu jedem Listenelement automatisch eine
             │ laufende Nummer liefert – mit start=1 zählt sie ab 1 statt ab 0.
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR SAMMELN ALLE AUFGABEN IN EINER OFFENEN EINGABESCHLEIFE
# ──────────────────────────────────────────────────────────────────────────────
#  Mit .strip() entfernen wir Randleerzeichen, mit .lower() akzeptieren wir
#  "Fertig", "fertig" und "FERTIG" gleichermaßen als Stopp-Befehl. Leere Zeilen
#  (nur Enter) fangen wir mit "if not eintrag:" ab, bevor sie in der Liste landen.

aufgaben = []

print("Gib deine Aufgaben nacheinander ein (tippe 'Fertig' zum Beenden):")

while True:
    eintrag = input("Neue Aufgabe: ").strip()

    if eintrag.lower() == "fertig":
        break

    if not eintrag:
        print("Leere Eingabe übersprungen.")
        continue

    aufgaben.append(eintrag)


# ──────────────────────────────────────────────────────────────────────────────
#  2 · WIR GEBEN DIE GESAMMELTE LISTE NUMMERIERT AUS
# ──────────────────────────────────────────────────────────────────────────────
#  Auch hier nutzen wir Truthy/Falsy: "if aufgaben:" ist nur dann True, wenn
#  mindestens eine Aufgabe eingetragen wurde. Mit enumerate(aufgaben, start=1)
#  bekommen wir Nummer und Aufgabentext bequem in einem Schritt.

print("\nDeine Aufgabenliste:")
if aufgaben:
    for nummer, aufgabe in enumerate(aufgaben, start=1):
        print(f"{nummer}. {aufgabe}")
else:
    print("Keine Aufgaben eingetragen.")


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Sentinel-gesteuerte Schleife:
#     Ein festes Abbruchwort (Sentinel, hier "fertig") beendet eine offene
#     Eingabeschleife kontrolliert über break.
#
#  2. Idiomatische Leerheitsprüfung:
#     "if not eintrag:" und "if aufgaben:" nutzen die eingebaute Truthy-/Falsy-
#     Auswertung für Strings und Listen.
#
#  3. Nummerierte Iteration mit enumerate():
#     enumerate(liste, start=1) liefert (nummer, element)-Paare und erspart
#     eine manuelle Zählvariable für nummerierte Ausgaben.
#
# ══════════════════════════════════════════════════════════════════════════════
