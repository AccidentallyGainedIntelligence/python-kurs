r"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 10 · PRAXISAUFGABE 2
  Verzeichnis-Scanner mit dem Standardmodul `os`
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Mit `os.listdir()`, `os.path.join()` und `os.path.isfile()` gezielt nur
     echte Dateien (keine Unterordner) in einem Verzeichnis erfassen.
  2. Dateigröße (`os.path.getsize`) und Dateiendung (`os.path.splitext`)
     strukturiert als Liste von Dictionaries zurückgeben.
  3. Datenerfassung (`scanne_verzeichnis`) und Ausgabe sauber trennen.

Aufgabenstellung:
Implementiere eine Funktion, die sämtliche Dateien in einem angegebenen
Ordnerpfad erfasst und jeweils Dateiname, Größe in Bytes sowie die Dateiendung
übersichtlich auflistet.

So verarbeitet unser Scanner jeden Eintrag im Ordner:

  os.listdir(ordner) ──▶ os.path.isfile? ──Ja──▶ {"name": ..., "groesse_bytes": ..., "dateityp": ...}
                               │
                              Nein (Unterordner) ──▶ continue (überspringen)

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  os.listdir │ Liefert eine Liste aller Datei- und Ordnernamen in einem Pfad
             │ (ohne führenden Verzeichnispfad).

  os.path.   │ Verbindet Ordnerpfad und Dateiname betriebssystemunabhängig
  join()     │ mit dem passenden Trennzeichen (`/` unter macOS/Linux, `\` Win).

  getsize()  │ Ermittelt die Dateigröße in Bytes über das Betriebssystem.

  splitext() │ Trennt einen Dateinamen am letzten Punkt in `(stamm, endung)`.

Automatische Beispieltests (Doctests):
>>> import os
>>> eintraege = scanne_verzeichnis(os.path.dirname(__file__))
>>> any(e["name"] == "02_B_Verzeichnis_Scanner.py" and e["dateityp"] == ".py" and e["groesse_bytes"] > 0 for e in eintraege)
True
"""

import os


# ──────────────────────────────────────────────────────────────────────────────
#  1 · DATEIEN IM VERZEICHNIS STRUKTURIERT ERFASSEN
# ──────────────────────────────────────────────────────────────────────────────
#  Existiert der Ordner gar nicht, melden wir sofort einen `FileNotFoundError`.
#  Mit `sorted(os.listdir(...))` erhalten wir eine alphabetisch sortierte Liste,
#  filtern Unterordner per `os.path.isfile()` heraus und sammeln alle Eckdaten.

def scanne_verzeichnis(verzeichnis: str) -> list[dict[str, object]]:
    """Liest alle regulaeren Dateien in ``verzeichnis`` mit Name, Groesse und Endung.

    Unterordner werden uebersprungen (``os.path.isfile``), damit nur echte
    Dateien mit ihrer Byte-Groesse und Dateiendung erfasst werden.
    """
    if not os.path.isdir(verzeichnis):
        raise FileNotFoundError(f"Verzeichnis nicht gefunden: {verzeichnis}")

    ergebnis: list[dict[str, object]] = []
    for dateiname in sorted(os.listdir(verzeichnis)):
        vollpfad = os.path.join(verzeichnis, dateiname)
        if not os.path.isfile(vollpfad):
            continue

        _, endung = os.path.splitext(dateiname)
        ergebnis.append(
            {
                "name": dateiname,
                "groesse_bytes": os.path.getsize(vollpfad),
                "dateityp": endung if endung else "(keine Endung)",
            }
        )
    return ergebnis


# ──────────────────────────────────────────────────────────────────────────────
#  2 · ERGEBNISSE ÜBERSICHTLICH IM TERMINAL AUSGEBEN
# ──────────────────────────────────────────────────────────────────────────────

def gib_verzeichnis_uebersicht_aus(verzeichnis: str) -> None:
    """Gibt alle gefundenen Dateien uebersichtlich formatiert in der Konsole aus."""
    dateien = scanne_verzeichnis(verzeichnis)
    print(f"Verzeichnis: {verzeichnis} ({len(dateien)} Dateien)")
    for eintrag in dateien:
        print(
            f"  - {eintrag['name']} | "
            f"{eintrag['groesse_bytes']} Bytes | "
            f"Typ: {eintrag['dateityp']}"
        )


# ──────────────────────────────────────────────────────────────────────────────
#  3 · LIVE-TEST IM TERMINAL
# ──────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    gib_verzeichnis_uebersicht_aus(os.path.dirname(os.path.abspath(__file__)))


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Plattformunabhängige Pfadbildung:
#     Pfade niemals manuell mit `"/"` oder `"\\"` zusammenkleben – immer
#     `os.path.join()` (oder `pathlib.Path`) verwenden.
#
#  2. Dateien sauber von Ordnern trennen:
#     `os.listdir()` liefert Dateien und Unterordner gemischt. Mit
#     `os.path.isfile(vollpfad)` filtern wir gezielt reguläre Dateien heraus.
#
# ══════════════════════════════════════════════════════════════════════════════
