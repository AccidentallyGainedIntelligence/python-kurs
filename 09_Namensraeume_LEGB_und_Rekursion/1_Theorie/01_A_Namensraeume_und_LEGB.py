"""Kapitel 09 – Theorie 1: Namensräume und die LEGB-Regel in Python.

>>> zeige_legb_beispiel()
('lokal: 1000', 'umschliessend: 100', 'global: 10')
"""

# 1. Globaler Namensraum (G) auf Dateiebene
x = 10


# 2. Local (L), Enclosing (E) und Global (G) im direkten Vergleich
def zeige_legb_beispiel() -> tuple[str, str, str]:
    """Demonstriert, wie Local, Enclosing und Global getrennt bleiben."""
    x = 100

    def innen() -> str:
        x = 1000
        return f"lokal: {x}"

    lokal_text = innen()
    umschliessend_text = f"umschliessend: {x}"
    global_text = f"global: {globals()['x']}"
    return lokal_text, umschliessend_text, global_text


# 3. Zusammenspiel von Global (G) und Built-in (B)
def nutze_builtin_und_global() -> int:
    """Liest das globale `x` (G) und nutzt die eingebaute Funktion `len` (B).

    >>> nutze_builtin_und_global()
    13
    """
    woerter = ["Python", "LEGB", "Scope"]
    return x + len(woerter)


# 4. Demo-Ausgabe und Doctest-Prüfung
if __name__ == "__main__":
    import doctest

    print("=== Theorie 1: Namensräume & LEGB ===")
    print("LEGB-Ergebnis:", zeige_legb_beispiel())
    print("Globales x nach Funktionsaufruf unverändert:", x)
    print("Built-in + Global:", nutze_builtin_und_global())
    print("Anzahl eingebauter Namen in __builtins__:", len(dir(__builtins__)))
    doctest.testmod(verbose=False)
