"""Kapitel 13 · Aufgabe 1 (A) – Performance-Benchmark: Python-Listen vs. NumPy-Arrays.

>>> res = vergleiche_laufzeiten(anzahl=20_000)
>>> res["listen_letztes_element"] == res["numpy_letztes_element"] == 39_998
True
>>> res["faktor"] > 0
True
"""

import time
import numpy as np


def addiere_mit_listen(anzahl: int) -> tuple[list[int], float]:
    """Erzeugt X, Y und Z als Python-Listen und misst die Gesamtlaufzeit."""
    start = time.perf_counter()
    x = list(range(anzahl))
    y = list(range(anzahl))
    # Elementweise Addition per List Comprehension und zip()
    z = [a + b for a, b in zip(x, y)]
    dauer = time.perf_counter() - start
    return z, dauer


def addiere_mit_numpy(anzahl: int) -> tuple[np.ndarray, float]:
    """Erzeugt X, Y und Z als NumPy-Arrays (vektorisiert) und misst die Laufzeit."""
    start = time.perf_counter()
    x = np.arange(anzahl)
    y = np.arange(anzahl)
    # Vektorisierte Addition direkt in kompiliertem C-Code
    z = x + y
    dauer = time.perf_counter() - start
    return z, dauer


def vergleiche_laufzeiten(anzahl: int = 20_000) -> dict[str, object]:
    """Vergleicht beide Ansätze für ``anzahl`` Elemente und liefert den Speedup-Faktor."""
    z_list, t_list = addiere_mit_listen(anzahl)
    z_np, t_np = addiere_mit_numpy(anzahl)
    # Schutz vor Division durch Null bei extrem kurzen Läufen
    faktor = t_list / t_np if t_np > 0 else float("inf")

    return {
        "anzahl": anzahl,
        "zeit_listen_s": t_list,
        "zeit_numpy_s": t_np,
        "faktor": faktor,
        "listen_letztes_element": z_list[-1],
        "numpy_letztes_element": int(z_np[-1]),
    }


if __name__ == "__main__":
    for groesse in (20_000, 100_000, 1_000_000):
        r = vergleiche_laufzeiten(groesse)
        print(
            f"n={groesse:>9,}: Listen={r['zeit_listen_s']*1000:7.2f} ms | "
            f"NumPy={r['zeit_numpy_s']*1000:6.2f} ms | "
            f"NumPy ist {r['faktor']:.1f}-mal so schnell"
        )
