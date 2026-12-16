"""Python Lab – Alle 111 Aufgaben (Tag 1 bis Tag 9 + 21 Challenges).

Ausführen in VS Code oder im Terminal startet automatisch alle Doctests.
"""

from collections import Counter, deque
from datetime import date
import heapq
import math
import random

import gamestats


# ==========================================================================
# Tag 1
# ==========================================================================

# 1. Algorithmischer Schritt (day1_intro_concept)
def next_step(current_step):
    """Schreibe eine Funktion next_step(current_step), die für einen Schritt
    eines einfachen Ablaufs den Nachfolger zurückgibt.

    >>> next_step("start")
    'process'
    >>> next_step("process")
    'output'
    >>> next_step("output") is None
    True
    >>> next_step("unknown") is None
    True
    """
    # Praxisbeispiel: Wie ein Bestellstatus im Online-Shop ("bestellt" -> "bezahlt" -> "versendet").
    # Ein Dictionary (Zuordnung aus Schlüssel: Wert) legt für jeden Schritt den Nachfolger fest.
    steps = {"start": "process", "process": "output"}
    # .get(schlüssel) sucht den Schlüssel und gibt den Wert zurück; fehlt der Schlüssel, liefert .get() automatisch None.
    return steps.get(current_step)

# 2. Logische Konsistenz (day1_logic_check)
def check_consistency(a, b):
    """Schreibe eine Funktion check_consistency(a, b), die True zurückgibt,
    wenn a und b beide vom Typ bool sind und beide den Wert True haben.

    >>> check_consistency(True, True)
    True
    >>> check_consistency(True, False)
    False
    >>> check_consistency(False, False)
    False
    >>> check_consistency(1, True)
    False
    >>> check_consistency(True, "yes")
    False
    """
    # Praxisbeispiel: Wie zwei Pflicht-Häkchen beim Bestellabschluss (AGB und Datenschutz beide echt aktiviert).
    # type(x) is bool prüft streng auf den Datentyp bool (1 zählt hier bewusst nicht als True); danach wird geprüft, ob beide Werte True sind.
    return type(a) is bool and type(b) is bool and a and b

# 3. Datentyp bestimmen (day1_data_type_name)
def get_type_name(value):
    """Schreibe eine Funktion get_type_name(value), die den Namen des Datentyps
    von value als String zurückgibt, also "int", "float", "str" oder
    "bool".

    >>> get_type_name(42)
    'int'
    >>> get_type_name(3.14)
    'float'
    >>> get_type_name("hallo")
    'str'
    >>> get_type_name(True)
    'bool'
    """
    # Praxisbeispiel: Wie die Typprüfung in einer Formular- oder API-Validierung, ob wirklich eine Zahl oder Text ankam.
    # type(value) ermittelt den Datentyp des Wertes; .__name__ liest dessen Namen als Text (String) aus.
    return type(value).__name__

# 4. Debug-Nachricht formatieren (day1_debug_msg)
def format_debug(module, message):
    """Schreibe eine Funktion format_debug(module, message), die aus einem
    Modulnamen und einer Nachricht einen Log-Eintrag der Form [Modul]:
    Nachricht erzeugt.

    >>> format_debug("Auth", "Login fehlgeschlagen")
    '[Auth]: Login fehlgeschlagen'
    >>> format_debug("Core", "OK")
    '[Core]: OK'
    >>> format_debug("", "")
    '[]: '
    """
    # Praxisbeispiel: Wie eine Server-Logzeile, die sofort zeigt, welches Modul eine Meldung geschrieben hat.
    # Ein f-String (beginnt mit f"...") setzt Variablen in geschweiften Klammern {} direkt in den Text ein.
    return f"[{module}]: {message}"

# 5. Grundrechenart anwenden (day1_basic_calc)
def apply_operation(op, a, b):
    """Schreibe eine Funktion apply_operation(op, a, b), die je nach
    Operationsname eine Grundrechenart auf a und b anwendet: "add"
    addiert, "sub" subtrahiert, "mul" multipliziert und "div" dividiert
    (normale Division, das Ergebnis von 8 / 2 ist also 4.0). op ist
    immer einer dieser vier Namen; a und b sind Zahlen und b ist bei div
    nicht 0.

    >>> apply_operation('add', 5, 3)
    8
    >>> apply_operation('sub', 10, 4)
    6
    >>> apply_operation('mul', 2, 3)
    6
    >>> apply_operation('div', 8, 2)
    4.0
    """
    # Praxisbeispiel: Wie die Rechenlogik hinter den vier Tasten (+, -, *, /) einer Taschenrechner-App.
    # Vergleicht den Text in op nacheinander mit den vier Rechenarten und führt die passende Rechnung aus.
    if op == "add":
        return a + b
    if op == "sub":
        return a - b
    if op == "mul":
        return a * b
    if op == "div":
        # Der einfache Schrägstrich / führt in Python immer eine Fließkomma-Division aus (z. B. 8 / 2 -> 4.0).
        return a / b
    # Falls kein bekannter Operationsname übergeben wurde, wird gezielt ein Fehler (ValueError) ausgelöst.
    raise ValueError(f"Unbekannte Operation: {op}")

# 6. Identitätsprüfung (day1_identity)
def is_same_object(a, b):
    """Schreibe eine Funktion is_same_object(a, b), die True zurückgibt, wenn a
    und b exakt dasselbe Objekt im Speicher sind, und sonst False.

    >>> x = [1, 2]
    >>> y = x
    >>> is_same_object(x, y)
    True
    >>> is_same_object([1, 2], [1, 2])
    False
    >>> is_same_object(None, None)
    True
    """
    # Praxisbeispiel: Wie eine Cache-Prüfung, ob zwei Variablen wirklich auf dasselbe Objekt im Arbeitsspeicher zeigen.
    # Der Operator 'is' prüft auf Objekt-Identität (gleiche Speicheradresse), nicht nur auf gleichen Inhalt wie '=='.
    return a is b

# 7. Sprachversion prüfen (day1_version_compare)
def check_version(major, minor):
    """Schreibe eine Funktion check_version(major, minor), die prüft, ob eine
    Python- Version mindestens 3.8 ist.

    >>> check_version(3, 10)
    True
    >>> check_version(2, 7)
    False
    >>> check_version(3, 7)
    False
    >>> check_version(3, 8)
    True
    >>> check_version(4, 0)
    True
    """
    # Praxisbeispiel: Wie ein Installer, der vor dem Setup prüft, ob mindestens die nötige Python- oder OS-Version installiert ist.
    # Tupel werden in Python Element für Element von links nach rechts verglichen: erst major, bei Gleichheit dann minor.
    return (major, minor) >= (3, 8)

# 8. Syntax-Korrektur simulieren (day1_syntax_fix)
def clean_string_input(raw):
    """Schreibe eine Funktion clean_string_input(raw), die einen Roh-Text
    bereinigt: Entferne Leerzeichen am Anfang und am Ende und wandle den
    Rest in Kleinbuchstaben um.

    >>> clean_string_input("  PYTHON  ")
    'python'
    >>> clean_string_input("")
    ''
    >>> clean_string_input("  Hello WORLD  ")
    'hello world'
    """
    # Praxisbeispiel: Wie das Bereinigen einer E-Mail-Adresse im Login-Feld von versehentlichen Leerzeichen und Großbuchstaben.
    # .strip() entfernt Leerzeichen am Anfang und Ende; .lower() wandelt danach alle Buchstaben in Kleinbuchstaben um.
    return raw.strip().lower()

# 9. Paradigma Erkennung (day1_paradigm_check)
def get_paradigm_type(name):
    """Schreibe eine Funktion get_paradigm_type(name), die den Namen eines
    Programmierparadigmas auf sein Kürzel abbildet: "Objektorientierung"
    ergibt "OOP" und "Funktionale Programmierung" ergibt "FP".

    >>> get_paradigm_type("Objektorientierung")
    'OOP'
    >>> get_paradigm_type("Funktionale Programmierung")
    'FP'
    >>> get_paradigm_type("unknown") is None
    True
    """
    # Praxisbeispiel: Wie eine Filterzuordnung in einer Kursplattform, die lange Fachbegriffe auf feste Kürzel abbildet.
    # Zuordnungstabelle (Dictionary) von ausgeschriebenem Namen zum jeweiligen Kürzel.
    mapping = {
        "Objektorientierung": "OOP",
        "Funktionale Programmierung": "FP",
    }
    # .get(name) liefert das passende Kürzel oder None, wenn der Name nicht in der Tabelle steht.
    return mapping.get(name)

# 10. Werkzeugkette (day1_tool_chain)
def build_pipeline(steps):
    """Schreibe eine Funktion build_pipeline(steps), die eine Liste von
    Werkzeugnamen zu einem einzigen String verbindet.

    >>> build_pipeline(["Editor", "Compiler", "Interpreter"])
    'Editor -> Compiler -> Interpreter'
    >>> build_pipeline([])
    ''
    >>> build_pipeline(["Editor"])
    'Editor'
    """
    # Praxisbeispiel: Wie eine CI/CD-Build-Anzeige, die Schritte wie "Build -> Test -> Deploy" lesbar verbindet.
    # .join(liste) fügt alle Strings aus der Liste zusammen und setzt das Trennzeichen " -> " genau dazwischen.
    return " -> ".join(steps)


# ==========================================================================
# Tag 2
# ==========================================================================

# 11. Python Release prüfen (day2_history_year)
def is_python_older_than(year):
    """Python wurde 1991 offiziell veröffentlicht.

    >>> is_python_older_than(1990)
    True
    >>> is_python_older_than(1991)
    False
    >>> is_python_older_than(2026)
    False
    """
    # Praxisbeispiel: Wie ein Kompatibilitätscheck, der prüft, ob ein Programm älter als ein bestimmtes Erscheinungsjahr ist.
    # Vergleicht das übergebene Jahr mit 1991 und gibt direkt den Wahrheitswert (True oder False) zurück.
    return year < 1991

# 12. Shortcut Simulation (day2_vscode_shortcut)
def simulate_shortcut(key):
    """Schreibe eine Funktion simulate_shortcut(key), die zu einem VS-Code-
    Tastenkürzel den Namen der Aktion zurückgibt: "ctrl+s" ergibt
    "Speichern" und "ctrl+c" ergibt "Kopieren".

    >>> simulate_shortcut('ctrl+s')
    'Speichern'
    >>> simulate_shortcut('ctrl+c')
    'Kopieren'
    >>> simulate_shortcut("ctrl+x") is None
    True
    """
    # Praxisbeispiel: Wie die Tastenbelegung (Keymap) in einem Editor, die ein Tastenkürzel dem passenden Befehl zuordnet.
    # Dictionary ordnet jedem unterstützten Tastenkürzel den Namen der Aktion zu.
    actions = {"ctrl+s": "Speichern", "ctrl+c": "Kopieren"}
    # .get(key) gibt die Aktion zurück oder None, falls das Tastenkürzel unbekannt ist.
    return actions.get(key)

# 13. Begrüßung generieren (day2_syntax_print)
def make_greeting(name):
    """Schreibe eine Funktion make_greeting(name), die eine Begrüßung als
    String zurückgibt (kein print!).

    >>> make_greeting("Anna")
    'Hallo, Anna!'
    >>> make_greeting("Sam")
    'Hallo, Sam!'
    >>> make_greeting("")
    'Hallo, !'
    """
    # Praxisbeispiel: Wie die personalisierte Begrüßung im Dashboard einer Web-App direkt nach dem Einloggen.
    # Ein f-String setzt den Wert von name an der Stelle {name} ein und gibt den fertigen Text zurück.
    return f"Hallo, {name}!"

# 14. Mehrwertsteuer berechnen (day2_calc_vat)
def calculate_vat(netto, rate=19):
    """Schreibe eine Funktion calculate_vat(netto, rate=19), die aus einem
    Nettobetrag den Bruttobetrag berechnet. rate ist der
    Mehrwertsteuersatz in Prozent und hat den Standardwert 19.

    >>> round(calculate_vat(100, 19), 2)
    119.0
    >>> round(calculate_vat(50, 10), 2)
    55.0
    >>> round(calculate_vat(100), 2)
    119.0
    >>> round(calculate_vat(100, 0), 2)
    100.0
    """
    # Praxisbeispiel: Wie die Kassen- oder Rechnungssoftware, die aus dem Nettopreis den Bruttopreis inklusive Mehrwertsteuer berechnet.
    # rate / 100 rechnet Prozent in einen Dezimalfaktor um (z. B. 19 -> 0.19); 1 + 0.19 = 1.19 ergibt den Bruttobetrag.
    return netto * (1 + rate / 100)

# 15. Kommentare erkennen (day2_comment_cleaner)
def is_comment(line):
    """Schreibe eine Funktion is_comment(line), die True zurückgibt, wenn eine
    Codezeile mit dem Kommentarzeichen # beginnt, sonst False.

    >>> is_comment("# Das ist ein Kommentar")
    True
    >>> is_comment("print('Hello')")
    False
    >>> is_comment("  # comment")
    False
    >>> is_comment("")
    False
    """
    # Praxisbeispiel: Wie ein Konfigurations-Parser, der auskommentierte Zeilen mit # in einer Config-Datei ignoriert.
    # .startswith("#") prüft, ob der Text ganz am Anfang (Index 0) mit dem Zeichen "#" beginnt.
    return line.startswith("#")

# 16. Restwert bestimmen (day2_arithmetic_modulo)
def get_remainder(a, b):
    """Schreibe eine Funktion get_remainder(a, b), die den Rest der
    ganzzahligen Division von a durch b zurückgibt. 10 geteilt durch 3
    hat den Rest 1, 15 geteilt durch 5 hat den Rest 0.

    >>> get_remainder(10, 3)
    1
    >>> get_remainder(15, 5)
    0
    >>> get_remainder(-7, 3)
    2
    """
    # Praxisbeispiel: Wie ein Zeit-Umrechner, der aus 130 Minuten die restlichen 10 Minuten nach vollen Stunden bestimmt.
    # Der Modulo-Operator % berechnet den Rest der ganzzahligen Division von a durch b.
    return a % b

