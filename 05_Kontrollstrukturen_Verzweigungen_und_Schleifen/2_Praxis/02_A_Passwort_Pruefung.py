"""Kapitel 05 – Praxis 2: Passwort-Prüfung mit Wiederholungsschleife."""

SONDERZEICHEN = "!@#$%^&*()"

# Lösung 1: Endlosschleife mit break und kompakten any()-Prüfungen
while True:
    passwort = input("Bitte ein sicheres Passwort eingeben: ")

    lang_genug = len(passwort) >= 8
    hat_gross = any(zeichen.isupper() for zeichen in passwort)
    hat_zahl = any(zeichen.isdigit() for zeichen in passwort)
    hat_sonder = any(zeichen in SONDERZEICHEN for zeichen in passwort)

    if lang_genug and hat_gross and hat_zahl and hat_sonder:
        print("Passwort akzeptiert!")
        break

    # Fehlende Kriterien gezielt zurückmelden
    print("Passwort erfüllt nicht alle Regeln:")
    if not lang_genug:
        print(" - Mindestens 8 Zeichen nötig.")
    if not hat_gross:
        print(" - Mindestens ein Großbuchstabe nötig.")
    if not hat_zahl:
        print(" - Mindestens eine Zahl nötig.")
    if not hat_sonder:
        print(f" - Mindestens ein Sonderzeichen aus {SONDERZEICHEN} nötig.")


# Lösung 2 (Alternative): Flag-Variable und manuelle for-Schleife statt any()
def passwort_pruefung_alternative():
    sonderzeichen = "!@#$%^&*()"
    beenden = True

    while beenden:
        pw = input("Bitte ein sicheres Passwort eingeben: ")

        lang_genug = len(pw) >= 8
        hat_grossbuchstabe = False
        hat_zahl = False
        hat_sonderzeichen = False

        # Jedes Zeichen einzeln prüfen und passende Flag-Variablen setzen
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
