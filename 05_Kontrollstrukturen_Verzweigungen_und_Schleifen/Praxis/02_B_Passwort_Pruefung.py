"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 05 · PRAXIS 2
  Sichere Passwort-Prüfung mit Wiederholungsschleife und Rückmeldung
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Benutzereingaben so lange wiederholt abfragen, bis alle vier
     Sicherheitskriterien gleichzeitig erfüllt sind.
  2. Mit any() und String-Methoden (.isupper(), .isdigit()) kompakte
     Regelprüfungen schreiben und fehlende Regeln einzeln zurückmelden.
  3. Eine klassische Alternative mit Flag-Variable und for-Schleife kennenlernen.

Stell dir vor, wir bauen das Registrierungsformular einer Web-Anwendung.
Wenn jemand ein zu schwaches Passwort eintippt, darf das Programm nicht
einfach abstürzen oder still abbrechen – es fragt erneut nach und sagt genau,
welche Regel noch nicht erfüllt ist.

So läuft jede Eingaberunde ab:

  ┌───────────────────────┐
  │ Passwort einlesen     │
  └──────────┬────────────┘
             ▼
  ┌───────────────────────┐   alle 4 True   ┌───────────────────────┐
  │ 4 Regeln einzeln      ├────────────────▶│ Akzeptiert & break!   │
  │ prüfen (True/False)   │                 └───────────────────────┘
  └──────────┬────────────┘
             │ mindestens 1 False
             ▼
  ┌───────────────────────┐
  │ Fehlende Regeln nennen│──▶ nächste Runde
  └───────────────────────┘

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  Konstante  │ Ein fester Wert, der im Programm unverändert bleibt. Per
             │ Konvention schreiben wir den Namen komplett groß (SONDERZEICHEN).

  while True │ Eine Schleife ohne vorab bekannte Rundenzahl. Sie läuft so lange
             │ weiter, bis wir sie innen gezielt per break verlassen.

  any(...)   │ Eingebaute Funktion: Prüft eine Reihe von Bedingungen und gibt
             │ sofort True zurück, sobald mindestens ein Element passt.

  .isupper() │ String-Methode: Gibt True zurück, wenn ein Zeichen ein
             │ Großbuchstabe ist (analog prüft .isdigit() auf Ziffern 0–9).

  Flag       │ Eine Steuervariable vom Typ Boolean (True/False), die sich
             │ merkt, ob eine Bedingung bereits eingetreten ist oder nicht.
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR LEGEN DIE ERLAUBTEN SONDERZEICHEN ALS KONSTANTE FEST
# ──────────────────────────────────────────────────────────────────────────────
#  Alle zulässigen Sonderzeichen stehen zentral an einer einzigen Stelle.
#  Wenn sich die Sicherheitsrichtlinie später ändert, passen wir nur diese Zeile an.

SONDERZEICHEN = "!@#$%^&*()"


# ──────────────────────────────────────────────────────────────────────────────
#  2 · LÖSUNG 1: SCHLEIFE MIT break UND KOMPAKTEN any()-PRÜFUNGEN
# ──────────────────────────────────────────────────────────────────────────────
#  In jeder Runde lesen wir das Passwort ein und werten alle vier Regeln als
#  eigene Wahrheitswerte (True oder False) aus. Erst wenn alle vier mit "and"
#  zusammen True ergeben, beenden wir die Schleife per break. Andernfalls
#  zeigen wir mit separaten if-Abfragen genau an, was noch fehlt.

while True:
    passwort = input("Bitte ein sicheres Passwort eingeben: ")

    lang_genug = len(passwort) >= 8
    hat_gross = any(zeichen.isupper() for zeichen in passwort)
    hat_zahl = any(zeichen.isdigit() for zeichen in passwort)
    hat_sonder = any(zeichen in SONDERZEICHEN for zeichen in passwort)

    if lang_genug and hat_gross and hat_zahl and hat_sonder:
        print("Passwort akzeptiert!")
        break

    print("Passwort erfüllt nicht alle Regeln:")
    if not lang_genug:
        print(" - Mindestens 8 Zeichen nötig.")
    if not hat_gross:
        print(" - Mindestens ein Großbuchstabe nötig.")
    if not hat_zahl:
        print(" - Mindestens eine Zahl nötig.")
    if not hat_sonder:
        print(f" - Mindestens ein Sonderzeichen aus {SONDERZEICHEN} nötig.")


# ──────────────────────────────────────────────────────────────────────────────
#  3 · LÖSUNG 2 (ALTERNATIVE): FLAG-VARIABLEN UND MANUELLE for-SCHLEIFE
# ──────────────────────────────────────────────────────────────────────────────
#  Diese Variante steckt in einer eigenen Funktion (def ...), damit das
#  Programm beim normalen Start nicht sofort ein zweites Passwort abfragt.
#  Sie löst dieselbe Aufgabe ohne any() und ohne break: Eine Flag-Variable
#  "beenden" steuert die while-Schleife, und eine einzelne for-Schleife
#  schaltet die drei Merk-Flags beim ersten passenden Zeichen auf True.

def passwort_pruefung_alternative():
    sonderzeichen = "!@#$%^&*()"
    beenden = True

    while beenden:
        pw = input("Bitte ein sicheres Passwort eingeben: ")

        lang_genug = len(pw) >= 8
        hat_grossbuchstabe = False
        hat_zahl = False
        hat_sonderzeichen = False

        for zeichen in pw:
            if zeichen.isupper():
                hat_grossbuchstabe = True
            elif zeichen.isdigit():
                hat_zahl = True
            elif zeichen in sonderzeichen:
                hat_sonderzeichen = True

        if lang_genug and hat_grossbuchstabe and hat_zahl and hat_sonderzeichen:
            print("Passwort akzeptiert.")
            beenden = False
        else:
            print("Passwort nicht sicher genug. Bitte erneut eingeben.")
            if not lang_genug:
                print("- Es muss mindestens 8 Zeichen lang sein.")
            if not hat_grossbuchstabe:
                print("- Es muss mindestens einen Großbuchstaben enthalten.")
            if not hat_zahl:
                print("- Es muss mindestens eine Zahl enthalten.")
            if not hat_sonderzeichen:
                print("- Es muss mindestens ein Sonderzeichen enthalten (!@#$%^&*()).")
            print()


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Eingabevalidierung mit while:
#     Für wiederholte Benutzereingaben bis zur Gültigkeit eignet sich entweder
#     "while True" mit gezieltem break oder eine boolesche Steuervariable (Flag).
#
#  2. Einzelne if-Zweige statt elif bei Mehrfach-Feedback:
#     Wenn mehrere fehlende Kriterien gleichzeitig gemeldet werden sollen,
#     müssen unabhängige if-Anweisungen statt einer elif-Kette verwendet werden.
#
#  3. Kurzform any() vs. Schleifen-Flag:
#     any(...) prüft einen Generatorausdruck kurzschließend (stoppt beim ersten
#     Treffer) und ersetzt damit eine klassische Suchschleife mit Flag-Variable.
#
# ══════════════════════════════════════════════════════════════════════════════
