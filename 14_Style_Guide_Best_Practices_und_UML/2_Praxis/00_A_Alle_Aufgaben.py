"""Kapitel 14 · Sammel-Startdatei (A) – Alle 3 UML-Zustandsautomaten gebündelt testen.

Aufgabenstellung:
Lade alle drei Praxismodule dieses Kapitels (PIN-Zutrittskontrolle,
Kaffeevollautomat und Temperaturwächter), spiele jeweils den kompletten
Zustandsablauf durch und gib alle Prüfergebnisse gebündelt als Dictionary zurück.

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

import importlib.util
import os

_ORDNER = os.path.dirname(os.path.abspath(__file__))


def _lade_modul(dateiname: str, modulname: str):
    """Lädt eine nummerierte Aufgaben-Datei sauber über ihren Dateipfad."""
    pfad = os.path.join(_ORDNER, dateiname)
    spec = importlib.util.spec_from_file_location(modulname, pfad)
    assert spec is not None and spec.loader is not None
    modul = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modul)
    return modul


def starte_alle_aufgaben(mit_ausgabe: bool = True) -> dict[str, object]:
    """Führt alle drei UML-Praxisautomaten aus und liefert ein Prüf-Dictionary."""
    m1 = _lade_modul("01_A_Zutrittskontrolle_PIN_Automat.py", "k14_a1")
    m2 = _lade_modul("02_A_Kaffeevollautomat_Ablauf.py", "k14_a2")
    m3 = _lade_modul("03_A_Temperatursensor_Alarm.py", "k14_a3")

    # Szenario 1: PIN-Zutrittskontrolle (Freigabe, 3 Fehlversuche, Admin-Reset)
    tuer = m1.Zutrittskontrolle(gueltige_pin="4821", master_code="ADMIN-999")
    nach_korrekt = tuer.pin_pruefen("4821")
    tuer.tuer_schliessen()
    for _ in range(3):
        tuer.pin_pruefen("0000")
    alarm_zustand = tuer.zustand
    entsperrt_zustand = tuer.admin_entsperren("ADMIN-999")

    # Szenario 2: Kaffeevollautomat (Brühen, Nachfüllbedarf, Nachfüllen, 2. Tasse)
    kaffee = m2.Kaffeevollautomat(wasser_ml=200, bohnen_g=24)
    erste_tasse = kaffee.tasse_bruehen()
    mangel_meldung = kaffee.tasse_bruehen()
    kaffee.nachfuellen(wasser_ml=300, bohnen_g=0)
    zweite_tasse = kaffee.tasse_bruehen()

    # Szenario 3: Temperaturwächter (Vorwarnung, Alarm, Selbsthaltung, Quittierung)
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


if __name__ == "__main__":
    starte_alle_aufgaben(mit_ausgabe=True)