# 17. Potenzieren (day2_power)
def power(base, exponent):
    """Schreibe eine Funktion power(base, exponent), die base hoch exponent
    berechnet. 2 hoch 3 ist 8, und jede Zahl hoch 0 ist 1.

    >>> power(2, 3)
    8
    >>> power(5, 0)
    1
    >>> power(-2, 3)
    -8
    """
    # Praxisbeispiel: Wie die Berechnung von Dateigrößen in Zweierpotenzen (z. B. 2 hoch 10 = 1024 Byte für 1 KiB).
    # Der Operator ** steht in Python für das Potenzieren (Basis hoch Exponent).
    return base ** exponent

# 18. Ganzzahlige Division (day2_floor_div)
def floor_division(a, b):
    """Schreibe eine Funktion floor_division(a, b), die a ganzzahlig durch b
    teilt, also ohne Nachkommastellen abgerundet. 7 geteilt durch 2
    ergibt 3, 10 geteilt durch 3 ergibt ebenfalls 3.

    >>> floor_division(7, 2)
    3
    >>> floor_division(10, 3)
    3
    >>> floor_division(-7, 2)
    -4
    """
    # Praxisbeispiel: Wie die Seitenberechnung (Pagination) im Webshop, wie viele volle Seiten sich mit 20 Artikeln füllen lassen.
    # Der Operator // führt eine ganzzahlige Division durch und rundet das Ergebnis immer ab (Richtung minus unendlich).
    return a // b

# 19. Ausgabe formatieren (day2_format_output)
def format_result(x, y):
    """Schreibe eine Funktion format_result(x, y), die die Addition von x und y
    als Gleichung in einem String ausgibt.

    >>> format_result(2, 3)
    '2 + 3 = 5'
    >>> format_result(-2, 5)
    '-2 + 5 = 3'
    >>> format_result(0, 0)
    '0 + 0 = 0'
    """
    # Praxisbeispiel: Wie die Rechenzeile in einer Lern-App oder im Verlauf eines Taschenrechners.
    # Im f-String können direkt Variablen ({x}, {y}) und auch Rechenausdrücke ({x + y}) ausgewertet werden.
    return f"{x} + {y} = {x + y}"

# 20. Einrückung prüfen (day2_code_indent)
def check_indentation(line):
    """In Python ist die Einrückung Teil der Syntax.

    >>> check_indentation("    print('test')")
    True
    >>> check_indentation("print('test')")
    False
    >>> check_indentation("  print(1)")
    False
    >>> check_indentation("        print(1)")
    True
    """
    # Praxisbeispiel: Wie ein Code-Linter (z. B. Flake8 oder Ruff), der prüft, ob Zeilen sauber mit 4 Leerzeichen eingerückt sind.
    # Prüft, ob die Zeile mit mindestens vier Leerzeichen am Anfang beginnt.
    return line.startswith("    ")


# ==========================================================================
# Tag 3
# ==========================================================================

# 21. Typenvergleich (day3_datatypes_check)
def are_same_type(a, b):
    """Schreibe eine Funktion are_same_type(a, b), die True zurückgibt, wenn a
    und b denselben Datentyp haben.

    >>> are_same_type(5, 10)
    True
    >>> are_same_type(5, "5")
    False
    >>> are_same_type(True, 1)
    False
    """
    # Praxisbeispiel: Wie eine Datenbank-Prüfung, ob ein neuer Wert denselben Datentyp wie der bisherige Eintrag hat.
    # type(a) is type(b) vergleicht die exakten Datentypen; bool und int gelten dabei als verschieden.
    return type(a) is type(b)

# 22. Punkt vor Strich (day3_math_ops)
def evaluate_expression(a, b, c):
    """Schreibe eine Funktion evaluate_expression(a, b, c), die den Ausdruck a
    + b * c berechnet und zurückgibt.

    >>> evaluate_expression(2, 3, 4)
    14
    >>> evaluate_expression(1, 1, 1)
    2
    >>> evaluate_expression(-2, 3, 0)
    -2
    """
    # Praxisbeispiel: Wie eine Warenkorb-Rechnung mit Versandkosten plus Stückzahl mal Einzelpreis (Punkt vor Strich).
    # Python beachtet die mathematische Operatorrangfolge: Multiplikation (*) wird vor Addition (+) ausgewertet.
    return a + b * c

# 23. NoneType Erkennung (day3_nonetype_check)
def is_none(value):
    """Schreibe eine Funktion is_none(value), die True zurückgibt, wenn der
    Wert None ist, und sonst False.

    >>> is_none(None)
    True
    >>> is_none(0)
    False
    >>> is_none(False)
    False
    """
    # Praxisbeispiel: Wie das Prüfen eines optionalen Datenbankfelds, ob noch kein Wert gespeichert wurde.
    # Prüfung auf None erfolgt in Python mit 'is None', da None ein eindeutiges Einzelobjekt ist.
    return value is None

# 24. Variablen tauschen (day3_swap_vars)
def swap(a, b):
    """Schreibe eine Funktion swap(a, b), die die beiden Werte vertauscht und
    als Tupel zurückgibt.

    >>> swap(1, 2)
    (2, 1)
    >>> swap("x", "y")
    ('y', 'x')
    >>> swap(None, 0)
    (0, None)
    """
    # Praxisbeispiel: Wie der Button in einer Übersetzungs-App, der Ausgangs- und Zielsprache direkt vertauscht.
    # Erstellt ein neues Tupel (unveränderliche Wertefolge) mit b an erster und a an zweiter Stelle.
    return (b, a)

# 25. String umkehren (day3_string_reverse)
def reverse_string(text):
    """Schreibe eine Funktion reverse_string(text), die den Text rückwärts
    zurückgibt.

    >>> reverse_string("Python")
    'nohtyP'
    >>> reverse_string("abc")
    'cba'
    >>> reverse_string("")
    ''
    """
    # Praxisbeispiel: Wie ein einfacher Palindrom-Check oder das Umdrehen eines Codes bei Texträtseln.
    # Slicing mit [start:ende:schritt]: [::-1] lässt Start und Ende offen und liest den String mit Schrittweite -1 rückwärts.
    return text[::-1]

# 26. Vornamen und Nachnamen (day3_string_concat)
def full_name(first, last):
    """Schreibe eine Funktion full_name(first, last), die Vor- und Nachname zu
    einem String verbindet, getrennt durch genau ein Leerzeichen.

    >>> full_name("Max", "Mustermann")
    'Max Mustermann'
    >>> full_name("Ada", "Lovelace")
    'Ada Lovelace'
    >>> full_name("", "Lee")
    ' Lee'
    """
    # Praxisbeispiel: Wie das Zusammensetzen von Vor- und Nachname für die Profilanzeige oder eine Rechnungsadresse.
    # Verbindet Vor- und Nachname per f-String mit genau einem Leerzeichen dazwischen.
    return f"{first} {last}"

# 27. String wiederholen (day3_string_repeat)
def repeat_string(text, n):
    """Schreibe eine Funktion repeat_string(text, n), die den Text n-mal direkt
    hintereinander wiederholt.

    >>> repeat_string("Ha", 3)
    'HaHaHa'
    >>> repeat_string("Go", 1)
    'Go'
    >>> repeat_string("Hi", 0)
    ''
    """
    # Praxisbeispiel: Wie das Erzeugen einer Trennlinie ("-" * 40) oder einer Sternebewertung in der Konsole.
    # Der Operator * auf einem String wiederholt den Text n-mal direkt hintereinander (bei 0 entsteht ein leerer String).
    return text * n

# 28. String-Länge (day3_string_length)
def string_length(text):
    """Schreibe eine Funktion string_length(text), die die Anzahl der Zeichen
    im Text zurückgibt.

    >>> string_length("Python")
    6
    >>> string_length("")
    0
    >>> string_length("a b")
    3
    """
    # Praxisbeispiel: Wie der Zeichenzähler in einem Passwort- oder SMS-Eingabefeld.
    # len() gibt die Anzahl der Zeichen im String zurück (inklusive Leerzeichen).
    return len(text)

# 29. Sichere Division (day3_safe_division)
def safe_divide(a, b):
    """Schreibe eine Funktion safe_divide(a, b), die a durch b teilt.

    >>> safe_divide(10, 2)
    5.0
    >>> safe_divide(5, 0)
    >>> safe_divide(0, 2)
    0.0
    >>> safe_divide(0, 0) is None
    True
    """
    # Praxisbeispiel: Wie eine Statistik-Auswertung (z. B. Klickrate), die bei 0 Aufrufen nicht mit ZeroDivisionError abstürzt.
    # Eine Division durch 0 würde einen ZeroDivisionError auslösen, daher wird b == 0 vorab abgefangen.
    if b == 0:
        return None
    # Führt die reguläre Division aus, wenn b ungleich 0 ist.
    return a / b

# 30. String zu Int konvertieren (day3_type_cast)
def parse_int(text):
    """Schreibe eine Funktion parse_int(text), die einen String in eine
    Ganzzahl umwandelt.

    >>> parse_int("123")
    123
    >>> parse_int("abc")
    0
    >>> parse_int(" -42 ")
    -42
    """
    # Praxisbeispiel: Wie das Umwandeln einer Texteingabe aus einem Alters- oder Mengenfeld in eine echte Rechenzahl.
    # try/except fängt Laufzeitfehler ab, statt das Programm abstürzen zu lassen.
    try:
        # .strip() entfernt äußere Leerzeichen; int() wandelt den bereinigten Text in eine Ganzzahl um.
        return int(text.strip())
    except ValueError:
        # Enthält der Text keine gültige Ganzzahl (z. B. "abc"), löst int() einen ValueError aus und es wird 0 zurückgegeben.
        return 0


# ==========================================================================
# Tag 4
# ==========================================================================

# 31. Element anhängen (day4_append_item)
def add_item(lst, item):
    """Schreibe eine Funktion add_item(lst, item), die das Element item an eine
    Kopie der Liste lst anhängt und die neue Liste zurückgibt.

    >>> add_item([1, 2], 3)
    [1, 2, 3]
    >>> l = [1]; result = add_item(l, 2); l
    [1]
    >>> add_item([], "x")
    ['x']
    >>> original = [1]; result = add_item(original, 2); (original, result, result is original)
    ([1], [1, 2], False)
    """
    # Praxisbeispiel: Wie das Hinzufügen eines Artikels zu einer Einkaufsliste, ohne den vorherigen Zustand für Undo zu überschreiben.
    # list(lst) erzeugt eine flache Kopie der Liste, damit die übergebene Originalliste unverändert bleibt.
    result = list(lst)
    # .append(item) hängt das neue Element ans Ende der Kopie an.
    result.append(item)
    return result

# 32. List Slicing (day4_list_slice)
def get_sublist(lst, start, end):
    """Schreibe eine Funktion get_sublist(lst, start, end), die den Ausschnitt
    der Liste ab Index start bis vor Index end zurückgibt (end ist
    exklusive).

    >>> get_sublist([10, 20, 30, 40, 50], 1, 4)
    [20, 30, 40]
    >>> get_sublist(['a', 'b', 'c'], 0, 2)
    ['a', 'b']
    >>> get_sublist([1, 2, 3], -2, 10)
    [2, 3]
    """
    # Praxisbeispiel: Wie das Laden von Einträgen 10 bis 20 auf Seite 2 einer Suchergebnisliste.
    # List-Slicing [start:end] erzeugt eine neue Teilliste ab Index start (inklusive) bis vor Index end (exklusive).
    return lst[start:end]

# 33. Listenelemente summieren (day4_list_sum)
def sum_list(numbers):
    """Schreibe eine Funktion sum_list(numbers), die die Summe aller Zahlen in
    einer Liste zurückgibt.

    >>> sum_list([1, 2, 3, 4])
    10
    >>> sum_list([])
    0
    >>> sum_list([-5, 2, 3])
    0
    """
    # Praxisbeispiel: Wie das Addieren aller Einzelpreise im Warenkorb zur Gesamtsumme.
    # Die eingebaute Funktion sum() addiert alle Zahlen in einer Liste (bei leerer Liste ergibt sie 0).
    return sum(numbers)

# 34. Seiteneffekt bei Listen (day4_list_mutation)
def modify_first(lst, new_val):
    """Listen sind veränderbar.

    >>> l = [10, 20, 30]
    >>> modify_first(l, 99)
    [99, 20, 30]
    >>> l
    [99, 20, 30]
    >>> modify_first([], 7)
    []
    >>> original = [1]; result = modify_first(original, 2); result is original
    True
    """
    # Praxisbeispiel: Wie das direkte Aktualisieren des obersten Eintrags in einer offenen Aufgabenliste im Speicher.
    # Eine nicht-leere Liste gilt in Bedingungen als True; so wird ein IndexError bei einer leeren Liste verhindert.
    if lst:
        # Ändert direkt das erste Element (Index 0) in derselben Liste im Speicher (In-Place-Änderung / Seiteneffekt).
        lst[0] = new_val
    return lst

# 35. Liste umkehren (day4_list_reverse)
def reverse_list(lst):
    """Schreibe eine Funktion reverse_list(lst), die eine neue Liste mit den
    Elementen in umgekehrter Reihenfolge zurückgibt.

    >>> reverse_list([1, 2, 3])
    [3, 2, 1]
    >>> orig = [1, 2]; res = reverse_list(orig); orig
    [1, 2]
    >>> reverse_list([])
    []
    >>> original = [1]; result = reverse_list(original); result is original
    False
    """
    # Praxisbeispiel: Wie das Umkehren eines Chat- oder Transaktionsverlaufs, um die neuesten Einträge zuerst zu zeigen.
    # Slicing mit Schrittweite -1 erzeugt eine neue Liste mit allen Elementen in umgekehrter Reihenfolge; das Original bleibt unverändert.
    return lst[::-1]

