"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 14 · PRAXIS-SAMMELSTARTDATEI
  Alle drei UML-Zustandsautomaten mit einem einzigen Aufruf ausführen & prüfen
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Alle drei Praxismodule dieses Kapitels dynamisch über ihren Dateipfad
     laden, obwohl die Dateinamen mit Ziffern beginnen.
  2. Jeden der drei UML-Zustandsautomaten (PIN-Zutrittskontrolle,
     Kaffeevollautomat und Temperaturwächter) durch einen realistischen
     Ablauf steuern.
  3. Alle Kernergebnisse in einem gemeinsamen Prüf-Dictionary bündeln und
     automatisch per Doctest absichern.

AUFGABENSTELLUNG:
  Erstelle eine zentrale Startdatei, die die drei Praxis-Automaten
  ``Zutrittskontrolle``, ``Kaffeevollautomat`` und ``TemperaturWaechter``
  importiert, realistische Zustandswechsel durchspielt und die Ergebnisse
  übersichtlich ausgibt sowie als Dictionary zurückliefert.

Stell dir vor, wir haben drei eigenständige Automaten sauber in eigene
Dateien ausgelagert. Unsere zentrale Startdatei lädt alle drei Module der
Reihe nach und prüft ihren kompletten Lebenszyklus an einem Ort:

  ┌───────────────────────┐      ┌────────────────────────────────────────┐
  │ 00_B_Alle_Aufgaben.py │ ──┬─>│ 01_B_Zutrittskontrolle_PIN_Automat.py  │
  │ (Zentraler Start)     │   ├─>│ 02_B_Kaffeevollautomat_Ablauf.py       │
  └───────────────────────┘   └─>│ 03_B_Temperatursensor_Alarm.py         │
                                 └────────────────────────────────────────┘

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  importlib.util │ Standardwerkzeug von Python, um Dateien direkt über ihren
                 │ Dateipfad als Modul zu laden (auch bei Dateinamen mit
                 │ führenden Ziffern wie ``01_B_...``).

  __file__       │ Speichert automatisch den Dateipfad dieser Datei, damit wir
                 │ die Nachbarmodule unabhängig vom aktuellen Arbeitsordner
                 │ zuverlässig finden.

  dict           │ Wörterbuch aus Schlüssel-Wert-Paaren, das alle Prüfergebnisse
                 │ gebündelt an die Doctests zurückgibt.

  __main__       │ Kennzeichnet den direkten Programmstart – beim reinen
                 │ Import oder Doctest bleibt der Hauptblock stumm.

Automatische Beispieltests (Doctests):
>>> res = starte_alle_aufgaben(mit_ausgabe=False)
>>> res["szenario_1_alarm_und_entsperrt"]
('GESPERRT_ALARM', 'GESPERRT_BEREIT')
>>> res["szenario_2_tassen_und_zustand"]
(2, 'NACHFUELLEN')
>>> res["szenario_2_brueht_durchlaufen"]
True
>>> res["szenario_3_selbsthaltung_und_quittiert"]
('ALARM', 'ALARM', 'NORMAL')
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR LADEN UNSERE WERKZEUGE UND MERKEN UNS DEN AKTUELLEN ORDNER
# ──────────────────────────────────────────────────────────────────────────────
#  Mit importlib.util und os ermitteln wir den exakten Ordner dieser Datei,
#  sodass der Aufruf von überall aus funktioniert.

import importlib.util
import os

_ORDNER = os.path.dirname(os.path.abspath(__file__))


# ──────────────────────────────────────────────────────────────────────────────
#  2 · HILFSFUNKTION: NUMMERIERTE PRAXIS-DATEIEN SAUBER LADEN
# ──────────────────────────────────────────────────────────────────────────────
#  Weil normale Python-Importe keine führenden Ziffern erlauben, laden wir
#  jedes der drei Praxismodule gezielt über seinen vollständigen Dateipfad.

def _lade_modul(dateiname: str, modulname: str):
    """Lädt eine nummerierte Aufgaben-Datei sauber über ihren Dateipfad."""
    pfad = os.path.join(_ORDNER, dateiname)
    spec = importlib.util.spec_from_file_location(modulname, pfad)
    assert spec is not None and spec.loader is not None
    modul = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modul)
    return modul


# ──────────────────────────────────────────────────────────────────────────────
#  3 · ALLE DREI UML-ZUSTANDSAUTOMATEN GEMEINSAM DURCHSPIELEN
# ──────────────────────────────────────────────────────────────────────────────
#  Jetzt laden wir alle drei B-Dateien dieses Ordners, spielen jeweils die
#  wichtigsten Übergänge aus den Zustandsdiagrammen durch und sammeln die
#  Ergebnisse in einem übersichtlichen Prüf-Dictionary.

