"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 06 · PRAXIS 4
  Kopfrechenaufgabe mit maximal 5 Versuchen und Schleifen-else
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Eine begrenzte Versuchsanzahl (wie bei einer PIN-Eingabe) sauber mit
     for und range(1, max_versuche + 1) steuern.
  2. Mit try/except Texteingaben abfangen, ohne das Programm abstürzen zu lassen.
  3. Das Schleifen-else praxisnah einsetzen: Nur wenn kein Versuch zum Treffer
     (break) führte, erscheint automatisch die Verlustmeldung.

Stell dir vor, ein Nutzer hat genau 5 Versuche für eine PIN oder eine
Rechenaufgabe. Schafft er es im 2. Versuch, bricht break die Schleife ab und
der Verlust-Text im else-Block wird gar nicht erst ausgeführt. Sind alle 5
Versuche erfolglos vorbei, greift genau dieser else-Block.

So steuert unsere for/else-Schleife das Spielende:

  Versuch 1..5 ──▶ Antwort richtig? ──(ja)──▶ Gratulation + break (else entfällt)
                         │ nein
                         ▼
               Alle 5 Versuche vorbei ──▶ for-else: "Alle 5 Versuche aufgebraucht!"

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  max_versuche│ Obergrenze als Variable statt fest im Code versteckt – wenn wir
              │ später 3 statt 5 Versuche wollen, ändern wir nur diese eine Zeile.

  for...else  │ Python-Konstrukt: Der else-Zweig hinter der Schleife läuft nur,
              │ wenn die Schleife vollständig ohne break durchgelaufen ist.

  ValueError  │ Fehlertyp bei ungültigem int(eingabe). Durch continue zählt der
              │ fehlerhafte Versuch mit, ohne das Programm zu beenden.
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR LEGEN AUFGABE, LÖSUNG UND VERSUCHSLIMIT FEST
# ──────────────────────────────────────────────────────────────────────────────

zahl_1 = 9
zahl_2 = 6
richtiges_ergebnis = zahl_1 * zahl_2
max_versuche = 5

print(f"Löse die Aufgabe: Was ergibt {zahl_1} * {zahl_2}?")


# ──────────────────────────────────────────────────────────────────────────────
#  2 · WIR ZÄHLEN BIS ZU 5 VERSUCHE UND REAGIEREN AUF TREFFER ODER LIMIT
# ──────────────────────────────────────────────────────────────────────────────
#  In jeder Runde prüfen wir zuerst per try/except, ob überhaupt eine ganze
#  Zahl eingegeben wurde. Passt die Antwort, gratulieren wir und verlassen die
#  Schleife per break. Andernfalls zeigen wir die verbleibenden Versuche an.
#  Läuft die Schleife ohne break durch, greift am Ende sauber der else-Zweig.

for versuch in range(1, max_versuche + 1):
    eingabe = input(f"Versuch {versuch}/{max_versuche} – deine Antwort: ").strip()

    try:
        antwort = int(eingabe)
    except ValueError:
        print("Ungültige Eingabe (keine ganze Zahl) – dieser Versuch zählt als Fehler.")
        continue

    if antwort == richtiges_ergebnis:
        print(f"Super! {richtiges_ergebnis} ist richtig – gewonnen in Versuch {versuch}!")
        break
    else:
        verbleibend = max_versuche - versuch
        if verbleibend > 0:
            print(f"Leider falsch. Du hast noch {verbleibend} Versuch(e).")
else:
    print(f"Alle {max_versuche} Versuche aufgebraucht – du hast verloren! Lösung war {richtiges_ergebnis}.")


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Begrenzte Versuche mit for statt while:
#     Steht die maximale Versuchszahl vorab fest, ist for mit range(1, n + 1)
#     übersichtlicher und schützt automatisch vor Endlosschleifen.
#
#  2. Elegante Verlustprüfung über for-else:
#     Der else-Block der Schleife spart eine zusätzliche Flag-Variable wie
#     "gewonnen = False", weil er exakt im "kein break"-Fall ausgeführt wird.
#
#  3. Konfigurierbarkeit durch Variablen:
#     Werte wie max_versuche zentral in einer Variable abzulegen, verhindert
#     widersprüchliche Zahlen an verschiedenen Stellen im Code.
#
# ══════════════════════════════════════════════════════════════════════════════
