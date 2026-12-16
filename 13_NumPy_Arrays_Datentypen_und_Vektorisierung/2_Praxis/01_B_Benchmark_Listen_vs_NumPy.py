"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 13 · PRAXIS AUFGABE 1
  Performance-Benchmark: Python-Listen gegen vektorisierte NumPy-Arrays
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Dieselbe elementweise Addition einmal mit normalen Python-Listen und
     einmal vektorisiert mit NumPy-Arrays umsetzen.
  2. Beide Durchläufe sauber mit time.perf_counter() messen und den
     Speedup-Faktor berechnen.
  3. An steigenden Datenmengen beobachten, warum NumPy bei großen Zahlenreihen
     deutlich davonzieht.

Stell dir vor, wir müssen zwei lange Messreihen mit einer Million Werten
paarweise zusammenzählen. Genau hier zeigt sich der Unterschied zwischen
Schritt-für-Schritt-Schleife und Vektorisierung:

  Python-Liste (Element für Element im Interpreter):
  ┌───┐   ┌───┐   ┌───┐
  │ 0 │ + │ 0 │ = │ 0 │  ... und das 1.000.000 Mal einzeln nacheinander
  └───┘   └───┘   └───┘

  NumPy-Array (x + y in einem Rutsch in C-Tempo):
  ┌───┬───┬───┬───┐   ┌───┬───┬───┬───┐   ┌───┬───┬───┬───┐
  │ 0 │ 1 │ 2 │...│ + │ 0 │ 1 │ 2 │...│ = │ 0 │ 2 │ 4 │...│
  └───┴───┴───┴───┘   └───┴───┴───┴───┘   └───┴───┴───┴───┘

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  perf_counter() │ Hochgenauer, monoton steigender Zeitmesser aus dem Modul
                 │ "time" – ideal für faire Laufzeitvergleiche (Benchmarks).

  zip(x, y)      │ Führt zwei Listen paarweise an derselben Indexposition
                 │ zusammen: (x[0], y[0]), (x[1], y[1]) und so weiter.

  Vektorisierung │ Rechenoperationen wie x + y wirken gleichzeitig auf alle
                 │ Elemente eines NumPy-Arrays, ohne eigene Python-Schleife.

  Speedup-Faktor │ Das Verhältnis t_list / t_np – zeigt direkt an, um wie
                 │ viel Mal schneller NumPy gegenüber Listen gerechnet hat.

  Tuple-Unpacking│ Zuweisung wie "z_list, t_list = ..." entpackt ein zurück-
                 │ gegebenes Zweier-Tupel direkt in zwei eigene Variablen.

Automatische Beispieltests (Doctests):
>>> res = vergleiche_laufzeiten(anzahl=20_000)
>>> res["listen_letztes_element"] == res["numpy_letztes_element"] == 39_998
True
>>> res["faktor"] > 0
True
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR LADEN ZEITMESSER UND NUMPY
# ──────────────────────────────────────────────────────────────────────────────

import time
import numpy as np


# ──────────────────────────────────────────────────────────────────────────────
#  2 · VARIANTE A: PAARWEISE ADDITION MIT NORMALEN PYTHON-LISTEN
# ──────────────────────────────────────────────────────────────────────────────
#  Zuerst bauen wir zwei klassische Python-Listen mit den Zahlen 0 bis anzahl-1
#  und addieren sie über eine List Comprehension paarweise zusammen.

def addiere_mit_listen(anzahl: int) -> tuple[list[int], float]:
    """Erzeugt X, Y und Z als Python-Listen und misst die Gesamtlaufzeit."""
    start = time.perf_counter()

    x = list(range(anzahl))
    y = list(range(anzahl))

    # Python arbeitet jedes Paar (a, b) einzeln im Interpreter ab:
    z = [a + b for a, b in zip(x, y)]

    dauer = time.perf_counter() - start
    return z, dauer


# ──────────────────────────────────────────────────────────────────────────────
#  3 · VARIANTE B: VEKTORISIERTE ADDITION MIT NUMPY-ARRAYS
# ──────────────────────────────────────────────────────────────────────────────
#  Jetzt machen wir exakt dieselbe Rechnung mit NumPy. Der Plus-Operator "+"
#  ist für NumPy-Arrays überladen und addiert alle Werte direkt in C-Tempo.

def addiere_mit_numpy(anzahl: int) -> tuple[np.ndarray, float]:
    """Erzeugt X, Y und Z als NumPy-Arrays (vektorisiert) und misst die Laufzeit."""
    start = time.perf_counter()

    x = np.arange(anzahl)
    y = np.arange(anzahl)
    z = x + y

    dauer = time.perf_counter() - start
    return z, dauer


# ──────────────────────────────────────────────────────────────────────────────
#  4 · BEIDE VERFAHREN DIREKT GEGENÜBERSTELLEN
# ──────────────────────────────────────────────────────────────────────────────
#  Unsere Vergleichsfunktion ruft beide Varianten auf, sichert die Division
#  gegen Null ab und prüft über das letzte Element, dass beide exakt dasselbe
#  Ergebnis liefern.

def vergleiche_laufzeiten(anzahl: int = 20_000) -> dict[str, object]:
    """Vergleicht beide Ansätze für ``anzahl`` Elemente und liefert den Speedup-Faktor."""
    z_list, t_list = addiere_mit_listen(anzahl)
    z_np, t_np = addiere_mit_numpy(anzahl)

    faktor = t_list / t_np if t_np > 0 else float("inf")

    return {
        "anzahl": anzahl,
        "zeit_listen_s": t_list,
        "zeit_numpy_s": t_np,
        "faktor": faktor,
        "listen_letztes_element": z_list[-1],
        "numpy_letztes_element": int(z_np[-1]),
    }


# ──────────────────────────────────────────────────────────────────────────────
#  5 · LIVE-BENCHMARK FÜR DREI STEIGENDE DATENGRÖSSEN
# ──────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    for groesse in (20_000, 100_000, 1_000_000):
        r = vergleiche_laufzeiten(groesse)
        print(
            f"n={groesse:>9,}: Listen={r['zeit_listen_s']*1000:7.2f} ms | "
            f"NumPy={r['zeit_numpy_s']*1000:6.2f} ms | "
            f"NumPy ist {r['faktor']:.1f}-mal so schnell"
        )


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Operatorenüberladung bei Listen vs. NumPy-Arrays:
#     Bei Python-Listen hängt x + y zwei Listen aneinander (Konkatenation).
#     Bei NumPy-Arrays führt x + y eine elementweise, vektorisierte Addition
#     aller gegenüberliegenden Einträge in kompiliertem C-Code aus.
#
#  2. Zuverlässige Laufzeitmessung:
#     time.perf_counter() misst mit höchster Systemauflösung und streng monoton,
#     sodass Systemuhr-Korrekturen den Benchmark nicht verfälschen.
#
#  3. Plausibilitätsprüfung bei Optimierungen:
#     Geschwindigkeitsvergleiche prüfen neben der Zeit immer auch die
#     inhaltliche Gleichheit der Ergebnisse (hier z_list[-1] == int(z_np[-1])).
#
# ══════════════════════════════════════════════════════════════════════════════
