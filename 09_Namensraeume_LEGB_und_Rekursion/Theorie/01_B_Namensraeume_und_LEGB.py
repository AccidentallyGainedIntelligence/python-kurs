"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 09 · THEORIE 1
  Namensräume (Namespaces) und die LEGB-Suchreihenfolge in Python
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Verstehen, wie Python Variablennamen in vier getrennten Namensräumen
     (Local, Enclosing, Global, Built-in) voneinander isoliert.
  2. Die Suchreihenfolge LEGB von innen nach außen sicher anwenden.
  3. Erkennen, warum gleichnamige Variablen innen und außen sich nicht
     gegenseitig überschreiben.

Stell dir vier verschachtelte Sichtbarkeits-Ebenen vor – Python sucht bei jedem
Variablennamen immer ganz innen zuerst und wandert nur bei Bedarf nach außen:

  ┌────────────────────────────────────────────────────────┐
  │  B · Built-in   (print, len, sum, ...)                 │
  │  ┌──────────────────────────────────────────────────┐  │
  │  │  G · Global   (x = 10 auf Dateiebene)            │  │
  │  │  ┌────────────────────────────────────────────┐  │  │
  │  │  │  E · Enclosing   (x = 100 äußere Funktion) │  │  │
  │  │  │  ┌──────────────────────────────────────┐  │  │  │
  │  │  │  │  L · Local   (x = 1000 innen())      │  │  │  │
  │  │  │  └──────────────────────────────────────┘  │  │  │
  │  │  └────────────────────────────────────────────┘  │  │
  │  └──────────────────────────────────────────────────┘  │
  └────────────────────────────────────────────────────────┘

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  Namensraum │ Ein eigenes Verzeichnis aller aktuell gültigen Variablen- und
  (Namespace)│ Funktionsnamen auf einer bestimmten Programm-Ebene.

  LEGB-Regel │ Suchreihenfolge für Namen in Python: Local (L) vor Enclosing (E)
             │ vor Global (G) vor Built-in (B).

  Scope      │ Der Gültigkeitsbereich, in dem ein Name direkt sichtbar und
             │ zugreifbar ist.

  globals()  │ Eingebaute Funktion, die das Dictionary des globalen Namensraums
             │ zurückgibt (hier nur zur Demonstration genutzt).

  __builtins__│ Modul/Sammlung aller standardmäßig eingebauten Python-Namen
             │ wie `len`, `print`, `sum` oder `int`.

Automatische Beispieltests (Doctests):
>>> zeige_legb_beispiel()
('lokal: 1000', 'umschliessend: 100', 'global: 10')
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · GLOBALER NAMENSRAUM (G) AUF OBERSTER DATEIEBENE
# ──────────────────────────────────────────────────────────────────────────────
#  Dieses `x = 10` steht außerhalb jeder Funktion und gehört damit zum globalen
#  Namensraum dieser Datei.

x = 10


# ──────────────────────────────────────────────────────────────────────────────
#  2 · LOCAL (L), ENCLOSING (E) UND GLOBAL (G) NEBENEINANDER ERLEBEN
# ──────────────────────────────────────────────────────────────────────────────
#  In `zeige_legb_beispiel` legen wir ein eigenes `x = 100` an und in der
#  inneren Funktion `innen()` noch einmal `x = 1000`. Jede Ebene behält ihren
#  eigenen Wert – das globale `x = 10` bleibt völlig unberührt.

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


# ──────────────────────────────────────────────────────────────────────────────
#  3 · LESENDER ZUGRIFF AUF GLOBAL (G) UND BUILT-IN (B)
# ──────────────────────────────────────────────────────────────────────────────
#  Hier definieren wir lokal kein `x` und kein `len`. Python sucht also nach
#  LEGB weiter außen: `x` findet es in Global (G), `len` in Built-in (B).

def nutze_builtin_und_global() -> int:
    """Liest das globale `x` (G) und nutzt die eingebaute Funktion `len` (B).

    >>> nutze_builtin_und_global()
    13
    """
    # `len` stammt aus dem Built-in-Namensraum (B), `x` aus dem Global-Namensraum (G)
    woerter = ["Python", "LEGB", "Scope"]
    return x + len(woerter)


# ──────────────────────────────────────────────────────────────────────────────
#  4 · LIVE-TEST IM TERMINAL
# ──────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    import doctest

    print("=== Theorie 1: Namensräume & LEGB ===")
    print("LEGB-Ergebnis:", zeige_legb_beispiel())
    print("Globales x nach Funktionsaufruf unverändert:", x)
    print("Built-in + Global:", nutze_builtin_und_global())
    print("Anzahl eingebauter Namen in __builtins__:", len(dir(__builtins__)))
    doctest.testmod(verbose=False)


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Die LEGB-Suchreihenfolge:
#     Python löst jeden Bezeichner strikt von innen nach außen auf:
#     Local (L) -> Enclosing (E) -> Global (G) -> Built-in (B).
#
#  2. Isolation lokaler Namensräume:
#     Eine Zuweisung `x = ...` innerhalb einer Funktion erzeugt standardmäßig
#     eine lokale Variable und verändert gleichnamige äußere Variablen nicht.
#
#  3. NameError bei Fehltreffer:
#     Wird ein Bezeichner in keinem der vier Namensräume gefunden, löst Python
#     einen `NameError` aus.
#
# ══════════════════════════════════════════════════════════════════════════════