# 36. Element suchen (day4_list_contains)
def contains_item(lst, item):
    """Schreibe eine Funktion contains_item(lst, item), die True zurückgibt,
    wenn item in der Liste vorkommt, sonst False.

    >>> contains_item([1, 2, 3], 2)
    True
    >>> contains_item(['a', 'b'], 'z')
    False
    >>> contains_item([], None)
    False
    """
    # Praxisbeispiel: Wie die Prüfung, ob ein Benutzername bereits in der Liste registrierter Konten steht.
    # Der Operator 'in' prüft, ob item als Element in der Liste lst enthalten ist, und liefert True oder False.
    return item in lst

# 37. Tupel erstellen (day4_tuple_create)
def make_tuple(a, b, c):
    """Schreibe eine Funktion make_tuple(a, b, c), die die drei übergebenen
    Werte zu einem Tupel zusammenfasst und zurückgibt.

    >>> make_tuple(1, "test", True)
    (1, 'test', True)
    >>> make_tuple(None, 0, "")
    (None, 0, '')
    >>> make_tuple("a", "b", "c")
    ('a', 'b', 'c')
    """
    # Praxisbeispiel: Wie das Bündeln fester RGB-Farbwerte (Rot, Grün, Blau) oder einer 3D-Koordinate in ein unveränderliches Tupel.
    # Runde Klammern mit Kommas erzeugen ein Tupel — eine geordnete, nach dem Erstellen unveränderliche Sammlung.
    return (a, b, c)

# 38. Tupel entpacken (day4_tuple_unpack)
def unpack_tuple(tup):
    """Schreibe eine Funktion unpack_tuple(tup), die ein Tupel mit drei Zahlen
    in drei Variablen entpackt und deren Summe zurückgibt.

    >>> unpack_tuple((5, 10, 15))
    30
    >>> unpack_tuple((0, 0, 0))
    0
    >>> unpack_tuple((-5, 2, 1))
    -2
    """
    # Praxisbeispiel: Wie das Zerlegen eines Koordinaten- oder Ergebnis-Tupels in einzelne benannte Variablen zur Weiterverarbeitung.
    # Tuple Unpacking (Entpacken) weist die drei Elemente von tup in einer Zeile den Variablen a, b und c zu.
    a, b, c = tup
    # Addiert die drei entpackten Zahlen und gibt das Ergebnis zurück.
    return a + b + c

# 39. Maximum einer Liste (day4_list_max)
def find_max(numbers):
    """Schreibe eine Funktion find_max(numbers), die das größte Element einer
    Liste zurückgibt.

    >>> find_max([3, 1, 4, 1, 5])
    5
    >>> find_max([])
    >>> find_max([-8, -2, -5])
    -2
    >>> find_max([]) is None
    True
    """
    # Praxisbeispiel: Wie das Ermitteln der höchsten Tagestemperatur oder des aktuellen Highscores aus einer Messreihe.
    # Prüft, ob die Liste leer ist, da max() auf einer leeren Liste einen ValueError auslösen würde.
    if not numbers:
        return None
    # max() liefert den größten Wert in der nicht-leeren Liste.
    return max(numbers)

# 40. Nur gerade Zahlen filtern (day4_list_filter_even)
def filter_even(numbers):
    """Schreibe eine Funktion filter_even(numbers), die eine neue Liste
    zurückgibt, die nur die geraden Zahlen der Eingabe enthält, in
    derselben Reihenfolge.

    >>> filter_even([1, 2, 3, 4, 5, 6])
    [2, 4, 6]
    >>> filter_even([1, 3, 5])
    []
    >>> filter_even([-2, -1, 0, 2])
    [-2, 0, 2]
    """
    # Praxisbeispiel: Wie eine Filterregel in einer Tabellenansicht, die nur Einträge mit gerader ID oder Nummer anzeigt.
    # List Comprehension: durchläuft jedes n in numbers und nimmt es nur in die neue Liste auf, wenn n % 2 == 0 (Rest 0 bei Division durch 2, also gerade).
    return [n for n in numbers if n % 2 == 0]


# ==========================================================================
# Tag 5
# ==========================================================================

# 41. Dictionary Wert holen (day5_dict_get)
def get_value(d, key, default=None):
    """Schreibe eine Funktion get_value(d, key, default=None), die den Wert zum
    Schlüssel key aus dem Dictionary d zurückgibt.

    >>> get_value({'a': 1, 'b': 2}, 'a')
    1
    >>> get_value({'a': 1}, 'c', 0)
    0
    >>> get_value({}, "missing") is None
    True
    """
    # Praxisbeispiel: Wie das Auslesen einer App-Einstellung aus einer JSON-Konfiguration mit sicherem Standardwert.
    # .get(key, default) liest den Wert zum Schlüssel key aus; existiert key nicht, wird statt eines KeyError der Ersatzwert default zurückgegeben.
    return d.get(key, default)

# 42. Schlüssel-Wert hinzufügen (day5_dict_add)
def add_key_value(d, key, value):
    """Schreibe eine Funktion add_key_value(d, key, value), die dem Dictionary
    d das Paar key: value hinzufügt und das Dictionary zurückgibt.

    >>> add_key_value({'a': 1}, 'b', 2)
    {'a': 1, 'b': 2}
    >>> add_key_value({"a": 1}, "a", 9)
    {'a': 9}
    >>> original = {}; result = add_key_value(original, "x", 2); (original, result is original)
    ({'x': 2}, True)
    """
    # Praxisbeispiel: Wie das Speichern einer neuen Benutzereinstellung (z. B. "theme": "dark") im Profil-Objekt.
    # Schreibt value unter dem Schlüssel key direkt in das Dictionary d (legt neuen Eintrag an oder überschreibt vorhandenen).
    d[key] = value
    return d

# 43. Seiteneffekt bei Dictionaries (day5_dict_side_effect)
def update_dict_value(d, key, val):
    """Dictionaries sind veränderbar.

    >>> d = {'score': 10}
    >>> update_dict_value(d, 'score', 20)
    {'score': 20}
    >>> d
    {'score': 20}
    >>> update_dict_value({}, "x", 1)
    {'x': 1}
    >>> original = {}; result = update_dict_value(original, "a", 1); result is original
    True
    """
    # Praxisbeispiel: Wie das direkte Aktualisieren des Punktestands oder Statuswerts in einem laufenden Sitzungs-Objekt.
    # Aktualisiert das übergebene Dictionary direkt im Speicher (In-Place); der Aufrufer sieht die Änderung am selben Objekt.
    d[key] = val
    return d

# 44. Schlüssel extrahieren (day5_dict_keys)
def get_all_keys(d):
    """Schreibe eine Funktion get_all_keys(d), die alle Schlüssel eines
    Dictionaries als alphabetisch sortierte Liste zurückgibt.

    >>> get_all_keys({'b': 2, 'a': 1, 'c': 3})
    ['a', 'b', 'c']
    >>> get_all_keys({})
    []
    >>> get_all_keys({"z": 0})
    ['z']
    """
    # Praxisbeispiel: Wie das alphabetische Auflisten aller verfügbaren Konfigurationsoptionen in einem Einstellungsmenü.
    # d.keys() liefert alle Schlüssel des Dictionaries; sorted() wandelt sie in eine neue, alphabetisch sortierte Liste um.
    return sorted(d.keys())

# 45. Set für Duplikate (day5_set_unique)
def to_unique_set(items):
    """Schreibe eine Funktion to_unique_set(items), die eine Liste in ein Set
    umwandelt und so alle Duplikate entfernt.

    >>> to_unique_set([1, 2, 2, 3, 1])
    {1, 2, 3}
    >>> to_unique_set([]) == set()
    True
    >>> to_unique_set(["a", "a", "b"]) == {"a", "b"}
    True
    """
    # Praxisbeispiel: Wie das Entfernen doppelter E-Mail-Adressen aus einer importierten Newsletter-Liste.
    # Ein Set (Menge) speichert jeden eindeutigen Wert höchstens einmal; doppelte Elemente aus items fallen automatisch weg.
    return set(items)

# 46. Schnittmenge von Sets (day5_set_intersection)
def set_intersection(set1, set2):
    """Schreibe eine Funktion set_intersection(set1, set2), die die
    Schnittmenge zweier Sets zurückgibt, also alle Elemente, die in
    beiden vorkommen.

    >>> set_intersection({1, 2, 3}, {2, 3, 4})
    {2, 3}
    >>> set_intersection({1}, {2}) == set()
    True
    >>> set_intersection(set(), {1}) == set()
    True
    """
    # Praxisbeispiel: Wie das Finden gemeinsamer Kontakte oder gemeinsamer Rechte zweier Benutzerrollen.
    # Der Operator & bildet bei Sets die Schnittmenge: alle Elemente, die sowohl in set1 als auch in set2 vorkommen.
    return set1 & set2

# 47. Vereinigungsmenge von Sets (day5_set_union)
def set_union(set1, set2):
    """Schreibe eine Funktion set_union(set1, set2), die die Vereinigungsmenge
    zweier Sets zurückgibt, also alle Elemente, die in mindestens einem
    der beiden vorkommen.

    >>> set_union({1, 2}, {2, 3})
    {1, 2, 3}
    >>> set_union(set(), {2}) == {2}
    True
    >>> set_union({1}, {1}) == {1}
    True
    """
    # Praxisbeispiel: Wie das Zusammenführen aller Berechtigungen aus zwei Benutzergruppen ohne Duplikate.
    # Der Operator | bildet bei Sets die Vereinigungsmenge: alle Elemente aus set1 und set2 zusammen, ohne Duplikate.
    return set1 | set2

# 48. Frozenset erstellen (day5_frozenset_check)
def create_frozenset(items):
    """Schreibe eine Funktion create_frozenset(items), die aus einer Liste von
    Elementen ein unveränderliches frozenset erzeugt und zurückgibt.

    >>> s = create_frozenset([1, 2, 3])
    >>> isinstance(s, frozenset)
    True
    >>> create_frozenset([1, 1, 2]) == frozenset({1, 2})
    True
    >>> create_frozenset([]) == frozenset()
    True
    """
    # Praxisbeispiel: Wie eine fest definierte Menge erlaubter Dateiendungen, die zur Laufzeit nicht verändert werden darf.
    # frozenset() erzeugt eine unveränderliche Menge (keine Elemente nachträglich hinzufügbar oder löschbar).
    return frozenset(items)

# 49. Dictionaries zusammenführen (day5_dict_merge)
def merge_dicts(d1, d2):
    """Schreibe eine Funktion merge_dicts(d1, d2), die zwei Dictionaries zu
    einem neuen zusammenführt.

    >>> merge_dicts({'a': 1, 'b': 2}, {'b': 99, 'c': 3})
    {'a': 1, 'b': 99, 'c': 3}
    >>> merge_dicts({}, {"x": 1})
    {'x': 1}
    >>> a = {"x": 1}; b = {"x": 2}; result = merge_dicts(a, b); (a, b, result is a, result is b)
    ({'x': 1}, {'x': 2}, False, False)
    """
    # Praxisbeispiel: Wie das Überschreiben von Standard-Einstellungen mit benutzerspezifischen Einstellungen beim App-Start.
    # Dictionary-Unpacking (**): entpackt erst alle Paare aus d1, dann aus d2 in ein neues Dictionary; bei gleichen Schlüsseln gewinnt d2.
    return {**d1, **d2}

# 50. Set-Differenz (day5_set_difference)
def set_difference(set1, set2):
    """Schreibe eine Funktion set_difference(set1, set2), die alle Elemente
    zurückgibt, die in set1 enthalten sind, aber nicht in set2.

    >>> set_difference({1, 2, 3}, {2, 3})
    {1}
    >>> set_difference({1, 2}, {1, 2}) == set()
    True
    >>> set_difference({1}, set()) == {1}
    True
    """
    # Praxisbeispiel: Wie das Ermitteln noch fehlender Pflicht-Updates durch Abgleich von Soll- und Ist-Paketen.
    # Der Operator - bildet bei Sets die Differenz: alle Elemente aus set1 abzüglich derer, die auch in set2 stehen.
    return set1 - set2


# ==========================================================================
# Tag 6
# ==========================================================================

# 51. Größer-Vergleich (day6_compare)
def is_greater(a, b):
    """Schreibe eine Funktion is_greater(a, b), die True zurückgibt, wenn a
    echt größer als b ist, und sonst False.

    >>> is_greater(5, 3)
    True
    >>> is_greater(2, 4)
    False
    >>> is_greater(3, 3)
    False
    """
    # Praxisbeispiel: Wie eine Schwellenwert-Prüfung im Monitoring, ob die CPU-Auslastung über dem Grenzwert liegt.
    # Prüft mit dem Vergleichsoperator >, ob a echt größer als b ist (bei Gleichheit ergibt dies False).
    return a > b

# 52. Logisches UND (day6_logical_and)
def both_true(a, b):
    """Schreibe eine Funktion both_true(a, b), die nur dann True zurückgibt,
    wenn sowohl a als auch b True sind.

    >>> both_true(True, True)
    True
    >>> both_true(True, False)
    False
    >>> both_true(False, True)
    False
    """
    # Praxisbeispiel: Wie eine Zugangsprüfung, bei der Konto aktiv UND E-Mail bestätigt sein müssen.
    # 'a and b' ist nur wahr, wenn beide Werte wahr sind; bool(...) stellt sicher, dass immer exakt True oder False zurückkommt.
    return bool(a and b)