def starte_alle_aufgaben(mit_ausgabe: bool = True) -> dict[str, object]:
    """Führt alle drei UML-Praxisautomaten aus und liefert ein Prüf-Dictionary."""
    m1 = _lade_modul("01_B_Zutrittskontrolle_PIN_Automat.py", "k14_b1")
    m2 = _lade_modul("02_B_Kaffeevollautomat_Ablauf.py", "k14_b2")
    m3 = _lade_modul("03_B_Temperatursensor_Alarm.py", "k14_b3")

    # Szenario 1: Erst erfolgreicher Zutritt, dann 3 Fehlversuche → Alarm → Admin-Reset
    tuer = m1.Zutrittskontrolle(gueltige_pin="4821", master_code="ADMIN-999")
    nach_korrekt = tuer.pin_pruefen("4821")
    tuer.tuer_schliessen()
    for _ in range(3):
        tuer.pin_pruefen("0000")
    alarm_zustand = tuer.zustand
    entsperrt_zustand = tuer.admin_entsperren("ADMIN-999")

    # Szenario 2: Eine Tasse brühen, Wassermangel erkennen, nachfüllen, zweite Tasse
    kaffee = m2.Kaffeevollautomat(wasser_ml=200, bohnen_g=24)
    erste_tasse = kaffee.tasse_bruehen()
    mangel_meldung = kaffee.tasse_bruehen()
    kaffee.nachfuellen(wasser_ml=300, bohnen_g=0)
    zweite_tasse = kaffee.tasse_bruehen()

    # Szenario 3: Vorwarnung, Alarm über 90 °C, Selbsthaltung und sichere Quittierung
    sensor = m3.TemperaturWaechter(start_temperatur_c=22.0)
    warn_zustand = sensor.messwert_verarbeiten(78.0)
    sensor.messwert_verarbeiten(95.0)
    sensor.messwert_verarbeiten(82.0)
    quittierung_zu_heiss = sensor.quittieren()
    selbsthaltung_bei_70 = sensor.messwert_verarbeiten(70.0)
    nach_quittierung = sensor.quittieren()

    if mit_ausgabe:
        print("=== Szenario 1: PIN-Zutrittskontrolle ===")
        print(f"  Freigabe: {nach_korrekt} | Nach 3 Fehlversuchen: {alarm_zustand}")
        print(f"  Nach Admin-Entsperrung: {entsperrt_zustand}")
        print("\n=== Szenario 2: Kaffeevollautomat ===")
        print(f"  1. Bezug: {erste_tasse} | 2. Versuch: {mangel_meldung}")
        print(f"  Nach Nachfüllen: {zweite_tasse} | Tassen: {kaffee.gebruehte_tassen} | Zustand: {kaffee.zustand}")
        print("\n=== Szenario 3: Temperaturwächter ===")
        print(f"  Bei 78 °C: {warn_zustand} | Quittieren bei 82 °C: {quittierung_zu_heiss}")
        print(f"  Selbsthaltung bei 70 °C: {selbsthaltung_bei_70} | Quittiert: {nach_quittierung}")

    return {
        "szenario_1_freigabe": nach_korrekt,
        "szenario_1_alarm_und_entsperrt": (alarm_zustand, entsperrt_zustand),
        "szenario_2_tassen_und_zustand": (kaffee.gebruehte_tassen, kaffee.zustand),
        "szenario_2_brueht_durchlaufen": "BRUEHT" in kaffee.verlauf,
        "szenario_2_mangel_meldung": mangel_meldung,
        "szenario_3_warnung": warn_zustand,
        "szenario_3_selbsthaltung_und_quittiert": (
            quittierung_zu_heiss,
            selbsthaltung_bei_70,
            nach_quittierung,
        ),
    }


# ──────────────────────────────────────────────────────────────────────────────
#  4 · DIREKTSTART IM TERMINAL
# ──────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    starte_alle_aufgaben(mit_ausgabe=True)


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Klare Trennung von Fachmodulen und Sammel-Startdatei:
#     Jeder Zustandsautomat lebt isoliert in seinem eigenen Modul; die
#     Sammel-Startdatei bündelt Ausführung und End-to-End-Prüfung.
#
#  2. Dynamisches Laden mit importlib.util:
#     Nummerierte Lernmodule lassen sich sauber über ihren Dateipfad laden,
#     ohne globale Importpfade zu verändern.
#
#  3. Automatisierte Prüfbarkeit durch Rückgabe-Dictionary:
#     Weil ``starte_alle_aufgaben(mit_ausgabe=False)`` ein strukturiertes
#     Dictionary zurückgibt, sichern Doctests alle drei Szenarien in einem Lauf.
#
# ══════════════════════════════════════════════════════════════════════════════
