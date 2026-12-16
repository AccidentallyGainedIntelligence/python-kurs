"""Kapitel 06 – Übungsaufgaben mit Doctests (Schleifen und Bedingungen). (Slim)."""


def sum_up_to(n):
    """Berechnet die Summe aller ganzen Zahlen von 1 bis einschließlich n.

    >>> sum_up_to(5)
    15
    >>> sum_up_to(1)
    1
    >>> sum_up_to(0)
    0
    """
    total = 0
    i = 1
    while i <= n:
        total += i
        i += 1
    return total


def count_char(text, char):
    """Zählt, wie häufig das Zeichen char exakt im übergebenen Text erscheint.

    >>> count_char("Programmieren", "r")
    3
    >>> count_char("Python", "z")
    0
    >>> count_char("BbB", "b")
    1
    """
    count = 0
    for c in text:
        if c == char:
            count += 1
    return count


def matrix_sum(matrix):
    """Addiert sämtliche Zahlen innerhalb einer zweidimensionalen Liste (Matrix).

    >>> matrix_sum([[2, 3], [4, 5]])
    14
    >>> matrix_sum([[7]])
    7
    >>> matrix_sum([[], [3, -3], []])
    0
    """
    total = 0
    for row in matrix:
        for value in row:
            total += value
    return total


def any_true(a, b):
    """Gibt True zurück, sobald mindestens einer der beiden Wahrheitswerte True ist.

    >>> any_true(True, False)
    True
    >>> any_true(False, False)
    False
    >>> any_true(True, True)
    True
    """
    return bool(a or b)


def get_sign(number):
    """Bestimmt das Vorzeichen einer Zahl als Text: "positiv", "negativ" oder "null".

    >>> get_sign(9)
    'positiv'
    >>> get_sign(-7)
    'negativ'
    >>> get_sign(0)
    'null'
    """
    if number > 0:
        return "positiv"
    elif number < 0:
        return "negativ"
    else:
        return "null"


def login_check(user, pwd):
    """Prüft Benutzername und Passwort über verschachtelte Bedingungen.

    >>> login_check('admin', 'secret')
    'Zugriff'
    >>> login_check('admin', 'falsch')
    'Fehler'
    >>> login_check("gast", "secret")
    'Fehler'
    """
    if user == "admin":
        if pwd == "secret":
            return "Zugriff"
    return "Fehler"


if __name__ == "__main__":
    import doctest

    result = doctest.testmod(verbose=True)
    print(f"\nErgebnis: {result.attempted} Tests ausgeführt, {result.failed} fehlgeschlagen.")