# 53. Bedingungen (Noten) (day6_conditions_grade)
def get_grade(score):
    """Schreibe eine Funktion get_grade(score), die eine Punktzahl in eine
    Bewertung übersetzt: ab 90 Punkten "Sehr gut", ab 75 Punkten "Gut",
    alles darunter "Bestanden".

    >>> get_grade(95)
    'Sehr gut'
    >>> get_grade(80)
    'Gut'
    >>> get_grade(60)
    'Bestanden'
    >>> get_grade(90)
    'Sehr gut'
    >>> get_grade(75)
    'Gut'
    >>> get_grade(74)
    'Bestanden'
    """
    # Praxisbeispiel: Wie eine automatische Prüfungsauswertung, die eine Prozentzahl in eine Schul- oder Note übersetzt.
    # Prüft die Schwellenwerte von oben nach unten; sobald eine Bedingung zutrifft, beendet return die Funktion sofort.
    if score >= 90:
        return "Sehr gut"
    if score >= 75:
        return "Gut"
    # Wird nur erreicht, wenn score kleiner als 75 ist.
    return "Bestanden"

# 54. While-Schleife Summe (day6_while_loop_sum)
def sum_up_to(n):
    """Schreibe eine Funktion sum_up_to(n), die die Summe aller ganzen Zahlen
    von 1 bis einschließlich n berechnet.

    >>> sum_up_to(4)
    10
    >>> sum_up_to(1)
    1
    >>> sum_up_to(0)
    0
    """
    # Praxisbeispiel: Wie das schrittweise Aufsummieren von Tagesumsätzen über einen festen Zeitraum.
    # Startwerte: total sammelt die laufende Summe, i ist die aktuelle Zählzahl ab 1.
    total = 0
    i = 1
    # Die while-Schleife wiederholt den Block, solange i kleiner oder gleich n ist.
    while i <= n:
        # Addiert die aktuelle Zahl i zur Gesamtsumme hinzu.
        total += i
        # Erhöht den Zähler um 1, damit die Schleife voranschreitet und irgendwann endet.
        i += 1
    return total

# 55. For-Schleife Zählen (day6_for_loop_count)
def count_char(text, char):
    """Schreibe eine Funktion count_char(text, char), die zählt, wie oft das
    Zeichen char im Text vorkommt.

    >>> count_char("Hello World", "l")
    3
    >>> count_char("Python", "x")
    0
    >>> count_char("AaA", "a")
    1
    """
    # Praxisbeispiel: Wie eine Eingabeprüfung, die zählt, wie oft ein bestimmtes Trennzeichen in einer CSV-Zeile vorkommt.
    # Zähler für die Treffer beginnt bei 0.
    count = 0
    # Geht den String text Zeichen für Zeichen durch (Groß- und Kleinschreibung wird unterschieden).
    for c in text:
        if c == char:
            # Bei exakter Übereinstimmung wird der Zähler um 1 erhöht.
            count += 1
    return count

# 56. Verschachtelte Schleifen (day6_nested_loops)
def matrix_sum(matrix):
    """Schreibe eine Funktion matrix_sum(matrix), die die Summe aller Zahlen
    einer Matrix berechnet.

    >>> matrix_sum([[1, 2], [3, 4]])
    10
    >>> matrix_sum([[5]])
    5
    >>> matrix_sum([[], [1, -1], []])
    0
    """
    # Praxisbeispiel: Wie das Berechnen der Gesamtsumme aller Zellen einer Excel-Tabelle über mehrere Zeilen und Spalten.
    # Gesamtsumme startet bei 0.
    total = 0
    # Äußere Schleife geht jede Zeile (innere Liste) der Matrix durch.
    for row in matrix:
        # Innere Schleife geht jeden einzelnen Zahlenwert in der aktuellen Zeile durch.
        for value in row:
            total += value
    return total

# 57. Logisches ODER (day6_logical_or)
def any_true(a, b):
    """Schreibe eine Funktion any_true(a, b), die True zurückgibt, wenn
    mindestens einer der beiden Werte True ist.

    >>> any_true(True, False)
    True
    >>> any_true(False, False)
    False
    >>> any_true(False, True)
    True
    """
    # Praxisbeispiel: Wie eine Freigabeprüfung, bei der Admin-Rechte ODER eine Sonderfreigabe für den Zugriff ausreichen.
    # 'a or b' ist wahr, sobald mindestens einer der beiden Werte wahr ist; bool(...) normiert das Ergebnis auf True/False.
    return bool(a or b)

# 58. Vorzeichen bestimmen (day6_conditional_sign)
def get_sign(number):
    """Schreibe eine Funktion get_sign(number), die das Vorzeichen einer Zahl
    als Wort zurückgibt: "positiv" für Zahlen größer 0, "negativ" für
    Zahlen kleiner 0 und "null" für 0.

    >>> get_sign(5)
    'positiv'
    >>> get_sign(-3)
    'negativ'
    >>> get_sign(0)
    'null'
    """
    # Praxisbeispiel: Wie die Kontobewegungs-Anzeige im Online-Banking (Gutschrift positiv, Abbuchung negativ, 0 neutral).
    # Prüft zuerst positiv (> 0), dann negativ (< 0); im verbleibenden Fall ist die Zahl genau 0.
    if number > 0:
        return "positiv"
    if number < 0:
        return "negativ"
    return "null"

# 59. Verschachtelte Bedingungen (day6_nested_conditions)
def login_check(user, pwd):
    """Schreibe eine Funktion login_check(user, pwd), die einen Login prüft.

    >>> login_check('admin', 'secret')
    'Zugriff'
    >>> login_check('admin', 'wrong')
    'Fehler'
    >>> login_check("guest", "secret")
    'Fehler'
    """
    # Praxisbeispiel: Wie eine einfache Authentifizierung, die erst den Benutzernamen und danach das Passwort prüft.
    # Äußere Prüfung: Stimmt der Benutzername?
    if user == "admin":
        # Innere Prüfung wird nur ausgeführt, wenn der Benutzername bereits stimmt.
        if pwd == "secret":
            return "Zugriff"
    # Wenn Benutzername oder Passwort nicht passen, wird "Fehler" zurückgegeben.
    return "Fehler"

# 60. For-Schleife mit Range (day6_for_range)
def sum_range(n):
    """Schreibe eine Funktion sum_range(n), die die Summe aller ganzen Zahlen
    von 0 bis n-1 berechnet.

    >>> sum_range(4)
    6
    >>> sum_range(1)
    0
    >>> sum_range(0)
    0
    """
    # Praxisbeispiel: Wie eine Schleife über fortlaufende Indexnummern (0 bis n-1) beim Aggregieren von Datensätzen.
    # Startwert der Summe ist 0.
    total = 0
    # range(n) erzeugt die Zahlenfolge 0, 1, 2, ..., n-1 (bei n=0 ist die Folge leer).
    for i in range(n):
        total += i
    return total


# ==========================================================================
# Tag 7
# ==========================================================================

# 61. Ersten negativen Wert finden (break) (day7_break_loop)
def find_first_negative(numbers):
    """Schreibe eine Funktion find_first_negative(numbers), die die erste
    negative Zahl einer Liste zurückgibt.

    >>> find_first_negative([3, 5, -2, 8, -1])
    -2
    >>> find_first_negative([1, 2, 3])
    >>> find_first_negative([0, -1, -9])
    -1
    >>> find_first_negative([]) is None
    True
    """
    # Praxisbeispiel: Wie eine Konto-Prüfung, die beim ersten Soll-Betrag (Dispo) sofort abbricht und diesen meldet.
    # Standard-Rückgabewert ist None, falls keine negative Zahl in der Liste vorkommt.
    result = None
    for n in numbers:
        if n < 0:
            # Sobald die erste negative Zahl gefunden ist, wird sie gespeichert und die Schleife mit break sofort beendet.
            result = n
            break
    return result

# 62. Nur positive Zahlen summieren (continue) (day7_continue_loop)
def sum_positive_only(numbers):
    """Schreibe eine Funktion sum_positive_only(numbers), die alle Zahlen einer
    Liste addiert, negative Zahlen aber mit continue überspringt.

    >>> sum_positive_only([1, -2, 3, -4, 5])
    9
    >>> sum_positive_only([-1, -5])
    0
    >>> sum_positive_only([0, 2, -2])
    2
    """
    # Praxisbeispiel: Wie eine Umsatz-Auswertung, die Stornos und Gutschriften (< 0) überspringt und nur Einnahmen addiert.
    # Startwert der Summe ist 0.
    total = 0
    for n in numbers:
        if n < 0:
            # continue überspringt den Rest dieses Schleifendurchlaufs und springt direkt zur nächsten Zahl.
            continue
        total += n
    return total

# 63. Schlüsselwort in (day7_keyword_in)
def check_word_in_text(text, word):
    """Schreibe eine Funktion check_word_in_text(text, word), die True
    zurückgibt, wenn word als Teilstring in text vorkommt, sonst False.

    >>> check_word_in_text("Python ist großartig", "groß")
    True
    >>> check_word_in_text("Hallo Welt", "Python")
    False
    >>> check_word_in_text("Python", "python")
    False
    """
    # Praxisbeispiel: Wie die Suchfunktion (Strg+F) in einem Dokument oder Log-Viewer.
    # Der Operator 'in' prüft bei Strings, ob word exakt (inkl. Groß-/Kleinschreibung) als zusammenhängender Teilstring in text vorkommt.
    return word in text

# 64. Besondere Bedingungen (day7_special_conditions)
def is_special_number(n):
    """Schreibe eine Funktion is_special_number(n), die True zurückgibt, wenn n
    durch 3 oder durch 5 teilbar ist, aber nicht durch beide Zahlen
    zugleich. 9 ist besonders (nur durch 3 teilbar), 15 nicht (durch
    beide teilbar), 7 auch nicht (durch keine von beiden teilbar).

    >>> is_special_number(9)
    True
    >>> is_special_number(15)
    False
    >>> is_special_number(7)
    False
    """
    # Praxisbeispiel: Wie eine Exklusiv-Regel (XOR) bei Rabattaktionen, bei der genau eine von zwei Bedingungen greifen darf.
    # Beide Ausdrücke liefern True oder False; != (ungleich) entspricht einem logischen Entweder-Oder (XOR): genau eine Bedingung darf True sein.
    return (n % 3 == 0) != (n % 5 == 0)

# 65. List Comprehension Quadrate (day7_list_comp_squares)
def square_numbers(numbers):
    """Schreibe eine Funktion square_numbers(numbers), die eine Liste mit den
    Quadraten aller übergebenen Zahlen zurückgibt.

    >>> square_numbers([1, 2, 3, 4])
    [1, 4, 9, 16]
    >>> square_numbers([])
    []
    >>> square_numbers([-2, 0, 2])
    [4, 0, 4]
    """
    # Praxisbeispiel: Wie das schnelle Umrechnen einer Messreihe (z. B. Seitenlängen in Quadratflächen) in einer Zeile.
    # List Comprehension: berechnet für jedes Element n in numbers das Quadrat n * n und sammelt die Ergebnisse in einer neuen Liste.
    return [n * n for n in numbers]

# 66. List Comprehension mit Filter (day7_list_comp_filter)
def get_even_squares(numbers):
    """Schreibe eine Funktion get_even_squares(numbers), die nur die geraden
    Zahlen der Liste quadriert und als neue Liste zurückgibt.

    >>> get_even_squares([1, 2, 3, 4])
    [4, 16]
    >>> get_even_squares([])
    []
    >>> get_even_squares([-2, -1, 0, 2])
    [4, 0, 4]
    """
    # Praxisbeispiel: Wie eine Datenpipeline, die in einem Schritt unerwünschte Werte ausfiltert und die übrigen transformiert.
    # List Comprehension mit Filter: die if-Bedingung behält nur gerade Zahlen (Rest 0 bei Division durch 2) und quadriert genau diese.
    return [n * n for n in numbers if n % 2 == 0]

# 67. List Comprehension Strings (day7_list_comp_upper)
def to_upper_list(words):
    """Schreibe eine Funktion to_upper_list(words), die alle Wörter einer Liste
    in Großbuchstaben umwandelt und als neue Liste zurückgibt.

    >>> to_upper_list(["hallo", "welt"])
    ['HALLO', 'WELT']
    >>> to_upper_list([])
    []
    >>> to_upper_list(["PyThOn", ""])
    ['PYTHON', '']
    """
    # Praxisbeispiel: Wie das Vereinheitlichen von Länder- oder Gutscheincodes auf Großbuchstaben vor dem Datenbankabgleich.
    # List Comprehension: ruft auf jedem Wort w der Liste .upper() auf, um alle Buchstaben in Großbuchstaben umzuwandeln.
    return [w.upper() for w in words]

# 68. Matrix durchsuchen (day7_nested_break)
def search_matrix(matrix, target):
    """Schreibe eine Funktion search_matrix(matrix, target), die eine Matrix
    (Liste von Listen) nach dem Wert target durchsucht.

    >>> search_matrix([[1, 2], [3, 4]], 3)
    True
    >>> search_matrix([[1, 2], [3, 4]], 5)
    False
    >>> search_matrix([], 1)
    False
    """
    # Praxisbeispiel: Wie das Suchen einer bestimmten Artikelnummer oder eines Werts in einer zweidimensionalen Tabelle.
    # Durchläuft die Matrix Zeile für Zeile.
    for row in matrix:
        # Prüft mit 'in', ob target in der aktuellen Zeile enthalten ist; bei einem Treffer beendet return True die Suche sofort.
        if target in row:
            return True
    # Wurde target in keiner Zeile gefunden, gibt die Funktion False zurück.
    return False

