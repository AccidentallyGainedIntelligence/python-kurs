"""Kapitel 06 – Übungsaufgaben mit Doctests (Schleifen und Bedingungen).

Ausführen in VS Code oder im Terminal startet automatisch alle Doctests.
"""


# Übung 1: While-Schleife Summe
def sum_up_to(n):
    """Berechnet die Summe aller ganzen Zahlen von 1 bis einschließlich n.

    >>> sum_up_to(5)
    15
    >>> sum_up_to(1)
    1
    >>> sum_up_to(0)
    0
    """
    # Praxisbeispiel: Eine while-Schleife mit laufender Summe wird z. B. in Abrechnungsprogrammen oder Tilgungsrechnern genutzt, um Beiträge über eine variable Anzahl an Monaten aufzusummieren.
    # Startwert für die laufende Summe: vor dem Addieren ist das Ergebnis 0.
    total = 0
    # Zählvariable i startet bei 1, weil ab 1 addiert werden soll.
    i = 1
    # Eine while-Schleife wiederholt den eingerückten Block, solange die Bedingung i <= n wahr ist.
    # Bei n = 0 ist 1 <= 0 sofort falsch; die Schleife läuft gar nicht und die Funktion gibt 0 zurück.
    while i <= n:
        # total += i ist die Kurzform für total = total + i (aktuelle Zahl zur Summe addieren).
        total += i
        # Zählvariable i um 1 erhöhen, damit die Schleife vorankommt und nicht endlos läuft.
        i += 1
    # return beendet die Funktion und gibt das berechnete Endergebnis zurück.
    return total


# Übung 2: For-Schleife Zählen
def count_char(text, char):
    """Zählt, wie häufig das Zeichen char exakt im übergebenen Text erscheint.

    >>> count_char("Programmieren", "r")
    3
    >>> count_char("Python", "z")
    0
    >>> count_char("BbB", "b")
    1
    """
    # Praxisbeispiel: Die Textsuche (Strg+F / Cmd+F) in Word oder im Browser und Passwort-Prüfungen (z. B. Anzahl von Ziffern oder Sonderzeichen) prüfen einen Text Zeichen für Zeichen.
    # Zähler startet bei 0, weil noch kein passendes Zeichen gefunden wurde.
    count = 0
    # Eine for-Schleife über einen String (Zeichenkette) geht jedes einzelne Zeichen der Reihe nach durch.
    # Bei jedem Durchlauf enthält die Variable c das aktuelle Zeichen.
    for c in text:
        # == prüft auf exakte Gleichheit inklusive Groß- und Kleinschreibung ("A" ist nicht gleich "a").
        if c == char:
            # Treffer gefunden: Zähler um 1 erhöhen (Kurzform für count = count + 1).
            count += 1
    # Nach dem Prüfen aller Zeichen wird die Gesamtanzahl zurückgegeben.
    return count


# Übung 3: Verschachtelte Schleifen
def matrix_sum(matrix):
    """Addiert sämtliche Zahlen innerhalb einer zweidimensionalen Liste (Matrix).

    >>> matrix_sum([[2, 3], [4, 5]])
    14
    >>> matrix_sum([[7]])
    7
    >>> matrix_sum([[], [3, -3], []])
    0
    """
    # Praxisbeispiel: In Excel-Tabellen, Lagerbestandslisten (Regal x Fach) oder Pixelbildern laufen verschachtelte Schleifen über jede Zeile und Spalte, um Gesamtwerte zu berechnen.
    # Startwert für die Gesamtsumme aller Zahlen in der 2D-Liste (Matrix).
    total = 0
    # Äußere Schleife: geht nacheinander jede Zeile (innere Liste) der Matrix durch.
    for row in matrix:
        # Innere Schleife: geht jede einzelne Zahl (value) in der aktuellen Zeile durch.
        # Ist eine Zeile leer (wie []), wird die innere Schleife einfach übersprungen.
        for value in row:
            # Addiert die aktuelle Zahl zur Gesamtsumme.
            total += value
    # Gibt die berechnete Gesamtsumme aller Elemente zurück.
    return total


