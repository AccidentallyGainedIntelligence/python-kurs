"""Kapitel 05 – Vertiefung 10: Collatz-Folge und Schrittzähler."""

n = int(input("Bitte eine positive ganze Zahl n eingeben: "))

if n <= 0:
    print("Bitte eine Zahl größer als 0 eingeben.")
else:
    start_n = n

    # Lösung 1: Zwischenwerte in einer Liste sammeln und kompakt ausgeben
    schritte = 0
    folge = [str(n)]

    while n != 1:
        if n % 2 == 0:
            n = n // 2
        else:
            n = 3 * n + 1

        schritte += 1
        folge.append(str(n))

    print("Collatz-Folge:", " -> ".join(folge))
    print("Anzahl der Schritte:", schritte)

    # Lösung 2 (Alternative): Jeden Zwischenwert direkt zeilenweise ausgeben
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
    print(n_alt)
    print("Anzahl der Schritte:", schritte_alt)