# 69. Lange Wörter filtern (day7_list_comp_length)
def filter_long_words(words, min_len):
    """Schreibe eine Funktion filter_long_words(words, min_len), die alle
    Wörter zurückgibt, die mindestens min_len Zeichen lang sind.

    >>> filter_long_words(["Haus", "Auto", "Fahrrad"], 5)
    ['Fahrrad']
    >>> filter_long_words(["four", "a", "three"], 4)
    ['four', 'three']
    >>> filter_long_words([], 0)
    []
    """
    # Praxisbeispiel: Wie ein Suchindex, der sehr kurze Füllwörter unter einer Mindestlänge herausfiltert.
    # List Comprehension mit Längenfilter: übernimmt nur Wörter w, deren Zeichenanzahl len(w) mindestens min_len beträgt.
    return [w for w in words if len(w) >= min_len]

# 70. Absolute Werte per Comprehension (day7_list_comp_abs)
def absolute_values(numbers):
    """Schreibe eine Funktion absolute_values(numbers), die eine Liste mit den
    Beträgen aller Zahlen zurückgibt.

    >>> absolute_values([-1, 2, -3, 4])
    [1, 2, 3, 4]
    >>> absolute_values([])
    []
    >>> absolute_values([-2, 0, 2])
    [2, 0, 2]
    """
    # Praxisbeispiel: Wie das Berechnen reiner Abweichungsbeträge bei Sensor- oder Temperaturdifferenzen ohne Vorzeichen.
    # abs(n) berechnet den Betrag einer Zahl (entfernt ein Minuszeichen); die List Comprehension wendet das auf alle Zahlen an.
    return [abs(n) for n in numbers]


# ==========================================================================
# Tag 8
# ==========================================================================

# 71. Wort maskieren (day8_hangman_mask)
def mask_word(word, guessed):
    """Für das Spiel Galgenraten soll das gesuchte Wort verdeckt angezeigt
    werden.

    >>> mask_word("python", {"p", "h"})
    'p _ _ h _ _'
    >>> mask_word("aba", {"a"})
    'a _ a'
    >>> mask_word("", set())
    ''
    """
    # Praxisbeispiel: Wie das Maskieren einer Kartennummer oder eines Lösungsworts mit Platzhaltern in der Benutzeroberfläche.
    # Generator-Ausdruck mit bedingtem Ausdruck (c if Bedingung else "_"): zeigt bereits geratene Zeichen an, sonst "_"; " ".join(...) setzt Leerzeichen dazwischen.
    return " ".join(c if c in guessed else "_" for c in word)

# 72. Siegprüfung (day8_hangman_win)
def is_word_guessed(word, guessed):
    """Schreibe eine Funktion is_word_guessed(word, guessed), die True
    zurückgibt, wenn jeder Buchstabe des Wortes in der Menge guessed
    enthalten ist (das Spiel also gewonnen ist).

    >>> is_word_guessed("abc", {"a", "b", "c", "x"})
    True
    >>> is_word_guessed("abc", {"a", "b"})
    False
    >>> is_word_guessed("aba", {"a", "b"})
    True
    """
    # Praxisbeispiel: Wie eine Checkliste in einer Lern-App, die prüft, ob alle Pflichtaufgaben erledigt sind.
    # all(...) liefert nur dann True, wenn die Prüfung (c in guessed) für jeden einzelnen Buchstaben c in word wahr ist.
    return all(c in guessed for c in word)

# 73. Teilen und Herrschen: Halbierung (day8_divide_conquer)
def split_in_half(lst):
    """Beim Prinzip "Teile und herrsche" wird ein Problem zunächst halbiert.

    >>> split_in_half([1, 2, 3, 4])
    ([1, 2], [3, 4])
    >>> split_in_half([1, 2, 3])
    ([1], [2, 3])
    >>> split_in_half([])
    ([], [])
    """
    # Praxisbeispiel: Wie das Aufteilen einer großen Datenmenge in zwei Hälften für parallele Verarbeitung oder Merge-Sort.
    # Ganzzahlige Division durch 2 bestimmt die Trennposition (bei ungerader Länge ist die linke Hälfte um 1 kürzer).
    mid = len(lst) // 2
    # Slicing teilt die Liste in [:mid] (Anfang bis vor mid) und [mid:] (ab mid bis Ende) und gibt beide Hälften als Tupel zurück.
    return (lst[:mid], lst[mid:])

# 74. Fehlerstatus prüfen (day8_hangman_errors)
def is_game_over(errors, max_errors=6):
    """Schreibe eine Funktion is_game_over(errors, max_errors=6), die True
    zurückgibt, wenn die Anzahl der Fehler die erlaubte Höchstzahl
    erreicht oder überschritten hat.

    >>> is_game_over(6, 6)
    True
    >>> is_game_over(3, 6)
    False
    >>> is_game_over(7)
    True
    """
    # Praxisbeispiel: Wie eine Login-Sperre, die ein Konto nach einer maximalen Anzahl falscher Passwortversuche blockiert.
    # Vergleicht die aktuelle Fehlerzahl mit der Obergrenze (Standardwert 6, falls beim Aufruf nicht anders angegeben).
    return errors >= max_errors

# 75. Eingabe validieren (day8_valid_guess)
def is_valid_guess(guess):
    """Schreibe eine Funktion is_valid_guess(guess), die prüft, ob eine Eingabe
    ein gültiger Rateversuch ist: Sie muss aus genau einem Zeichen
    bestehen und dieses muss ein Kleinbuchstabe sein.

    >>> is_valid_guess("a")
    True
    >>> is_valid_guess("ab")
    False
    >>> is_valid_guess("3")
    False
    >>> is_valid_guess("A")
    False
    >>> is_valid_guess("ä")
    True
    """
    # Praxisbeispiel: Wie die Eingabevalidierung eines Formularfelds, das genau einen einzelnen Buchstaben erlaubt.
    # Vier Prüfungen mit 'and' verknüpft: muss ein String sein (isinstance), genau 1 Zeichen lang (len == 1), ein Buchstabe (.isalpha()) und kleingeschrieben (.islower()).
    return isinstance(guess, str) and len(guess) == 1 and guess.isalpha() and guess.islower()

# 76. Verbleibende eindeutige Buchstaben (day8_remaining_letters)
def count_remaining_unique(word, guessed):
    """Schreibe eine Funktion count_remaining_unique(word, guessed), die zählt,
    wie viele verschiedene Buchstaben des Wortes noch nicht in der Menge
    guessed stehen.

    >>> count_remaining_unique("hallo", {"h", "a"})
    2
    >>> count_remaining_unique("aba", {"a"})
    1
    >>> count_remaining_unique("", set())
    0
    """
    # Praxisbeispiel: Wie eine Fortschrittsanzeige, die anzeigt, wie viele eindeutige Schritte bis zum Abschluss noch fehlen.
    # set(word) bildet die Menge aller eindeutigen Buchstaben des Wortes; Minus (-) zieht alle bereits geratenen ab; len() zählt die übrigen.
    return len(set(word) - set(guessed))

# 77. Binäre Suche Simulation (day8_binary_search_sim)
def binary_search_step(lst, target):
    """Die binäre Suche beginnt in der Mitte einer sortierten Liste.

    >>> binary_search_step([10, 20, 30, 40], 30)
    1
    >>> binary_search_step([10], 10)
    0
    >>> binary_search_step([], 10)
    -1
    >>> binary_search_step([10, 20, 30, 40, 50], 99)
    2
    """
    # Praxisbeispiel: Wie das schnelle Nachschlagen in einem sortierten Datenbank-Index, der den Suchbereich pro Schritt halbiert.
    # Bei einer leeren Liste gibt es keinen gültigen Index, daher wird -1 zurückgegeben.
    if not lst:
        return -1
    # Berechnet den mittleren Index mit (letzter Index) // 2; bei gerader Länge ist das der linke der beiden mittleren Indizes.
    return (len(lst) - 1) // 2

# 78. Testbereinigung (day8_test_improvement)
def clean_guess_input(raw):
    """Schreibe eine Funktion clean_guess_input(raw), die eine Benutzereingabe
    für das Galgenraten bereinigt: Entferne Leerzeichen am Anfang und
    Ende und wandle den Text in Kleinbuchstaben um.

    >>> clean_guess_input("  A  ")
    'a'
    >>> clean_guess_input("")
    ''
    >>> clean_guess_input("  Ab C  ")
    'ab c'
    """
    # Praxisbeispiel: Wie das Normalisieren einer Tastatureingabe (Leerzeichen entfernen, Kleinschreibung), bevor sie ausgewertet wird.
    # .strip() entfernt führende und nachfolgende Leerzeichen; .lower() wandelt den verbleibenden Text in Kleinbuchstaben um.
    return raw.strip().lower()

# 79. Projekt Status Format (day8_project_status)
def format_status(errors, max_errors):
    """Schreibe eine Funktion format_status(errors, max_errors), die den
    aktuellen Spielstand als Text zurückgibt, und zwar genau im Format
    "Fehler: X von Y".

    >>> format_status(2, 6)
    'Fehler: 2 von 6'
    >>> format_status(0, 6)
    'Fehler: 0 von 6'
    >>> format_status(7, 6)
    'Fehler: 7 von 6'
    """
    # Praxisbeispiel: Wie die Statuszeile in einer App oder einem Spiel, die Fehlversuche und verbleibende Versuche anzeigt.
    # Setzt die beiden Zahlenwerte per f-String in das vorgegebene Textformat ein.
    return f"Fehler: {errors} von {max_errors}"

# 80. Strategieprüfung (day8_strategy_check)
def should_continue_playing(errors, max_errors, word_guessed):
    """Schreibe should_continue_playing(errors, max_errors, word_guessed).

    >>> should_continue_playing(2, 6, False)
    True
    >>> should_continue_playing(6, 6, False)
    False
    >>> should_continue_playing(2, 6, True)
    False
    """
    # Praxisbeispiel: Wie die Abbruchbedingung einer Hauptschleife (Game Loop oder Retry-Schleife), solange weder Ziel noch Limit erreicht ist.
    # Das Spiel läuft weiter, solange die Fehlerzahl unter dem Maximum liegt UND das Wort noch nicht erraten wurde ('not word_guessed').
    return errors < max_errors and not word_guessed


# ==========================================================================
# Tag 9
# ==========================================================================

# 81. Funktion doppelt anwenden (day9_def_call)
def apply_twice(func, x):
    """Funktionen sind Objekte und können als Argument übergeben werden.

    >>> apply_twice(lambda n: n + 3, 5)
    11
    >>> apply_twice(lambda n: n * 2, 3)
    12
    >>> apply_twice(lambda s: s + "!", "Hi")
    'Hi!!'
    """
    # Praxisbeispiel: Wie eine Funktions-Pipeline in der Bild- oder Textverarbeitung, die denselben Filter mehrfach anwendet.
    # Ruft zuerst func(x) auf und übergibt dessen Rückgabewert direkt als Eingabe an einen zweiten Aufruf von func(...).
    return func(func(x))

# 82. Rechteckfläche berechnen (day9_params_return)
def calculate_rectangle_area(width, height=1):
    """Schreibe eine Funktion calculate_rectangle_area(width, height=1), die
    die Fläche eines Rechtecks zurückgibt.

    >>> calculate_rectangle_area(5, 4)
    20
    >>> calculate_rectangle_area(7)
    7
    >>> calculate_rectangle_area(0, 5)
    0
    """
    # Praxisbeispiel: Wie eine Layout- oder Grafikfunktion, die bei fehlender Höhe automatisch ein Quadrat annimmt.
    # Multipliziert Breite und Höhe; wird height beim Aufruf weggelassen, gilt automatisch der Standardparameter height=1.
    return width * height

# 83. Seiteneffekt bei Funktion (day9_side_effects_func)
def append_to_list_func(lst, val):
    """Schreibe eine Funktion append_to_list_func(lst, val), die val direkt an
    die übergebene Liste anhängt (Seiteneffekt) und als Rückgabewert die
    neue Länge der Liste liefert.

    >>> l = [1, 2]
    >>> append_to_list_func(l, 3)
    3
    >>> l
    [1, 2, 3]
    >>> append_to_list_func([], "x")
    1
    >>> original = []; length = append_to_list_func(original, 7); (original, length)
    ([7], 1)
    """
    # Praxisbeispiel: Wie das Anhängen eines neuen Eintrags an eine bestehende Protokoll- oder Aufgabenliste im Speicher.
    # Hängt val direkt an die übergebene Liste an (verändert das Originalobjekt) und gibt anschließend die neue Listenlänge zurück.
    lst.append(val)
    return len(lst)

# 84. Beliebig viele Argumente (*args) (day9_args)
def sum_all(*args):
    """Schreibe eine Funktion sum_all(*args), die beliebig viele Zahlen als
    Argumente entgegennimmt und deren Summe zurückgibt. sum_all(1, 2, 3,
    4) ergibt 10, sum_all(5) ergibt 5.

    >>> sum_all(1, 2, 3, 4)
    10
    >>> sum_all(5)
    5
    >>> sum_all()
    0
    """
    # Praxisbeispiel: Wie eine Hilfsfunktion, die beliebig viele Einzelbeträge entgegennimmt, ohne vorher eine Liste bauen zu müssen.
    # *args sammelt beliebig viele Positionsargumente als Tupel; sum(args) addiert alle Elemente dieses Tupels (leer ergibt 0).
    return sum(args)

# 85. Keyword-Argumente formatieren (**kwargs) (day9_kwargs)
def format_kwargs(**kwargs):
    """Schreibe eine Funktion format_kwargs(**kwargs), die alle übergebenen
    Keyword- Argumente in einen String der Form "key=value, key2=value2"
    umwandelt.

    >>> format_kwargs(b=2, a=1)
    'a=1, b=2'
    >>> format_kwargs()
    ''
    >>> format_kwargs(z="ok", a=False)
    'a=False, z=ok'
    """
    # Praxisbeispiel: Wie das Bauen von URL-Abfrageparametern oder Log-Metadaten aus beliebigen benannten Feldern.
    # **kwargs sammelt alle benannten Argumente als Dictionary; sorted(kwargs) sortiert die Schlüssel alphabetisch, danach werden "schlüssel=wert"-Paare mit ", " verbunden.
    return ", ".join(f"{k}={kwargs[k]}" for k in sorted(kwargs))

