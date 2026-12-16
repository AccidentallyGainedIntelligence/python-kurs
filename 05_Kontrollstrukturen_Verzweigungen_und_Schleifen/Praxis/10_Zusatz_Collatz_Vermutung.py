"""
Kapitel 05 – Vertiefung: Collatz-Folge und Schrittzähler.

Aufgabe:
Für eine positive ganze Zahl n wiederholt folgende Regel anwenden, bis n == 1:
- Ist n gerade:   n = n // 2
- Ist n ungerade: n = 3 * n + 1
Alle Zwischenwerte ausgeben und die Anzahl der benötigten Schritte zählen.

Beispiel für n = 10:
10 -> 5 -> 16 -> 8 -> 4 -> 2 -> 1 (6 Schritte)
"""

# Praxisbeispiel: Zustandsschleifen (while) mit vorher unbekannter Schrittanzahl – genau nach diesem Muster
# arbeiten Programme, die eine Aktion so lange wiederholen, bis ein Zielzustand erreicht ist (z. B. erneute
# Verbindungsversuche im Netzwerk bis der Server antwortet, Spielschleifen bis zum Spielende oder
# Rechenverfahren, die erst stoppen, wenn ein gewünschter Zielwert erreicht ist).

# Startzahl n als ganze Zahl einlesen.
n = int(input("Bitte eine positive ganze Zahl n eingeben: "))

# Eingabeprüfung: Die Collatz-Regel gilt nur für positive ganze Zahlen (1, 2, 3, ...).
if n <= 0:
    print("Bitte eine Zahl größer als 0 eingeben.")
else:
    # Startwert sichern, weil n in der ersten Schleife verändert wird und die Alternative denselben Startwert braucht.
    start_n = n

    # --- Lösung 1: Alle Zwischenwerte als Text in einer Liste sammeln und kompakt in einer Zeile ausgeben ---
    schritte = 0          # Zählt, wie viele Rechenschritte bis zur 1 nötig sind.
    folge = [str(n)]      # Liste beginnt mit dem Startwert als String (nötig für " -> ".join(...)).

    # Die while-Schleife läuft so lange, bis n den Wert 1 erreicht hat.
    while n != 1:
        # % 2 (Modulo 2) liefert den Rest bei Division durch 2: Rest 0 bedeutet gerade, Rest 1 bedeutet ungerade.
        if n % 2 == 0:
            # // 2 ist die Ganzzahldivision (liefert eine ganze Zahl int statt einer Kommazahl float wie bei / 2).
            n = n // 2
        else:
            # Ungerade Zahl: mit 3 multiplizieren und 1 addieren.
            n = 3 * n + 1

        # Jeden Rechenschritt zählen und das neue n als Text an die Liste anhängen.
        schritte += 1
        folge.append(str(n))

    # " -> ".join(folge) verbindet alle gespeicherten Zahlen mit " -> " zu einer übersichtlichen Kette.
    print("Collatz-Folge:", " -> ".join(folge))
    print("Anzahl der Schritte:", schritte)

    # --- Lösung 2 (Alternative): Direkte Zeilenausgabe ohne Liste ---
    # Unterschied zu Lösung 1: Es wird keine Liste gespeichert; jeder Wert wird sofort mit print() ausgegeben.
    n_alt = start_n
    schritte_alt = 0
    print("\nAlternative – Collatz-Folge:")
    while n_alt != 1:
        print(n_alt)
        if n_alt % 2 == 0:
            n_alt = n_alt // 2
        else:
            n_alt = 3 * n_alt + 1
        schritte_alt += 1
    # Sobald n_alt == 1 ist, endet die while-Schleife vor dem print() -> daher die abschließende 1 einmal ausgeben.
    print(n_alt)
    print("Anzahl der Schritte:", schritte_alt)
