# Kapitel 04 – Übung: Passende Python-Datentypen bestimmen

**Szenario:** Beim Entwurf einer internen Verwaltungs- und Monitoring-Software sollen typische Stammdaten, Systemkennzahlen und Statuswerte sauber modelliert werden. Jedem Wert ist genau einer der vier Grund-Datentypen `str`, `int`, `float` oder `bool` zuzuordnen.

---

## Zuordnung mit fachlicher Begründung

| Nr. | Beschreibung (Variablenname) | Datentyp | Fachliche Begründung |
| --- | --- | --- | --- |
| 1 | Inventarnummer eines Arbeitsplatzrechners (`inventar_nr`) | `str` | Alphanumerische Kennung (enthält oft Buchstaben, Bindestriche oder führende Nullen). |
| 2 | Anzahl der eingebauten Prozessorkerne (`anzahl_cpu_kerne`) | `int` | Diskrete, ganzzahlige Anzahl ohne Nachkommastellen. |
| 3 | Durchschnittliche CPU-Auslastung in Prozent (`cpu_auslastung_prozent`) | `float` | Messwert mit Nachkommastellen für präzise Prozentangaben. |
| 4 | Status, ob eine Zwei-Faktor-Authentifizierung aktiviert ist (`ist_2fa_aktiv`) | `bool` | Eindeutiger Wahrheitswert (aktiviert / nicht aktiviert). |
| 5 | Postleitzahl eines Kundenstandorts (`plz_standort`) | `str` | Kann führende Nullen enthalten (z. B. `01067`) und wird nicht für Berechnungen genutzt. |
| 6 | Aktueller Stromverbrauch eines Servers in Kilowattstunden (`stromverbrauch_kwh`) | `float` | Physikalischer Messwert mit Nachkommastellen. |
| 7 | Anzahl der aktuell offenen Support-Tickets (`offene_tickets`) | `int` | Ganzzahliger Zählwert (inklusive `0`). |
| 8 | MAC-Adresse einer Netzwerkschnittstelle (`mac_adresse`) | `str` | Hexadezimale Zeichenkette mit Trennzeichen (Doppelpunkten/Bindestrichen). |
| 9 | Prüfergebnis, ob das nächtliche Backup erfolgreich war (`backup_erfolgreich`) | `bool` | Zwei mögliche Zustände (erfolgreich = `True` / fehlgeschlagen = `False`). |
| 10 | Netto-Stundensatz eines IT-Technikers in Euro (`stundensatz_netto`) | `float` | Geldbetrag mit Cent-Nachkommastellen. |
| 11 | ISBN-Nummer eines Fachbuchs in der Firmenbibliothek (`isbn_nummer`) | `str` | Identifikationsnummer mit Bindestrichen und möglicher Prüfziffer `'X'`. |
| 12 | Maximale Anzahl gleichzeitiger VPN-Verbindungen (`max_vpn_verbindungen`) | `int` | Ganzzahliger Schwellenwert ohne Bruchteile. |
| 13 | Gemessene Raumtemperatur im Serverraum in Grad Celsius (`raumtemperatur_celsius`) | `float` | Kontinuierlicher Sensorwert mit Nachkommastellen. |
| 14 | Kennzeichen, ob ein Benutzerkonto derzeit gesperrt ist (`konto_gesperrt`) | `bool` | Binärer Status (gesperrt / entsperrt). |
| 15 | Telefonnummer eines Ansprechpartners inklusive Vorwahl (`telefonnummer`) | `str` | Enthält führende Nullen, `'+'`-Zeichen oder Leerzeichen/Schrägstriche. |
| 16 | Dateigröße eines Logfiles in Bytes (`dateigroesse_bytes`) | `int` | Kleinste Speichereinheit Byte wird immer ganzzahlig gezählt. |
| 17 | Gewährter Rabatt auf eine Hardwarebestellung in Prozent (`rabatt_prozent`) | `float` | Kann auch krumme Prozentsätze (z. B. `7.5 %`) abbilden. |
| 18 | HTTP-Statuscode einer Serverantwort (`http_statuscode`) | `int` | Dreistellige Ganzzahl (z. B. `200`, `404`), mit der auch Bereichsprüfungen (`>= 400`) erfolgen. |
| 19 | IBAN eines Lieferanten für automatische Überweisungen (`lieferanten_iban`) | `str` | Alphanumerische Zeichenfolge mit Länderkürzel und führenden Nullen. |
| 20 | Angabe, ob ein Server gerade im Wartungsmodus läuft (`wartungsmodus_aktiv`) | `bool` | Zustandsschalter mit genau zwei Ausprägungen (ja / nein). |