# 86. Kombinierte Argumente (day9_combined_args)
def count_arguments(*args, **kwargs):
    """Schreibe eine Funktion count_arguments(*args, **kwargs), die zählt, wie
    viele Argumente insgesamt übergeben wurden, Positions- und Keyword-
    Argumente zusammen.

    >>> count_arguments(1, 2, 3, a=4, b=5)
    5
    >>> count_arguments()
    0
    >>> count_arguments(a=1)
    1
    """
    # Praxisbeispiel: Wie eine Wrapper- oder Logging-Funktion, die zählt, wie viele Parameter an einen Aufruf übergeben wurden.
    # len(args) zählt die Positionsargumente im Tupel, len(kwargs) zählt die benannten Argumente im Dictionary; die Summe ist die Gesamtanzahl.
    return len(args) + len(kwargs)

# 87. Potenz mit Standardwert (day9_default_args)
def power_with_default(base, exp=2):
    """Schreibe eine Funktion power_with_default(base, exp=2), die base hoch
    exp berechnet.

    >>> power_with_default(3)
    9
    >>> power_with_default(2, 3)
    8
    >>> power_with_default(5, 0)
    1
    """
    # Praxisbeispiel: Wie eine Rechenfunktion mit sinnvollem Standardwert (Quadrieren), der bei Bedarf überschrieben werden kann.
    # Berechnet base hoch exp; ohne zweites Argument wird automatisch der Standardexponent exp=2 (Quadrat) verwendet.
    return base ** exp

# 88. Gruß mit Titel (day9_keyword_only)
def greet_person(name, *, title="Mr."):
    """Schreibe eine Funktion greet_person(name, *, title="Mr."), die einen
    Gruß der Form "Hello Titel Name" zurückgibt.

    >>> greet_person("Smith", title="Dr.")
    'Hello Dr. Smith'
    >>> greet_person("Doe")
    'Hello Mr. Doe'
    >>> greet_person("Lee", title="Ms.")
    'Hello Ms. Lee'
    """
    # Praxisbeispiel: Wie eine Anrede- oder E-Mail-Funktion mit erzwungenem Keyword-Parameter gegen versehentliche Verwechslungen.
    # Der Stern (*) in der Parameterliste erzwingt, dass title nur benannt (title="...") übergeben werden darf; der f-String baut den Gruß zusammen.
    return f"Hello {title} {name}"

# 89. Multiplikator-Fabrik (day9_factory)
def multiplier_factory(factor):
    """Schreibe eine Funktion multiplier_factory(factor), die selbst eine
    Funktion zurückgibt.

    >>> double = multiplier_factory(2)
    >>> double(5)
    10
    >>> multiplier_factory(0)(99)
    0
    >>> multiplier_factory(-3)(4)
    -12
    """
    # Praxisbeispiel: Wie das Erzeugen vorkonfigurierter Umrechnungsfunktionen (z. B. fester Wechselkurs oder Rabattfaktor).
    # Innere Funktion (Closure): sie merkt sich den Wert von factor aus der äußeren Funktion, auch nachdem multiplier_factory beendet wurde.
    def multiply(value):
        return value * factor

    # Gibt die Funktion selbst zurück (ohne Klammern, da sie erst später beim Aufrufer ausgeführt werden soll).
    return multiply

# 90. Rekursive Fakultät (day9_recursive)
def factorial(n):
    """Schreibe eine Funktion factorial(n), die die Fakultät von n rekursiv
    berechnet, also so, dass sich die Funktion selbst aufruft.

    >>> factorial(4)
    24
    >>> factorial(0)
    1
    >>> factorial(1)
    1
    """
    # Praxisbeispiel: Wie rekursive Berechnungen in der Kombinatorik oder das Durchlaufen verschachtelter Ordnerstrukturen.
    # Abbruchbedingung (Basisfall) der Rekursion: 0! und 1! sind per Definition 1, damit sich die Funktion nicht endlos weiter aufruft.
    if n <= 1:
        return 1
    # Rekursiver Schritt: multipliziert n mit der Fakultät der nächstkleineren Zahl n - 1.
    return n * factorial(n - 1)


# ==========================================================================
# Challenges (91 bis 111)
# ==========================================================================

# 91. Escape-Room: Klammercode (challenge_balanced_brackets)
def balanced_brackets(text):
    """Prüfe einen Escape-Room-Code mit einem Stack.

    >>> balanced_brackets("door{key[2](x)}")
    True
    >>> balanced_brackets("([)]")
    False
    >>> balanced_brackets("")
    True
    >>> balanced_brackets("key]")
    False
    >>> balanced_brackets("((")
    False
    """
    # Praxisbeispiel: Wie die Syntaxprüfung in einem Code-Editor (z. B. VS Code), die per Stack prüft, ob alle Klammern sauber schließen.
    # Zuordnung jeder schließenden Klammer zur passenden öffnenden Klammer.
    pairs = {")": "(", "]": "[", "}": "{"}
    # Menge aller gültigen öffnenden Klammern für schnelles Nachschlagen mit 'in'.
    openings = set(pairs.values())
    # Liste als Stack (Stapelspeicher): das zuletzt hinzugefügte Element wird mit .pop() zuerst wieder entnommen (LIFO).
    stack = []
    for ch in text:
        if ch in openings:
            # Öffnende Klammer oben auf den Stack legen.
            stack.append(ch)
        elif ch in pairs:
            # Bei einer schließenden Klammer muss der Stack gefüllt sein und das oberste Element exakt zur schließenden Klammer passen.
            if not stack or stack.pop() != pairs[ch]:
                return False
    # Am Ende ist der Text nur gültig, wenn keine offene Klammer mehr auf dem Stack übrig ist (leerer Stack -> True).
    return not stack

# 92. Crafting: Reicht dein Inventar? (challenge_crafting_inventory)
def can_craft(recipe, inventory):
    """Prüfe, ob dein Inventar alle Zutaten eines Rezepts in ausreichender
    Menge enthält. recipe und inventory sind Dictionaries mit
    Materialnamen als Strings und nichtnegativen ganzzahligen Mengen.

    >>> can_craft({"wood": 3, "iron": 2}, {"wood": 5, "iron": 2})
    True
    >>> can_craft({"wood": 3}, {"wood": 2})
    False
    >>> can_craft({"gem": 1}, {})
    False
    >>> can_craft({}, {"stone": 2})
    True
    >>> can_craft({"gem": 0}, {})
    True
    >>> recipe = {"wood": 2}; bag = {"wood": 3}; result = can_craft(recipe, bag); (result, recipe, bag)
    (True, {'wood': 2}, {'wood': 3})
    """
    # Praxisbeispiel: Wie eine Lagerbestands-Prüfung im ERP-System, ob alle Bauteile für einen Produktionsauftrag vorrätig sind.
    # recipe.items() liefert alle (Zutat, benötigte_Menge)-Paare; inventory.get(item, 0) gibt 0 zurück, wenn eine Zutat im Inventar fehlt.
    # all(...) prüft, ob der Vorrat für jede einzelne Zutat ausreicht.
    return all(inventory.get(item, 0) >= amount for item, amount in recipe.items())

# 93. Mission Control: Zeitfenster bündeln (challenge_merge_intervals)
def merge_intervals(intervals):
    """Fasse überlappende oder sich berührende Zeitfenster zusammen.

    >>> merge_intervals([(5, 7), (1, 3), (2, 6)])
    [(1, 7)]
    >>> merge_intervals([(1, 3), (3, 5), (8, 9)])
    [(1, 5), (8, 9)]
    >>> merge_intervals([])
    []
    >>> merge_intervals([(1, 10), (2, 3), (1, 10)])
    [(1, 10)]
    >>> windows = [(4, 5), (1, 2)]; result = merge_intervals(windows); (windows, result)
    ([(4, 5), (1, 2)], [(1, 2), (4, 5)])
    """
    # Praxisbeispiel: Wie eine Kalender-App, die überlappende Besprechungen zu zusammenhängenden Belegt-Blöcken zusammenfasst.
    # Leere Eingabe sofort als leere Liste zurückgeben.
    if not intervals:
        return []
    # Sortiert die Zeitfenster nach Startzeit (bei gleichem Start nach Endzeit), ohne die Originalliste zu verändern.
    sorted_iv = sorted(intervals)
    # Startet die Ergebnisliste mit dem ersten (frühesten) Zeitfenster.
    merged = [sorted_iv[0]]
    # Durchläuft alle weiteren Zeitfenster ab Index 1 und entpackt jedes Tupel in start und end.
    for start, end in sorted_iv[1:]:
        # Holt das zuletzt zusammengeführte Zeitfenster (Index -1) zum Vergleich.
        prev_start, prev_end = merged[-1]
        if start <= prev_end:
            # Überlappung oder Berührung: verlängert das Ende auf den größeren der beiden Endwerte.
            merged[-1] = (prev_start, max(prev_end, end))
        else:
            # Kein Zusammenhang zum vorherigen Fenster: als neues eigenes Zeitfenster anhängen.
            merged.append((start, end))
    return merged

# 94. Arcade: Die Bestenliste (challenge_leaderboard)
def top_players(scores, limit=3):
    """Erstelle eine Bestenliste aus einer Liste von Tupeln (name, points).

    >>> top_players([("Ada", 10), ("Ben", 20), ("Ada", 15)])
    [('Ada', 25), ('Ben', 20)]
    >>> top_players([("Zoe", 5), ("Ada", 5), ("Ben", 9)], 2)
    [('Ben', 9), ('Ada', 5)]
    >>> top_players([], 3)
    []
    >>> top_players([("Ada", 10)], 0)
    []
    >>> top_players([("Ada", -3), ("Ben", -1)])
    [('Ben', -1), ('Ada', -3)]
    >>> scores = [("Ada", 1), ("Ada", 2)]; result = top_players(scores); scores
    [('Ada', 1), ('Ada', 2)]
    """
    # Praxisbeispiel: Wie eine Rangliste im Webshop oder Spiel, die nach Punktzahl absteigend und bei Gleichstand alphabetisch sortiert.
    # Wenn kein Platz gewünscht ist (limit <= 0) oder keine Punkte vorliegen, bleibt die Bestenliste leer.
    if limit <= 0 or not scores:
        return []
    # Sammelt die Gesamtpunktzahl pro Spielername in einem Dictionary.
    totals = {}
    for name, points in scores:
        # .get(name, 0) startet bei 0, falls der Spieler zum ersten Mal vorkommt, und addiert die Punkte.
        totals[name] = totals.get(name, 0) + points
    # Sortiert alle (name, gesamtpunkte)-Paare: zuerst nach -item[1] (höchste Punkte zuerst), bei Gleichstand alphabetisch nach item[0] (Name).
    ranked = sorted(totals.items(), key=lambda item: (-item[1], item[0]))
    # Slicing [:limit] schneidet die Liste auf die obersten limit Einträge zu.
    return ranked[:limit]

# 95. Labyrinth: Der kürzeste Weg (challenge_maze_path)
def shortest_path(grid, start, goal):
    """Finde mit Breitensuche die minimale Anzahl Schritte von start zu goal.
    grid ist eine rechteckige Liste gleich langer Strings: . ist
    begehbar, # ist eine Wand.

    >>> shortest_path(["...", ".#.", "..."], (0, 0), (2, 2))
    4
    >>> shortest_path([".#.", "###", "..."], (0, 0), (2, 2))
    -1
    >>> shortest_path(["."], (0, 0), (0, 0))
    0
    >>> shortest_path(["#"], (0, 0), (0, 0))
    -1
    >>> shortest_path([], (0, 0), (0, 0))
    -1
    >>> shortest_path([".#...", ".#.#.", "...#."], (0, 0), (0, 4))
    8
    """
    # Praxisbeispiel: Wie eine Routen- oder Netzwerksuche per Warteschlange (deque: erster Eintrag zuerst), die den kürzesten Weg findet.
    # Leeres Gitter oder leere erste Zeile bedeutet: kein Weg möglich.
    if not grid or not grid[0]:
        return -1
    # Anzahl der Zeilen (rows) und Spalten (cols) sowie Start- und Zielkoordinaten entpacken.
    rows, cols = len(grid), len(grid[0])
    sr, sc = start
    gr, gc = goal
    # Prüfen, ob Start und Ziel innerhalb der Gittergrenzen liegen.
    if not (0 <= sr < rows and 0 <= sc < cols and 0 <= gr < rows and 0 <= gc < cols):
        return -1
    # Sowohl Start- als auch Zielfeld müssen begehbar (".") sein.
    if grid[sr][sc] != "." or grid[gr][gc] != ".":
        return -1
    # Wenn Start und Ziel identisch sind, werden 0 Schritte benötigt.
    if start == goal:
        return 0
    # deque ist eine doppelseitige Warteschlange (Queue) für die Breitensuche (BFS): speichert (Zeile, Spalte, bisherige_Schritte).
    queue = deque([(sr, sc, 0)])
    # visited merkt sich bereits besuchte Koordinaten als Set, damit kein Feld doppelt geprüft wird.
    visited = {(sr, sc)}
    while queue:
        # .popleft() entnimmt das älteste Element vorn (FIFO); so werden alle Felder nach wachsender Schrittzahl geprüft.
        r, c, dist = queue.popleft()
        # Prüft die vier Nachbarrichtungen: oben (-1, 0), unten (1, 0), links (0, -1), rechts (0, 1).
        for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == "." and (nr, nc) not in visited:
                # Sobald das Ziel erreicht wird, ist dist + 1 wegen der Breitensuche garantiert die kürzeste Distanz.
                if (nr, nc) == (gr, gc):
                    return dist + 1
                visited.add((nr, nc))
                queue.append((nr, nc, dist + 1))
    # Warteschlange leer ohne Zieltreffer: kein begehbarer Weg vorhanden.
    return -1

