"""Kapitel 13 – Aufgabe 1: Performance-Benchmark Listen vs. NumPy-Arrays.

Aufgabenstellung:
Vergleichen Sie die Rechengeschwindigkeit von Python-Listen und NumPy-Arrays
bei einer elementweisen Addition:
- Erzeugen Sie in einer Funktion zwei Python-Listen mit aufsteigenden
  Ganzzahlen bis zu einer vorgegebenen Groesse und summieren Sie sie paarweise
  zu einer neuen Liste.
- Setzen Sie dieselbe Berechnung in einer zweiten Funktion mit NumPy-Arrays
  und dem ueberladenen ``+``-Operator vektorisiert um.
- Messen Sie beide Durchlaeufe mit ``time.perf_counter()``, berechnen Sie den
  Speedup-Faktor und pruefen Sie verschiedene Datengroessen.

>>> res = vergleiche_laufzeiten(anzahl=20_000)
>>> res["listen_letztes_element"] == res["numpy_letztes_element"] == 39_998
True
>>> res["faktor"] > 0
True
"""

# -----------------------------------------------------------------------------
# Importe (Einbinden externer und eingebauter Module)
# -----------------------------------------------------------------------------
# Das Standardmodul `time` liefert hochaufloesende Zeitmesser fuer Benchmarks.
import time

# Das Drittanbieter-Modul `numpy` (Numerical Python) wird branchenueblich unter
# dem Alias `np` eingebunden. Es stellt das homogene `ndarray` (N-dimensionales
# Array) bereit, das numerische Daten kompakt im Arbeitsspeicher ablegt.
import numpy as np


# -----------------------------------------------------------------------------
# Variante A: Berechnung mit klassischen Python-Listen
# -----------------------------------------------------------------------------
# Fachbegriffe:
# - `addiere_mit_listen` ist eine eigenstaendige Funktion (keine Methode, weil
#   sie nicht an eine Klasse oder ein Objekt gebunden ist).
# - `anzahl: int` ist der Uebergabeparameter mit Typannotation (Ganzzahl).
# - `-> tuple[list[int], float]` beschreibt den Rueckgabewert: ein Tupel aus
#   der Ergebnisliste und der gemessenen Laufzeit als Gleitkommazahl.
def addiere_mit_listen(anzahl: int) -> tuple[list[int], float]:
    """Erzeugt X, Y und Z als Python-Listen und misst die Gesamtlaufzeit."""
    # `time.perf_counter()` liefert den genauesten monoton steigenden Zaehler
    # des Systems (in Sekunden). Er ist ideal fuer Laufzeitmessungen, weil er
    # nicht durch eine Umstellung der Systemuhr verfaelscht wird.
    start = time.perf_counter()

    # `range(anzahl)` erzeugt alle Ganzzahlen von 0 bis anzahl - 1.
    # `list(...)` wandelt diese Folge in eine echte Python-Liste um.
    # Wichtig fuer die Praxis: Eine Python-Liste ist heterogen (sie darf
    # beliebige Datentypen mischen) und speichert fuer jedes Element einen
    # eigenen Verweis auf ein Python-Objekt. Das kostet Speicher und Rechenzeit.
    x = list(range(anzahl))
    y = list(range(anzahl))

    # List Comprehension (kompakte Schreibweise fuer eine Schleife zum Aufbau
    # einer neuen Liste):
    # - `zip(x, y)` fuehrt die Elemente an jeweils derselben Indexposition
    #   paarweise zusammen: (x[0], y[0]), (x[1], y[1]), ...
    # - Fuer jedes Paar `(a, b)` wird `a + b` berechnet.
    # Nachteil bei grossen Datenmengen (z. B. Millionen Zeilen aus CSV- oder
    # Sensordateien): Python muss die Schleife Element fuer Element im
    # Interpreter abarbeiten und bei jedem Schritt den Datentyp pruefen.
    z = [a + b for a, b in zip(x, y)]

    # Differenz aus Endzeit und Startzeit ergibt die reine Verarbeitungsdauer.
    dauer = time.perf_counter() - start

    # Rueckgabe beider Ergebnisse als Tupel (Ergebnisliste, Laufzeit in Sekunden).
    return z, dauer


