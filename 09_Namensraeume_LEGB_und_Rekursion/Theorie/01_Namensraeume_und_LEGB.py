"""Kapitel 09 – Theorie 1: Namensräume und die LEGB-Regel in Python.

Kurz erklärt (für Laien):
Ein Namensraum (Namespace) ist wie ein eigenes Verzeichnis aller aktuell
bekannten Variablen- und Funktionsnamen. Weil Python vier getrennte
Namensräume kennt, darf derselbe Name `x` gleichzeitig außen und innen
vorkommen, ohne sich gegenseitig zu zerstören.

Die vier Namensräume von innen nach außen (LEGB-Regel):
1. Local (L):      Namen direkt innerhalb der aktuell laufenden Funktion.
2. Enclosing (E):  Namen in einer äußeren, umschließenden Funktion.
3. Global (G):     Namen auf oberster Ebene der Python-Datei.
4. Built-in (B):   Eingebaute Python-Namen wie `print`, `len`, `sum`.

Python sucht bei jedem Namen immer in genau dieser Reihenfolge: L, E, G, B.

Beispiele (automatisch prüfbar per Doctest):
>>> zeige_legb_beispiel()
('lokal: 1000', 'umschliessend: 100', 'global: 10')
"""

# Globaler Namensraum (G): steht auf oberster Ebene außerhalb jeder Funktion
x = 10


def zeige_legb_beispiel() -> tuple[str, str, str]:
    """Demonstriert, wie Local, Enclosing und Global getrennt bleiben."""
    # Lokaler Namensraum von `zeige_legb_beispiel` – wird für `innen()` zum Enclosing (E)
    x = 100

    def innen() -> str:
        # Eigener lokaler Namensraum (L) der inneren Funktion
        x = 1000
        return f"lokal: {x}"

    lokal_text = innen()
    umschliessend_text = f"umschliessend: {x}"
    # Zugriff auf das globale `x` über `globals()["x"]` nur zur Demonstration
    global_text = f"global: {globals()['x']}"
    return lokal_text, umschliessend_text, global_text


def nutze_builtin_und_global() -> int:
    """Liest das globale `x` (G) und nutzt die eingebaute Funktion `len` (B).

    >>> nutze_builtin_und_global()
    13
    """
    # `len` stammt aus dem Built-in-Namensraum (B), `x` aus dem Global-Namensraum (G)
    woerter = ["Python", "LEGB", "Scope"]
    return x + len(woerter)


if __name__ == "__main__":
    import doctest

    print("=== Theorie 1: Namensräume & LEGB ===")
    print("LEGB-Ergebnis:", zeige_legb_beispiel())
    print("Globales x nach Funktionsaufruf unverändert:", x)
    print("Built-in + Global:", nutze_builtin_und_global())
    print("Anzahl eingebauter Namen in __builtins__:", len(dir(__builtins__)))
    doctest.testmod(verbose=False)