# 96. Pixel-Daten: Lauflängenkodierung (challenge_run_length)
def encode_runs(text):
    """Komprimiere aufeinanderfolgende gleiche Zeichen eines Strings als Tupel
    (character, count).

    >>> encode_runs("aaabbc")
    [('a', 3), ('b', 2), ('c', 1)]
    >>> encode_runs("aba")
    [('a', 1), ('b', 1), ('a', 1)]
    >>> encode_runs("")
    []
    >>> encode_runs("AAa 11")
    [('A', 2), ('a', 1), (' ', 1), ('1', 2)]
    >>> encode_runs("z")
    [('z', 1)]
    """
    # Praxisbeispiel: Wie eine einfache Bild- oder Fax-Kompression (Run-Length Encoding), die lange Folgen gleicher Pixel verkürzt speichert.
    # Leerer String ergibt eine leere Liste ohne Läufe.
    if not text:
        return []
    runs = []
    # Startet den ersten Lauf mit dem ersten Zeichen und Zähler 1.
    current = text[0]
    count = 1
    # Durchläuft alle weiteren Zeichen ab Index 1.
    for ch in text[1:]:
        if ch == current:
            # Gleiches Zeichen wie zuvor: Zähler für den laufenden Abschnitt erhöhen.
            count += 1
        else:
            # Zeichenwechsel: abgeschlossenen Lauf speichern und neuen Lauf mit ch starten.
            runs.append((current, count))
            current = ch
            count = 1
    # Nach der Schleife muss der letzte noch offene Lauf ebenfalls angehängt werden.
    runs.append((current, count))
    return runs

# 97. Server-Detektiv: Logs auswerten (challenge_log_summary)
def summarize_logs(lines):
    """Zähle gültige Logzeilen pro Schweregrad. lines ist eine Liste von
    Strings.

    >>> summarize_logs(["INFO boot", "ERROR disk", "WARN warm", "INFO ready"])
    {'INFO': 2, 'WARN': 1, 'ERROR': 1}
    >>> summarize_logs(["DEBUG detail", "ERROR", "", "info boot"])
    {'INFO': 0, 'WARN': 0, 'ERROR': 0}
    >>> summarize_logs([])
    {'INFO': 0, 'WARN': 0, 'ERROR': 0}
    >>> summarize_logs(["  WARN   hot  ", "INFO ok", "ERROR   "])
    {'INFO': 1, 'WARN': 1, 'ERROR': 0}
    """
    # Praxisbeispiel: Wie ein Monitoring-Dashboard, das Server-Logs nach INFO-, WARN- und ERROR-Meldungen auswertet.
    # Initialisiert die Zähler für die drei erlaubten Schweregrade mit 0.
    counts = {"INFO": 0, "WARN": 0, "ERROR": 0}
    for line in lines:
        # .strip() entfernt äußere Leerzeichen; .split(None, 1) trennt am ersten Whitespace in maximal 2 Teile: [Schweregrad, Nachricht].
        parts = line.strip().split(None, 1)
        # Gültig nur, wenn es 2 Teile gibt, der erste ein bekannter Schweregrad ist und die Nachricht nicht leer ist.
        if len(parts) == 2 and parts[0] in counts and parts[1].strip():
            counts[parts[0]] += 1
    return counts

# 98. Questplaner: Abhängigkeiten auflösen (challenge_dependency_order)
def build_order(dependencies):
    """Bestimme eine gültige Reihenfolge für Quests. dependencies ist ein
    Dictionary: Jeder Schlüssel ist ein Questname (String), jeder Wert
    eine Liste der zuerst zu erledigenden Quests.

    >>> build_order({"boss": ["key"], "key": ["map"], "map": []})
    ['map', 'key', 'boss']
    >>> build_order({"b": [], "a": [], "c": ["a"]})
    ['a', 'b', 'c']
    >>> build_order({"a": ["b"], "b": ["a"], "free": []})
    []
    >>> build_order({})
    []
    >>> build_order({"a": ["a"]})
    []
    >>> build_order({"c": [], "b": ["a", "a"], "a": []})
    ['a', 'b', 'c']
    >>> quests = {"b": ["a"], "a": []}; result = build_order(quests); quests
    {'b': ['a'], 'a': []}
    """
    # Praxisbeispiel: Wie ein Paketmanager (z. B. pip oder npm) mit Prioritätswarteschlange (heapq), der Abhängigkeiten in gültiger Reihenfolge installiert.
    # Ohne Abhängigkeiten gibt es keine Quests zu ordnen.
    if not dependencies:
        return []
    # Sammelt alle vorkommenden Questnamen als Menge (sowohl Schlüssel als auch Einträge in den Abhängigkeitslisten).
    nodes = set(dependencies.keys())
    for deps in dependencies.values():
        nodes.update(deps)
    # indegree zählt pro Quest, wie viele Vorbedingungen noch offen sind; dependents speichert, welche Quests von einer Quest abhängen.
    indegree = {n: 0 for n in nodes}
    dependents = {n: [] for n in nodes}
    for node, deps in dependencies.items():
        # set(deps) entfernt doppelte Vorbedingungen, damit sie nicht mehrfach gezählt werden.
        for dep in set(deps):
            dependents[dep].append(node)
            indegree[node] += 1
    # Alle sofort startbaren Quests (0 offene Vorbedingungen) kommen in einen Min-Heap (heapq liefert stets den alphabetisch kleinsten Namen zuerst).
    heap = [n for n, deg in indegree.items() if deg == 0]
    heapq.heapify(heap)
    order = []
    # Topologische Sortierung (Kahn-Algorithmus): immer die alphabetisch kleinste freigeschaltete Quest erledigen.
    while heap:
        node = heapq.heappop(heap)
        order.append(node)
        # Für jede Folge-Quest die Zahl offener Vorbedingungen um 1 verringern; bei 0 wird sie freigeschaltet und in den Heap gelegt.
        for nxt in dependents[node]:
            indegree[nxt] -= 1
            if indegree[nxt] == 0:
                heapq.heappush(heap, nxt)
    # Nur wenn alle Quests eingeordnet wurden, war der Graph zyklenfrei; bei einem Zyklus (z. B. a -> b -> a) wird [] zurückgegeben.
    return order if len(order) == len(nodes) else []

# 99. JSON-Schatzsuche: Verschachtelte Werte (challenge_nested_lookup)
def nested_get(data, path, default=None):
    """Lies einen Wert aus verschachtelten Dictionaries und Listen. path ist
    eine Liste aus String-Schlüsseln für Dictionaries und nichtnegativen
    ganzzahligen Indizes für Listen.

    >>> nested_get({"crew": [{"name": "Ada"}]}, ["crew", 0, "name"])
    'Ada'
    >>> nested_get({"crew": []}, ["crew", 0], "missing")
    'missing'
    >>> nested_get({"score": None}, ["score"], 99) is None
    True
    >>> nested_get(42, [])
    42
    >>> nested_get({"score": 10}, ["score", "x"], "missing")
    'missing'
    >>> nested_get([1], ["0"], "missing")
    'missing'
    >>> nested_get({}, ["unknown"]) is None
    True
    """
    # Praxisbeispiel: Wie das sichere Auslesen tief verschachtelter JSON-Antworten einer Web-API ohne Absturz bei fehlenden Feldern.
    # current verfolgt die aktuelle Position innerhalb der verschachtelten Datenstruktur.
    current = data
    # Arbeitet den Pfad Schritt für Schritt ab.
    for step in path:
        if isinstance(current, dict):
            # Bei einem Dictionary prüfen, ob der Schlüssel existiert; falls ja, in den Wert absteigen.
            if step in current:
                current = current[step]
            else:
                return default
        elif isinstance(current, list):
            # Bei einer Liste muss step eine echte Ganzzahl sein (nicht bool, da bool in Python von int erbt) und im gültigen Indexbereich liegen.
            if isinstance(step, int) and not isinstance(step, bool) and 0 <= step < len(current):
                current = current[step]
            else:
                return default
        else:
            # Wenn current weder Dictionary noch Liste ist (z. B. eine Zahl), lässt sich der restliche Pfad nicht weiter auflösen.
            return default
    # Wurde der gesamte Pfad erfolgreich durchlaufen, wird der gefundene Wert zurückgegeben (auch wenn er None ist).
    return current

# 100. Gaming-Analytics: Sessions erkennen (challenge_session_groups)
def group_sessions(timestamps, gap=30):
    """Gruppiere Ereignisse zu Sessions. timestamps ist eine unsortierte Liste
    nichtnegativer ganzzahliger Zeitpunkte in Minuten.

    >>> group_sessions([65, 0, 10, 35])
    [[0, 10, 35, 65]]
    >>> group_sessions([80, 0, 10, 45])
    [[0, 10], [45], [80]]
    >>> group_sessions([])
    []
    >>> group_sessions([2, 1, 1], 0)
    [[1, 1], [2]]
    >>> group_sessions([30, 0], 30)
    [[0, 30]]
    >>> times = [40, 0]; result = group_sessions(times); (times, result)
    ([40, 0], [[0], [40]])
    """
    # Praxisbeispiel: Wie Web-Analytics (z. B. Matomo), die Klicks eines Nutzers ab einer Inaktivitätspause als neue Sitzung trennen.
    # Leere Zeitstempel-Liste ergibt keine Sessions.
    if not timestamps:
        return []
    # Sortiert die Zeitpunkte aufsteigend in eine neue Liste, ohne die Eingabeliste zu verändern.
    ordered = sorted(timestamps)
    # Startet die erste Session mit dem frühesten Zeitpunkt.
    sessions = [[ordered[0]]]
    # Prüft jeden weiteren Zeitpunkt ab Index 1 gegen den letzten Zeitpunkt der aktuellen Session (sessions[-1][-1]).
    for ts in ordered[1:]:
        if ts - sessions[-1][-1] <= gap:
            # Abstand liegt innerhalb der erlaubten Lücke gap: zur aktuellen Session hinzufügen.
            sessions[-1].append(ts)
        else:
            # Abstand ist größer als gap: eine neue Session beginnen.
            sessions.append([ts])
    return sessions

# 101. Module: Kreise mit math (challenge_module_math)
def circle_stats(radius):
    """Gibt Fläche und Umfang eines Kreises gerundet zurück.

    >>> circle_stats(1)
    (3.14, 6.28)
    >>> circle_stats(2.5)
    (19.63, 15.71)
    >>> circle_stats(0)
    (0.0, 0.0)
    >>> circle_stats(10)
    (314.16, 62.83)
    """
    # Praxisbeispiel: Wie eine CAD- oder Grafik-App, die mit dem math-Modul Fläche und Umfang runder Bauteile berechnet.
    # Fläche = pi * r^2, mit round(..., 2) auf zwei Nachkommastellen gerundet (math.pi stammt aus dem Modul math).
    area = round(math.pi * radius * radius, 2)
    # Umfang = 2 * pi * r, ebenfalls auf zwei Nachkommastellen gerundet.
    circumference = round(2 * math.pi * radius, 2)
    # Beide Werte als Tupel zurückgeben.
    return (area, circumference)

# 102. Module: Countdown mit datetime (challenge_module_datetime)
def days_between(start_iso, end_iso):
    """Gibt die Tage zwischen zwei ISO-Daten zurück.

    >>> days_between("2026-01-01", "2026-01-31")
    30
    >>> days_between("2026-03-01", "2026-03-01")
    0
    >>> days_between("2026-12-31", "2026-01-01")
    -364
    >>> days_between("2024-02-28", "2024-03-01")
    2
    """
    # Praxisbeispiel: Wie eine Buchungs- oder Fristen-App, die mit datetime die exakte Anzahl Tage zwischen zwei Datumsangaben berechnet.
    # date.fromisoformat(...) wandelt einen Datumsstring im Format "JJJJ-MM-TT" in ein date-Objekt um (inkl. Schaltjahreslogik).
    start = date.fromisoformat(start_iso)
    end = date.fromisoformat(end_iso)
    # Die Differenz zweier date-Objekte ist ein timedelta-Objekt; .days liest die ganzzahlige Anzahl Tage aus.
    return (end - start).days

# 103. Module: Auswertung mit collections (challenge_module_collections)
def top_items(items, n):
    """Gibt die n häufigsten Einträge mit Anzahl zurück.

    >>> top_items(["a", "b", "a", "c", "b", "a"], 2)
    [('a', 3), ('b', 2)]
    >>> top_items(["x", "y"], 5)
    [('x', 1), ('y', 1)]
    >>> top_items([], 3)
    []
    >>> top_items(["b", "a", "b", "a"], 1)
    [('b', 2)]
    """
    # Praxisbeispiel: Wie eine Fehlerstatistik im Server-Log mit Counter, die zählt, welche Einträge am häufigsten auftraten.
    # Counter(items) zählt automatisch die Häufigkeit jedes Elements; .most_common(n) liefert die n häufigsten Paare (Element, Anzahl).
    return Counter(items).most_common(n)

# 104. Module: Reproduzierbarer Zufall (challenge_module_random)
def seeded_scores(seed, count):
    """Gibt count reproduzierbare Zufallszahlen zurück.

    >>> seeded_scores(42, 3)
    [0.6394, 0.025, 0.275]
    >>> seeded_scores(42, 3) == seeded_scores(42, 3)
    True
    >>> len(seeded_scores(7, 5))
    5
    >>> seeded_scores(1, 1)
    [0.1344]
    """
    # Praxisbeispiel: Wie automatisierte Tests oder Spielwelten mit festem Seed, die bei jedem Lauf exakt dieselben Zufallswerte liefern.
    # random.seed(seed) setzt den Startwert des Zufallszahlengenerators, damit derselbe Seed immer dieselbe Zahlenfolge liefert.
    random.seed(seed)
    # Erzeugt count Zufallszahlen zwischen 0.0 und 1.0 (random.random()), gerundet auf 4 Nachkommastellen; '_' zeigt eine ungenutzte Laufvariable an.
    return [round(random.random(), 4) for _ in range(count)]

