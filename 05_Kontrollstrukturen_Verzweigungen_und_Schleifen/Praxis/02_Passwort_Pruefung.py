"""
Kapitel 05 – Praxisaufgabe: Passwort-Prüfung mit Wiederholungsschleife.

Aufgabe:
Solange ein Passwort abfragen, bis alle vier Sicherheitskriterien erfüllt sind:
- Mindestens 8 Zeichen Länge
- Mindestens ein Großbuchstabe
- Mindestens eine Ziffer
- Mindestens ein Sonderzeichen aus !@#$%^&*()
Fehlende Kriterien sollen direkt zurückgemeldet werden.
"""

# Praxisbeispiel: Eingabevalidierung im Registrierungsformular einer Webseite, einer Banking-App oder beim
# Anlegen eines Benutzerkontos. Das System prüft alle Sicherheitsregeln einzeln, weist schwache Eingaben ab
# und meldet der Benutzerin bzw. dem Benutzer genau, welche Anforderung noch fehlt.

# Konstante (in Großbuchstaben geschrieben): Alle erlaubten Sonderzeichen als String.
SONDERZEICHEN = "!@#$%^&*()"

# --- Lösung 1: Endlosschleife mit break und any() ---
# "while True" läuft so lange immer wieder, bis die Schleife innen per "break" beendet wird.
while True:
    # input(...) liest die Benutzereingabe als Text (String) ein.
    passwort = input("Bitte ein sicheres Passwort eingeben: ")

    # Jede der vier Regeln wird als Wahrheitswert (Boolean: True oder False) gespeichert:
    # 1. len(passwort) zählt alle Zeichen; >= 8 prüft, ob mindestens 8 Zeichen vorhanden sind.
    lang_genug = len(passwort) >= 8
    # 2. any(...) prüft jedes Zeichen einzeln und gibt True zurück, sobald mindestens ein Zeichen passt.
    #    zeichen.isupper() ist True bei einem Großbuchstaben (z. B. "A").
    hat_gross = any(zeichen.isupper() for zeichen in passwort)
    # 3. zeichen.isdigit() ist True bei einer Ziffer (0 bis 9).
    hat_zahl = any(zeichen.isdigit() for zeichen in passwort)
    # 4. "zeichen in SONDERZEICHEN" ist True, wenn das Zeichen im String SONDERZEICHEN vorkommt.
    hat_sonder = any(zeichen in SONDERZEICHEN for zeichen in passwort)

    # Nur wenn alle vier Bedingungen gleichzeitig True sind (and), wird das Passwort akzeptiert.
    if lang_genug and hat_gross and hat_zahl and hat_sonder:
        print("Passwort akzeptiert!")
        # break verlässt die while-Schleife sofort.
        break

    # Wenn mindestens eine Regel verletzt ist, werden gezielt die fehlenden Anforderungen ausgegeben.
    print("Passwort erfüllt nicht alle Regeln:")
    if not lang_genug:
        print(" - Mindestens 8 Zeichen nötig.")
    if not hat_gross:
        print(" - Mindestens ein Großbuchstabe nötig.")
    if not hat_zahl:
        print(" - Mindestens eine Zahl nötig.")
    if not hat_sonder:
        print(f" - Mindestens ein Sonderzeichen aus {SONDERZEICHEN} nötig.")


# --- Lösung 2 (Alternative): Flag-Variable + manuelle for-Schleife statt any() ---
# Diese Variante steckt in einer Funktion (def ...), damit sie beim normalen Ausführen nicht automatisch
# ein zweites Mal nach einem Passwort fragt. Sie zeigt denselben Ablauf ohne die Kurzform any():
def passwort_pruefung_alternative():
    sonderzeichen = "!@#$%^&*()"
    # Flag-Variable (Steuer-Wahrheitswert): Solange 'beenden' True ist, läuft die while-Schleife weiter.
    # Sobald ein gültiges Passwort eingegeben wurde, wird 'beenden' auf False gesetzt (statt break).
    beenden = True

    while beenden:
        pw = input("Bitte ein sicheres Passwort eingeben: ")

        # Vor jeder neuen Prüfung alle Prüfergebnisse zurücksetzen:
        # Die Länge lässt sich direkt prüfen; die anderen drei starten mit False (noch nicht gefunden).
        lang_genug = len(pw) >= 8
        hat_grossbuchstabe = False
        hat_zahl = False
        hat_sonderzeichen = False

        # Statt drei separaten any()-Aufrufen geht eine einzige for-Schleife Zeichen für Zeichen durch pw.
        # Sobald eine Eigenschaft erkannt wird, schaltet die zugehörige Flag-Variable auf True um.
        for zeichen in pw:
            if zeichen.isupper():
                hat_grossbuchstabe = True
            elif zeichen.isdigit():
                hat_zahl = True
            elif zeichen in sonderzeichen:
                hat_sonderzeichen = True

        # Gesamtergebnis prüfen: Alle vier Wahrheitswerte müssen True sein.
        if lang_genug and hat_grossbuchstabe and hat_zahl and hat_sonderzeichen:
            print("Passwort akzeptiert.")
            # Flag-Variable auf False setzen -> beim nächsten Schleifenkopf endet while beenden regulär.
            beenden = False
        else:
            # Genau melden, welche Regeln noch nicht erfüllt sind.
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