# Übung 4: Logisches ODER
def any_true(a, b):
    """Gibt True zurück, sobald mindestens einer der beiden Wahrheitswerte True ist.

    >>> any_true(True, False)
    True
    >>> any_true(False, False)
    False
    >>> any_true(True, True)
    True
    """
    # Praxisbeispiel: Ein logisches ODER (or) prüft z. B. beim Online-Checkout oder in Zutrittssystemen, ob mindestens eine Bedingung erfüllt ist (Rabattcode gültig ODER Stammkunde; Karte gültig ODER Fingerabdruck erkannt).
    # Der logische Operator "or" (ODER) prüft beide Werte:
    # Sobald mindestens einer der beiden Werte wahr (True) ist, ergibt der Ausdruck einen wahren Wert.
    # bool(...) stellt sicher, dass das Ergebnis immer ein sauberer Boolean (Wahrheitswert: True oder False) ist.
    return bool(a or b)


# Übung 5: Vorzeichen bestimmen
def get_sign(number):
    """Bestimmt das Vorzeichen einer Zahl als Text: "positiv", "negativ" oder "null".

    >>> get_sign(9)
    'positiv'
    >>> get_sign(-7)
    'negativ'
    >>> get_sign(0)
    'null'
    """
    # Praxisbeispiel: Eine Banking-App nutzt diese Dreiteilung (if / elif / else), um Kontostände oder Kursänderungen farblich zu markieren: positiv (grün), negativ (rot) oder 0 (neutral).
    # if prüft die erste Bedingung: Ist die Zahl größer als 0?
    if number > 0:
        return "positiv"
    # elif ("else if", sonst wenn) wird nur geprüft, wenn die vorherige Bedingung falsch war.
    elif number < 0:
        return "negativ"
    # else greift in allen übrigen Fällen (hier bleibt nur number == 0 übrig).
    else:
        return "null"


# Übung 6: Verschachtelte Bedingungen
def login_check(user, pwd):
    """Prüft Benutzername und Passwort über verschachtelte Bedingungen.

    >>> login_check('admin', 'secret')
    'Zugriff'
    >>> login_check('admin', 'falsch')
    'Fehler'
    >>> login_check("gast", "secret")
    'Fehler'
    """
    # Praxisbeispiel: Jede Webseite und App prüft bei der Anmeldung (Login) schrittweise zuerst, ob das Benutzerkonto existiert, und erst danach, ob das eingegebene Passwort zu diesem Konto passt.
    # Äußere Bedingung: Prüft zuerst, ob der Benutzername exakt "admin" lautet.
    if user == "admin":
        # Innere (verschachtelte) Bedingung: Wird nur erreicht, wenn der Benutzername stimmt.
        # Prüft anschließend, ob das Passwort exakt "secret" lautet.
        if pwd == "secret":
            # Nur wenn beide Bedingungen erfüllt sind, wird sofort "Zugriff" zurückgegeben.
            return "Zugriff"
    # Wenn entweder der Benutzername oder das Passwort nicht stimmt, landet das Programm hier.
    return "Fehler"


# Dieser Block läuft nur, wenn die Datei direkt gestartet wird (nicht beim Importieren in eine andere Datei).
if __name__ == "__main__":
    # Das eingebaute Modul doctest liest die Beispiele mit ">>>" aus den Docstrings oben
    # und prüft automatisch, ob die Funktionen genau die erwarteten Ergebnisse zurückgeben.
    import doctest

    # testmod(verbose=True) führt alle Tests dieser Datei aus und zeigt jeden einzelnen Test im Detail an.
    result = doctest.testmod(verbose=True)
    # f-String gibt am Ende eine kurze Zusammenfassung aus (Anzahl ausgeführter und fehlgeschlagener Tests).
    print(f"\nErgebnis: {result.attempted} Tests ausgeführt, {result.failed} fehlgeschlagen.")
