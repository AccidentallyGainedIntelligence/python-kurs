"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 05 · VERTIEFUNG 10
  Zustandsschleifen am Beispiel der Collatz-Folge und Schrittzählung
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Eine while-Schleife schreiben, deren Schrittanzahl vorab unbekannt ist
     und erst endet, sobald ein Zielzustand (n == 1) erreicht ist.
  2. Eingaben vor der Berechnung sauber absichern (n <= 0 abfangen).
  3. Alle Zwischenwerte einmal gesammelt über " -> ".join(...) und einmal
     direkt Zeile für Zeile ausgeben.

Stell dir vor, ein Programm wiederholt eine Rechenregel so lange, bis ein
bestimmter Zielzustand erreicht ist. Bei der berühmten Collatz-Regel halbieren
wir gerade Zahlen (n // 2) und berechnen bei ungeraden Zahlen 3 * n + 1 –
erstaunlicherweise landet jede getestete positive Zahl irgendwann bei 1.

Am Beispiel n = 10:

  10 (gerade) ─▶ 5 (ungerade) ─▶ 16 ─▶ 8 ─▶ 4 ─▶ 2 ─▶ 1   (6 Schritte)

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  while n!=1 │ Kopfgesteuerte Schleife: Läuft so lange weiter, wie n noch
             │ ungleich 1 ist. Sobald n == 1 erreicht ist, stoppt sie.

  // 2       │ Ganzzahldivision durch 2: Liefert eine ganze Zahl (int), z. B.
             │ 10 // 2 = 5 statt 5.0 (float) wie bei der normalen Division /.

  .join()    │ String-Methode, die eine Liste aus Texten mit einem festen
             │ Trennzeichen (hier " -> ") zu einem einzigen String verbindet.

  start_n    │ Sicherungskopie der Startzahl, weil n in Lösung 1 bis auf 1
             │ heruntergerechnet wird und Lösung 2 denselben Startwert braucht.
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR LESEN DIE STARTZAHL EIN UND PRÜFEN AUF GÜLTIGKEIT
# ──────────────────────────────────────────────────────────────────────────────
#  Die Collatz-Regel funktioniert nur für positive ganze Zahlen (1, 2, 3, ...).
#  Ist n <= 0, brechen wir mit einer klaren Meldung ab, statt in eine
#  Endlosschleife zu geraten.

n = int(input("Bitte eine positive ganze Zahl n eingeben: "))

if n <= 0:
    print("Bitte eine Zahl größer als 0 eingeben.")
else:
    start_n = n

    # ──────────────────────────────────────────────────────────────────────────
    #  2 · LÖSUNG 1: ZWISCHENWERTE SAMMELN UND KOMPAKT ALS KETTE AUSGEBEN
    # ──────────────────────────────────────────────────────────────────────────
    #  Wir starten mit 0 Schritten und legen den Startwert bereits als Text in
    #  der Liste "folge" ab. In jeder Runde wenden wir die Gerade/Ungerade-Regel
    #  an, zählen den Schritt hoch und hängen das neue Zwischenergebnis an.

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

    # ──────────────────────────────────────────────────────────────────────────
    #  3 · LÖSUNG 2 (ALTERNATIVE): DIREKTE ZEILENAUSGABE OHNE LISTE
    # ──────────────────────────────────────────────────────────────────────────
    #  Diese Variante spart Speicher, weil sie keine Liste aufbaut. Da die
    #  Schleife vor dem print() endet, sobald n_alt == 1 erreicht ist, geben
    #  wir die abschließende 1 direkt nach der Schleife einmal aus.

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


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Eingabevalidierung vor Zustandsschleifen:
#     Ungültige Startwerte (hier n <= 0) müssen vor einer while-Schleife
#     abgefangen werden, damit keine Endlosschleife entsteht.
#
#  2. Ganzzahldivision (//) vs. Gleitkommadivision (/):
#     Bei ganzzahligen Algorithmen sorgt // dafür, dass der Datentyp int
#     erhalten bleibt und Vergleiche wie n != 1 exakt funktionieren.
#
#  3. Liste + .join() für lesbare Ausgaben:
#     "trennzeichen".join(liste) erfordert Strings als Listenelemente und baut
#     daraus effizient eine formatierte Ausgabezeile.
#
# ══════════════════════════════════════════════════════════════════════════════