# 105. Module: Eigenes Modul importieren (challenge_module_gamestats)
def player_badge(name, xp):
    """Gibt ein Abzeichen mit Level und Rang zurück.

    >>> player_badge("Ada", 0)
    'Ada | Level 1 (Neuling)'
    >>> player_badge("Ben", 450)
    'Ben | Level 4 (Neuling)'
    >>> player_badge("Cid", 500)
    'Cid | Level 5 (Veteran)'
    >>> player_badge("Dee", 1200)
    'Dee | Level 12 (Legende)'
    """
    # Praxisbeispiel: Wie das Auslagern gemeinsamer Berechnungslogik in ein eigenes Python-Modul, damit mehrere Programmteile sie nutzen.
    # Ruft Hilfsfunktionen aus dem eigenen importierten Modul gamestats auf, um Level und Rangtitel zu bestimmen.
    level = gamestats.level_for_xp(xp)
    rank = gamestats.rank_name(level)
    # Formatiert alle Angaben per f-String zum fertigen Abzeichen-Text.
    return f"{name} | Level {level} ({rank})"

# 106. Klassen: Bankkonto (challenge_class_bankaccount)
class BankAccount:
    """Verwaltet ein einfaches Bankkonto mit Ein- und Auszahlungen.

    >>> acc = BankAccount("Ada", 100)
    >>> acc.balance
    100
    >>> acc.deposit(50)
    >>> acc.balance
    150
    >>> acc.withdraw(30)
    True
    >>> acc.balance
    120
    >>> acc.withdraw(200)
    False
    >>> acc.balance
    120
    >>> BankAccount("Ben").balance
    0
    >>> BankAccount("Cid", 5).withdraw(5)
    True
    """
    # Praxisbeispiel: Wie ein Konto-Objekt im Online-Banking, das Kontostand und Buchungsregeln sicher an einer Stelle bündelt.
    def __init__(self, owner, balance=0):
        # Konstruktor: wird beim Erstellen eines BankAccount-Objekts aufgerufen und speichert Inhaber und Startguthaben als Instanzattribute.
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        # Erhöht den Kontostand (self.balance) dieses konkreten Kontos um amount.
        self.balance += amount

    def withdraw(self, amount):
        # Prüft, ob genügend Guthaben vorhanden ist; nur dann wird abgebucht und True zurückgegeben, sonst bleibt der Stand unverändert (False).
        if amount <= self.balance:
            self.balance -= amount
            return True
        return False

# 107. Klassen: Rechteck (challenge_class_rectangle)
class Rectangle:
    """Rechteck mit Fläche, Umfang und String-Darstellung.

    >>> r = Rectangle(3, 4)
    >>> r.area()
    12
    >>> r.perimeter()
    14
    >>> r.is_square()
    False
    >>> str(r)
    'Rectangle(3 x 4)'
    >>> Rectangle(5, 5).is_square()
    True
    >>> Rectangle(2, 6).area()
    12
    """
    # Praxisbeispiel: Wie ein UI-Rahmen oder eine Grafik-Komponente, die ihre Abmessungen samt Flächen- und Umfangsberechnung selbst kennt.
    def __init__(self, width, height):
        # Speichert Breite und Höhe am neu erzeugten Rechteck-Objekt (self).
        self.width = width
        self.height = height

    def area(self):
        # Berechnet die Fläche (Breite mal Höhe).
        return self.width * self.height

    def perimeter(self):
        # Berechnet den Umfang (zweimal die Summe aus Breite und Höhe).
        return 2 * (self.width + self.height)

    def is_square(self):
        # Ein Rechteck ist genau dann ein Quadrat, wenn Breite und Höhe gleich sind.
        return self.width == self.height

    def __str__(self):
        # Spezialmethode (Dunder-Methode): legt fest, welchen Text str(r) oder print(r) für das Objekt ausgibt.
        return f"Rectangle({self.width} x {self.height})"

# 108. Klassen: Playlist (challenge_class_playlist)
class Playlist:
    """Playlist mit len()- und in-Unterstützung.

    >>> pl = Playlist()
    >>> len(pl)
    0
    >>> pl.add("Song A")
    >>> pl.add("Song B")
    >>> len(pl)
    2
    >>> "Song A" in pl
    True
    >>> "Song C" in pl
    False
    >>> pl2 = Playlist()
    >>> pl2.add("Song C")
    >>> len(pl2)
    1
    >>> len(Playlist())
    0
    """
    # Praxisbeispiel: Wie eine Wiedergabeliste in einer Musik-App, die eigene Daten kapselt und sich mit len() und in wie eine Standard-Sammlung verhält.
    def __init__(self):
        # Jede Playlist erhält beim Erstellen ihre eigene, anfangs leere Liste für Songtitel.
        self.songs = []

    def add(self, song):
        # Fügt einen neuen Songtitel ans Ende der internen Liste self.songs an.
        self.songs.append(song)

    def __len__(self):
        # Spezialmethode: wird automatisch von len(pl) aufgerufen und liefert die Anzahl der Songs.
        return len(self.songs)

    def __contains__(self, song):
        # Spezialmethode: wird automatisch bei 'song in pl' aufgerufen und prüft, ob der Song in self.songs enthalten ist.
        return song in self.songs

# 109. Vererbung: Magier im Abenteuer (challenge_inheritance_mage)
class Character:
    def __init__(self, name, health):
        # Basisklasse: speichert gemeinsame Attribute (Name und Lebenspunkte) für alle Charaktere.
        self.name = name
        self.health = health

    def describe(self):
        # Standardbeschreibung eines Charakters mit Name und Lebenspunkten (HP).
        return f"{self.name} | HP: {self.health}"


class Mage(Character):
    """Erweitert einen Charakter um Mana und Zauberkosten.

    >>> mage = Mage("Ada", 80, 30)
    >>> isinstance(mage, Character)
    True
    >>> (mage.name, mage.health, mage.mana)
    ('Ada', 80, 30)
    >>> mage.describe()
    'Ada | HP: 80 | MP: 30'
    >>> mage.cast(10)
    True
    >>> mage.mana
    20
    >>> mage.cast(21)
    False
    >>> mage.describe()
    'Ada | HP: 80 | MP: 20'
    >>> Mage("Ben", 50, 5).cast(5)
    True
    >>> Mage("Cid", 0, 0).cast(0)
    True
    >>> Mage("Dee", 10, 0).cast(1)
    False
    >>> Character("NPC", 100).describe()
    'NPC | HP: 100'
    """
    # Praxisbeispiel: Wie spezialisierte Rollen in einer Software (Vererbung), die gemeinsame Basisdaten übernehmen und eigene Fähigkeiten ergänzen.
    def __init__(self, name, health, mana):
        # super().__init__(...) ruft den Konstruktor der Elternklasse Character auf, um name und health zu setzen.
        super().__init__(name, health)
        # Ergänzt das zusätzliche Attribut mana, das nur Magier besitzen.
        self.mana = mana

    def describe(self):
        # Überschreibt describe(): holt per super().describe() den Basistext von Character und hängt die Manapunkte (MP) an.
        return f"{super().describe()} | MP: {self.mana}"

    def cast(self, cost):
        # Prüft, ob genug Mana für den Zauber vorhanden ist; zieht cost bei Erfolg ab und liefert True, sonst False.
        if cost <= self.mana:
            self.mana -= cost
            return True
        return False

# 110. Vererbung: Benachrichtigungskette (challenge_inheritance_notifications)
class Notification:
    def __init__(self, message):
        # Basisklasse speichert den Nachrichtentext.
        self.message = message

    def render(self):
        # Gibt die Nachricht unverändert als Text zurück.
        return self.message

    def send(self):
        # Ruft self.render() auf; dank Polymorphie wird bei Unterklassen automatisch deren eigene render()-Methode genutzt.
        return self.render()


class EmailNotification(Notification):
    def __init__(self, message, recipient):
        # Übergibt message an den Konstruktor der Elternklasse Notification und speichert zusätzlich den Empfänger.
        super().__init__(message)
        self.recipient = recipient

    def render(self):
        # Überschreibt render(), um den Empfänger vor den Nachrichtentext zu setzen.
        return f"To {self.recipient}: {self.message}"


class UrgentNotification(EmailNotification):
    """Erweitert eine E-Mail-Benachrichtigung um einen Dringlichkeitshinweis.

    >>> Notification("Hello").send()
    'Hello'
    >>> email = EmailNotification("Meeting", "ada@example.com")
    >>> (email.message, email.recipient)
    ('Meeting', 'ada@example.com')
    >>> email.render()
    'To ada@example.com: Meeting'
    >>> email.send()
    'To ada@example.com: Meeting'
    >>> urgent = UrgentNotification("Server down", "ops@example.com")
    >>> isinstance(urgent, EmailNotification) and isinstance(urgent, Notification)
    True
    >>> urgent.render()
    '[URGENT] To ops@example.com: Server down'
    >>> urgent.send()
    '[URGENT] To ops@example.com: Server down'
    >>> UrgentNotification("", "ben@example.com").send()
    '[URGENT] To ben@example.com: '
    >>> EmailNotification("OK", "cid@example.com").send()
    'To cid@example.com: OK'
    """
    # Praxisbeispiel: Wie ein mehrstufiges Benachrichtigungssystem (Standard -> E-Mail -> Eilmeldung), das Ausgabeformate per Vererbung schrittweise erweitert.

    def render(self):
        # Erweitert die render()-Ausgabe der direkten Elternklasse EmailNotification um das Präfix "[URGENT] ".
        return f"[URGENT] {super().render()}"

# 111. Schach: Anfangsaufstellung (challenge_chess_board)
def brett_erstellen():
    """Gibt ein neues 8×8-Brett mit ♔♕♖♗♘♙, ♚♛♜♝♞♟︎ und ⬜⬛ zurück.

    >>> isinstance(brett_erstellen(), list)
    True
    >>> len(brett_erstellen())
    8
    >>> all(isinstance(reihe, list) and len(reihe) == 8 for reihe in brett_erstellen())
    True
    >>> all(isinstance(feld, str) for reihe in brett_erstellen() for feld in reihe)
    True
    >>> brett_erstellen()[0]
    ['♜', '♞', '♝', '♛', '♚', '♝', '♞', '♜']
    >>> brett_erstellen()[1]
    ['♟︎', '♟︎', '♟︎', '♟︎', '♟︎', '♟︎', '♟︎', '♟︎']
    >>> brett_erstellen()[6]
    ['♙', '♙', '♙', '♙', '♙', '♙', '♙', '♙']
    >>> brett_erstellen()[7]
    ['♖', '♘', '♗', '♕', '♔', '♗', '♘', '♖']
    >>> for reihe in brett_erstellen():
    ...     print(" ".join(reihe))
    ♜ ♞ ♝ ♛ ♚ ♝ ♞ ♜
    ♟︎ ♟︎ ♟︎ ♟︎ ♟︎ ♟︎ ♟︎ ♟︎
    ⬜ ⬛ ⬜ ⬛ ⬜ ⬛ ⬜ ⬛
    ⬛ ⬜ ⬛ ⬜ ⬛ ⬜ ⬛ ⬜
    ⬜ ⬛ ⬜ ⬛ ⬜ ⬛ ⬜ ⬛
    ⬛ ⬜ ⬛ ⬜ ⬛ ⬜ ⬛ ⬜
    ♙ ♙ ♙ ♙ ♙ ♙ ♙ ♙
    ♖ ♘ ♗ ♕ ♔ ♗ ♘ ♖
    >>> brett = brett_erstellen(); brett[2][0] = "X"; brett[4][0]
    '⬜'
    >>> len({id(reihe) for reihe in brett_erstellen()})
    8
    >>> brett_erstellen()[2][0]
    '⬜'
    >>> brett_erstellen() is brett_erstellen()
    False
    """
    # Praxisbeispiel: Wie das Initialisieren eines zweidimensionalen Spielfelds oder Rasters mit unabhängigen Zeilenlisten pro neuer Partie.
    # Grundreihe und Bauernreihe für Schwarz (Zeilen 0 und 1) sowie für Weiß (Zeilen 6 und 7) jeweils frisch anlegen.
    black_back = ["♜", "♞", "♝", "♛", "♚", "♝", "♞", "♜"]
    # ["♟︎"] * 8 erzeugt eine Liste mit 8 schwarzen Bauern-Zeichen.
    black_pawns = ["♟︎"] * 8
    white_pawns = ["♙"] * 8
    white_back = ["♖", "♘", "♗", "♕", "♔", "♗", "♘", "♖"]
    # Beginnt das 8x8-Brett (Liste aus 8 Zeilenlisten) mit den beiden schwarzen Reihen.
    board = [black_back, black_pawns]
    # Erzeugt die vier leeren Mittelreihen (Indizes 2 bis 5) jeweils als eigenständige neue Liste.
    for row_idx in range(2, 6):
        # Schachbrettmuster: ist (Zeilenindex + Spaltenindex) gerade, wird ein helles Feld ("⬜") gesetzt, sonst ein dunkles ("⬛").
        row = ["⬜" if (row_idx + col_idx) % 2 == 0 else "⬛" for col_idx in range(8)]
        board.append(row)
    # Hängt abschließend die weißen Bauern und die weiße Grundreihe an.
    board.append(white_pawns)
    board.append(white_back)
    return board


if __name__ == "__main__":
    import doctest

    result = doctest.testmod(verbose=False)
    print(f"Ergebnis: {result.attempted} Doctests ausgeführt, {result.failed} fehlgeschlagen.")
    if result.failed:
        raise SystemExit(1)