# -----------------------------------------------------------------------------
# Variante B: Vektorisierte Berechnung mit NumPy-Arrays (`ndarray`)
# -----------------------------------------------------------------------------
# Praxisbezug: In der Datenanalyse, Finanzmathematik oder bei Messreihen aus
# Sensoren muessen oft Millionen Werte gleichzeitig verrechnet werden. NumPy
# speichert alle Werte desselben Datentyps (`dtype`, z. B. `int64`) lueckenlos
# hintereinander im Speicher und rechnet in kompiliertem C-Code.
def addiere_mit_numpy(anzahl: int) -> tuple[np.ndarray, float]:
    """Erzeugt X, Y und Z als NumPy-Arrays (vektorisiert) und misst die Laufzeit."""
    # Startzeitpunkt fuer die NumPy-Variante erfassen.
    start = time.perf_counter()

    # `np.arange(anzahl)` erzeugt ein eindimensionales, homogenes `ndarray`
    # (`ndim == 1`, `shape == (anzahl,)`) mit den Zahlen 0 bis anzahl - 1.
    # Homogen bedeutet: Alle Elemente haben exakt denselben Datentyp (`dtype`).
    x = np.arange(anzahl)
    y = np.arange(anzahl)

    # Vektorisierung und Operatorenueberladung:
    # Der Plus-Operator `+` ist fuer `np.ndarray` speziell ueberladen.
    # Anders als bei Python-Listen (wo `x + y` zwei Listen aneinanderhaengt)
    # addiert NumPy hier alle gegenueberliegenden Elemente direkt in C-Tempo,
    # ganz ohne Python-`for`-Schleife.
    z = x + y

    # Gesamtlaufzeit fuer Erzeugung und Addition berechnen.
    dauer = time.perf_counter() - start

    # Rueckgabe des Ergebnis-Arrays (`ndarray`) und der gemessenen Laufzeit.
    return z, dauer


# -----------------------------------------------------------------------------
# Auswertungsfunktion: Beide Verfahren direkt gegenueberstellen
# -----------------------------------------------------------------------------
# `anzahl: int = 20_000` besitzt einen Standardwert (Default-Parameter).
# Unterstriche in Zahlen (`20_000`) dienen nur der besseren Lesbarkeit.
def vergleiche_laufzeiten(anzahl: int = 20_000) -> dict[str, object]:
    """Vergleicht beide Ansaetze fuer ``anzahl`` Elemente und liefert den Speedup-Faktor."""
    # Beide Funktionen nacheinander mit derselben Elementanzahl ausfuehren.
    # Durch Tuple-Unpacking werden die Rueckgabewerte direkt zwei Variablen zugewiesen.
    z_list, t_list = addiere_mit_listen(anzahl)
    z_np, t_np = addiere_mit_numpy(anzahl)

    # Kontrollstruktur (bedingter Ausdruck / `if`-Verzweigung):
    # Schutz vor einer Division durch Null (`ZeroDivisionError`), falls ein sehr
    # kurzer Durchlauf rechnerisch 0.0 Sekunden ergeben sollte.
    # Der Speedup-Faktor zeigt an, um wie viel schneller NumPy im Vergleich zu
    # reinen Python-Listen gearbeitet hat.
    faktor = t_list / t_np if t_np > 0 else float("inf")

    # Rueckgabe aller Kennzahlen als Woerterbuch (`dict`), damit sie sowohl
    # ausgegeben als auch automatisiert (z. B. per Doctest) geprueft werden koennen.
    return {
        "anzahl": anzahl,
        "zeit_listen_s": t_list,
        "zeit_numpy_s": t_np,
        "faktor": faktor,
        # Index `-1` greift auf das letzte Element zu — dient als Plausibilitaetspruefung,
        # dass beide Verfahren exakt dasselbe Rechenergebnis liefern.
        "listen_letztes_element": z_list[-1],
        # `int(...)` wandelt den NumPy-Skalar (`np.int64`) in ein normales Python-`int` um.
        "numpy_letztes_element": int(z_np[-1]),
    }


# -----------------------------------------------------------------------------
# Hauptprogramm (Einstiegspunkt bei direkter Ausfuehrung der Datei)
# -----------------------------------------------------------------------------
# Kontrollstruktur `if __name__ == "__main__"`:
# Dieser Block wird nur ausgefuehrt, wenn die Datei direkt gestartet wird —
# nicht aber, wenn sie als Modul (z. B. aus `00_Alle_Aufgaben.py`) importiert wird.
if __name__ == "__main__":
    # Kontrollstruktur `for`-Schleife: Testet drei steigende Datengroessen,
    # damit sichtbar wird, wie der Geschwindigkeitsvorteil von NumPy bei
    # groesseren Datenmengen waechst.
    for groesse in (20_000, 100_000, 1_000_000):
        r = vergleiche_laufzeiten(groesse)
        # Formatierte Ausgabe (f-String): Umrechnung von Sekunden in Millisekunden
        # (`* 1000`) fuer bessere Lesbarkeit im Vergleich.
        print(
            f"n={groesse:>9,}: Listen={r['zeit_listen_s']*1000:7.2f} ms | "
            f"NumPy={r['zeit_numpy_s']*1000:6.2f} ms | "
            f"NumPy ist {r['faktor']:.1f}-mal so schnell"
        )
