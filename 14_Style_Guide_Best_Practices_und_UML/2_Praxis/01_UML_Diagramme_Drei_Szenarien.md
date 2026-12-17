# Kapitel 14 · Praxis: UML-Diagramme für drei Alltagsszenarien

## Aufgabenstellung

Wählen Sie **drei reale Alltagsszenarien** mit klaren Abläufen und wechselnden Systemzuständen aus und erstellen Sie für **jedes** Szenario alle drei wichtigen Verhaltensdiagramme der **UML (Unified Modeling Language / Vereinheitlichte Modellierungssprache)**:

1. **Anwendungsfalldiagramm (Use-Case-Diagramm):** Wer nutzt das System (Aktor), wo liegt die Systemgrenze und welche Funktionen bietet das System nach außen an?
2. **Aktivitätsdiagramm:** In welcher Schrittfolge läuft ein konkreter Vorgang ab – inklusive Entscheidungen, Verzweigungen und Schleifen?
3. **Zustandsdiagramm (Zustandsautomat):** Welche stabilen Zustände kann das System einnehmen, welche Ereignisse und Bedingungen lösen einen Zustandsübergang aus und welche Aktionen laufen dabei ab?

Die gewählten drei Szenarien in dieser Musterlösung:

- **Szenario 1:** PIN-Zutrittskontrolle (maximal 3 Fehlversuche, danach Alarmsperre und Administrator-Freischaltung) → Python-Umsetzung in `01_A_Zutrittskontrolle_PIN_Automat.py` / `01_B_Zutrittskontrolle_PIN_Automat.py`
- **Szenario 2:** Kaffeevollautomat (Bereitschaft, Wasser- und Bohnenprüfung, Aufheizen, Brühen und Nachfüllbedarf) → Python-Umsetzung in `02_A_Kaffeevollautomat_Ablauf.py` / `02_B_Kaffeevollautomat_Ablauf.py`
- **Szenario 3:** Temperatursensor mit Alarm über 90 °C (Normalbetrieb, Vorwarnung ab 75 °C, Alarm über 90 °C mit Selbsthaltung und Quittierung erst nach Abkühlung unter 80 °C) → Python-Umsetzung in `03_A_Temperatursensor_Alarm.py` / `03_B_Temperatursensor_Alarm.py`

---

## UML-Zeichen-Kurzreferenz zum Zeichnen auf Papier

Wenn Sie ein UML-Diagramm auf Papier oder am Whiteboard zeichnen, reichen diese wenigen Grundformen vollständig aus:

| Diagrammart | Element | Zeichnung auf Papier | Bedeutung & Merkregel |
| :--- | :--- | :--- | :--- |
| **Anwendungsfall** | **Aktor** | Strichmännchen (oder Rechteck mit `<<actor>>`) | Rolle außerhalb des Systems (Mensch oder Fremdsystem). Steht immer **außerhalb** der Systemgrenze. |
| **Anwendungsfall** | **Systemgrenze** | Großes Rechteck, Systemname oben innen | Trennt klar, was zum eigenen System gehört und was außerhalb liegt. |
| **Anwendungsfall** | **Anwendungsfall** | Oval mit Verb + Substantiv, z. B. `( PIN prüfen )` | Beschreibt **was** das System leistet – nicht die technischen Details im Inneren. |
| **Anwendungsfall** | `<<include>>` | Gestrichelter Pfeil `A - - -> B` mit `<<include>>` | **Pflicht-Teilfunktion:** Immer wenn A läuft, wird B zwingend mit ausgeführt. |
| **Anwendungsfall** | `<<extend>>` | Gestrichelter Pfeil `B - - -> A` mit `<<extend>>` | **Optionale Erweiterung:** B greift nur unter einer Bedingung in A ein (Pfeil zeigt **zum** Basis-Anwendungsfall!). |
| **Aktivität / Zustand** | **Startknoten** | Ausgefüllter schwarzer Punkt `●` | Eindeutiger Einstiegspunkt des Ablaufs oder des Startzustands. |
| **Aktivität / Zustand** | **Endknoten** | Ausgefüllter Punkt im Kreis `◉` | Beendet den Ablauf bzw. den Lebenszyklus des Automaten. |
| **Aktivität** | **Aktivität / Aktion** | Abgerundetes Rechteck `( Wasser aufheizen )` | Ein einzelner Arbeitsschritt im Ablauf. |
| **Aktivität** | **Verzweigung / Raute** | Raute `◇` mit Bedingungen in eckigen Klammern `[ja]` / `[nein]` | Entscheidungspunkt (Guard-Bedingung) oder Zusammenführung zweier Zweige. |
| **Zustand** | **Zustand** | Abgerundetes Rechteck mit Kopfzeile und optionalem Block | Stabiler Wartezustand mit optionalen internen Aktionen: `entry / ...` (beim Betreten), `do / ...` (währenddessen), `exit / ...` (beim Verlassen). |
| **Zustand** | **Übergang (Transition)** | Durchgezogener Pfeil mit Beschriftung `Ereignis [Bedingung] / Aktion` | Beispiel: `pin_pruefen [falsch und versuche == 3] / alarm_ausloesen()`. Alle drei Teile sind optional. |

> **Wichtige Faustregel für `<<include>>` vs. `<<extend>>`:**
> Bei `<<include>>` zeigt der Pfeil **weg** vom Hauptfall hin zum verpflichtenden Baustein (`Kaffee beziehen - - -> <<include>> Füllstand prüfen`).
> Bei `<<extend>>` zeigt der Pfeil **hin** zum Hauptfall, weil der Sonderfall den Hauptfall nur bei Bedarf ergänzt (`Nachfüllhinweis anzeigen - - -> <<extend>> Kaffee beziehen`).

---

## Szenario 1: PIN-Zutrittskontrolle

**Kurzbeschreibung:** Eine gesicherte Zugangstür besitzt ein Tastenfeld. Eine zugangsberechtigte Person gibt eine PIN (Personal Identification Number / persönliche Identifikationsnummer) ein. Ist die PIN korrekt, wird die Tür freigegeben und schließt danach wieder automatisch in die Bereitschaft. Nach **3 falschen Eingaben** sperrt sich das System dauerhaft im Alarmzustand. Nur ein Administrator kann die Sperre mit einem gültigen Master-Code wieder aufheben.

### 1.1 Anwendungsfalldiagramm (Use-Case)

**Mermaid-Darstellung:**

```mermaid
flowchart LR
    Mitarbeiter(["Aktor: Mitarbeiter"])
    Admin(["Aktor: Administrator"])

    subgraph SG["System: PIN-Zutrittskontrolle"]
        UC1(["PIN eingeben und Zutritt anfordern"])
        UC2(["PIN gegen Referenz prüfen"])
        UC3(["Alarmsperre auslösen"])
        UC4(["Tür schließen"])
        UC5(["Anlage per Master-Code entsperren"])
    end

    Mitarbeiter --- UC1
    Mitarbeiter --- UC4
    Admin --- UC5

    UC1 -. "<<include>>" .-> UC2
    UC3 -. "<<extend>> (nach 3 Fehlversuchen)" .-> UC1
```

**Papier-Skizze (Unicode):**

```text
                      ┌─────────────────────────────────────────────────┐
                      │         System: PIN-Zutrittskontrolle           │
                      │                                                 │
   O                  │   ( PIN eingeben & Zutritt )  - - - > <<include>>
  /|\  Mitarbeiter ───┼──▶(       anfordern        )     ( PIN prüfen ) │
  / \                 │              ▲                                  │
   │                  │              │ <<extend>>                       │
   │                  │              │ [3 Fehlversuche]                 │
   │                  │      ( Alarmsperre auslösen )                   │
   │                  │                                                 │
   └──────────────────┼──▶( Tür schließen )                             │
                      │                                                 │
   O                  │                                                 │
  /|\  Administrator ─┼──▶( Anlage per Master-Code entsperren )         │
  / \                 └─────────────────────────────────────────────────┘
```

### 1.2 Aktivitätsdiagramm

**Mermaid-Darstellung:**

```mermaid
flowchart TD
    Start(("● Start")) --> Eingabe["PIN am Tastenfeld eingeben"]
    Eingabe --> Gesperrt{"Anlage im Zustand GESPERRT_ALARM?"}
    Gesperrt -->|"[ja]"| Hinweis["Sperrmeldung anzeigen"]
    Hinweis --> Ende1(("◉ Ende"))

    Gesperrt -->|"[nein]"| Pruefen["Eingegebene PIN prüfen"]
    Pruefen --> Korrekt{"PIN korrekt?"}
    Korrekt -->|"[ja]"| Reset["Fehlversuche auf 0 setzen"]
    Reset --> Oeffnen["Tür freigeben"]
    Oeffnen --> Schliessen["Tür wieder schließen"]
    Schliessen --> Ende2(("◉ Ende"))

    Korrekt -->|"[nein]"| Zaehlen["Fehlversuche um 1 erhöhen"]
    Zaehlen --> Limit{"Fehlversuche >= 3?"}
    Limit -->|"[ja]"| Alarm["Alarmsperre aktivieren"]
    Alarm --> Ende3(("◉ Ende"))
    Limit -->|"[nein]"| Ablehnen["Fehlermeldung anzeigen"]
    Ablehnen --> Ende4(("◉ Ende"))
```

**Papier-Skizze (Unicode):**

```text
           ●
           │
           ▼
   ( PIN eingeben )
           │
           ▼
    ◇ Anlage gesperrt? ◇──[ja]──▶ ( Sperrmeldung anzeigen ) ──▶ ◉
           │ [nein]
           ▼
     ◇ PIN korrekt? ◇
      ├──[ja]──▶ ( Fehlversuche = 0 ) ──▶ ( Tür freigeben ) ──▶ ( Tür schließen ) ──▶ ◉
      │
      └──[nein]─▶ ( Fehlversuche + 1 )
                         │
                         ▼
                  ◇ Versuche >= 3? ◇
                   ├──[ja]──▶ ( Alarmsperre aktivieren ) ──▶ ◉
                   └──[nein]─▶ ( Fehlermeldung anzeigen ) ──▶ ◉
```

### 1.3 Zustandsdiagramm (Zustandsautomat)

**Mermaid-Darstellung:**

```mermaid
stateDiagram-v2
    [*] --> GESPERRT_BEREIT : Systemstart / fehlversuche = 0

    state GESPERRT_BEREIT {
        [*] --> bereit_info
        bereit_info : entry / schloss_verriegeln()
        bereit_info : do / auf_pin_eingabe_warten()
    }

    state FREIGEGEBEN {
        [*] --> frei_info
        frei_info : entry / schloss_entriegeln()
        frei_info : exit / schloss_verriegeln()
    }

    state GESPERRT_ALARM {
        [*] --> alarm_info
        alarm_info : entry / alarm_signal_starten()
        alarm_info : do / normale_pins_blockieren()
        alarm_info : exit / alarm_signal_stoppen()
    }

    GESPERRT_BEREIT --> GESPERRT_BEREIT : pin_pruefen [falsch und versuche < 3] / versuche += 1
    GESPERRT_BEREIT --> FREIGEGEBEN : pin_pruefen [korrekt] / versuche = 0
    GESPERRT_BEREIT --> GESPERRT_ALARM : pin_pruefen [falsch und versuche == 3] / sperre_setzen()
    FREIGEGEBEN --> GESPERRT_BEREIT : tuer_schliessen
    GESPERRT_ALARM --> GESPERRT_BEREIT : admin_entsperren [master_code korrekt] / versuche = 0
```

**Papier-Skizze (Unicode):**

```text
  ● ──▶ ┌─────────────────────────────┐   pin_pruefen [korrekt] / versuche = 0   ┌───────────────────────┐
        │      GESPERRT_BEREIT        │ ───────────────────────────────────────▶ │      FREIGEGEBEN      │
        ├─────────────────────────────┤                                          ├───────────────────────┤
        │ entry / schloss_verriegeln  │ ◀─────────────────────────────────────── │ entry / entriegeln    │
        │ do / auf PIN warten         │              tuer_schliessen             │ exit / verriegeln     │
        └──────────┬────────▲─────────┘                                          └───────────────────────┘
          │        │        │
   [falsch,        │        │ admin_entsperren [master_code korrekt] / versuche = 0
   versuche < 3]   │        │
   / versuche += 1 │        │
          └────────┘        │
                            │
   pin_pruefen [falsch,     │
   versuche == 3]           │
   / alarm_aktivieren       │
                   ▼        │
        ┌─────────────────────────────┐
        │       GESPERRT_ALARM        │
        ├─────────────────────────────┤
        │ entry / alarm_starten       │
        │ do / normale PINs blocken   │
        │ exit / alarm_stoppen        │
        └─────────────────────────────┘
```

---

## Szenario 2: Kaffeevollautomat

**Kurzbeschreibung:** Ein Benutzer fordert per Knopfdruck eine Tasse Kaffee an. Vor dem Brühen prüft der Vollautomat immer die Vorräte für **Wasser (mindestens 150 ml)** und **Bohnen (mindestens 12 g)**. Reichen beide Vorräte aus, heizt die Maschine auf, brüht die Tasse und zieht die verbrauchten Mengen ab. Fehlen Wasser oder Bohnen – entweder schon vor dem Start oder direkt nach der ausgegebenen Tasse –, wechselt das Gerät in den Zustand `NACHFUELLEN`, bis der Benutzer wieder genügend Vorrat auffüllt.

### 2.1 Anwendungsfalldiagramm (Use-Case)

**Mermaid-Darstellung:**

```mermaid
flowchart LR
    Benutzer(["Aktor: Kaffeetrinker"])

    subgraph SG["System: Kaffeevollautomat"]
        UC1(["Tasse Kaffee beziehen"])
        UC2(["Wasser- und Bohnenstand prüfen"])
        UC3(["Wasser aufheizen und brühen"])
        UC4(["Nachfüllbedarf melden"])
        UC5(["Wasser und Bohnen nachfüllen"])
    end

    Benutzer --- UC1
    Benutzer --- UC5

    UC1 -. "<<include>>" .-> UC2
    UC1 -. "<<include>>" .-> UC3
    UC4 -. "<<extend>> (Vorrat zu niedrig)" .-> UC1
```

**Papier-Skizze (Unicode):**

```text
                    ┌─────────────────────────────────────────────────────┐
                    │            System: Kaffeevollautomat                │
                    │                                                     │
   O                │  ( Tasse Kaffee beziehen ) - - -> <<include>>       │
  /|\  Benutzer ────┼─▶            ▲             ( Vorräte prüfen )       │
  / \    │          │              │ - - - - - - - - -> <<include>>       │
         │          │              │             ( Aufheizen & brühen )   │
         │          │   <<extend>> │ [Wasser < 150 ml oder Bohnen < 12 g] │
         │          │  ( Nachfüllbedarf melden )                          │
         │          │                                                     │
         └──────────┼─▶( Wasser und Bohnen nachfüllen )                   │
                    └─────────────────────────────────────────────────────┘
```

### 2.2 Aktivitätsdiagramm

**Mermaid-Darstellung:**

```mermaid
flowchart TD
    Start(("● Start")) --> Taste["Bezugstaste drücken"]
    Taste --> Pruefen["Wasserstand und Bohnenmenge prüfen"]
    Pruefen --> Genug{"Wasser >= 150 ml UND Bohnen >= 12 g?"}

    Genug -->|"[nein]"| Melden["Fehlende Ressourcen anzeigen"]
    Melden --> Nachfuellen["Benutzer füllt Wasser oder Bohnen nach"]
    Nachfuellen --> Pruefen

    Genug -->|"[ja]"| Heizen["Wasser auf Brühtemperatur aufheizen"]
    Heizen --> Bruehen["Bohnen mahlen und Kaffee brühen"]
    Bruehen --> Abziehen["150 ml Wasser und 12 g Bohnen abziehen"]
    Abziehen --> RestCheck{"Reicht Restvorrat für nächste Tasse?"}
    RestCheck -->|"[ja]"| Bereit["Status BEREIT anzeigen"]
    RestCheck -->|"[nein]"| NachfuellStatus["Status NACHFUELLEN anzeigen"]
    Bereit --> Ende(("◉ Ende"))
    NachfuellStatus --> Ende
```

**Papier-Skizze (Unicode):**

```text
              ●
              │
              ▼
      ( Bezugstaste drücken )
              │
              ▼
      ( Vorräte prüfen ) ◀───────────────────────────┐
              │                                      │
              ▼                                      │
   ◇ Wasser >= 150 ml UND ◇──[nein]──▶ ( Meldung ) ──▶ ( Nachfüllen )
   ◇ Bohnen >= 12 g?      ◇
              │ [ja]
              ▼
      ( Aufheizen & Brühen )
              │
              ▼
      ( Verbrauch abziehen )
              │
              ▼
   ◇ Genug für nächste Tasse? ◇
    ├──[ja]───▶ ( Status: BEREIT ) ──────▶ ◉
    └──[nein]─▶ ( Status: NACHFUELLEN ) ─▶ ◉
```

### 2.3 Zustandsdiagramm (Zustandsautomat)

**Mermaid-Darstellung:**

```mermaid
stateDiagram-v2
    [*] --> BEREIT : Start [Wasser >= 150 ml und Bohnen >= 12 g]
    [*] --> NACHFUELLEN : Start [Vorrat zu niedrig]

    state BEREIT {
        [*] --> bereit_txt
        bereit_txt : do / auf_bezugstaste_warten()
    }

    state BRUEHT {
        [*] --> brueht_txt
        brueht_txt : entry / heizung_aktivieren()
        brueht_txt : do / kaffee_bruehen_und_ausgeben()
        brueht_txt : exit / verbrauch_abziehen()
    }

    state NACHFUELLEN {
        [*] --> nach_txt
        nach_txt : entry / fehlende_ressourcen_melden()
        nach_txt : do / bezug_sperren()
    }

    BEREIT --> BRUEHT : tasse_bruehen [Vorrat ausreichend]
    BRUEHT --> BEREIT : bruehvorgang_beendet [Restvorrat ausreichend]
    BRUEHT --> NACHFUELLEN : bruehvorgang_beendet [Restvorrat zu niedrig]
    NACHFUELLEN --> NACHFUELLEN : nachfuellen [weiterhin zu wenig]
    NACHFUELLEN --> BEREIT : nachfuellen [Wasser >= 150 ml und Bohnen >= 12 g]
```

**Papier-Skizze (Unicode):**

```text
  ● ──▶ ┌───────────────────────┐   tasse_bruehen [Vorrat ok]   ┌─────────────────────────────┐
        │        BEREIT         │ ────────────────────────────▶ │           BRUEHT            │
        ├───────────────────────┤                               ├─────────────────────────────┤
        │ do / auf Taste warten │ ◀──────────────────────────── │ entry / aufheizen           │
        └──────────▲────────────┘   fertig [Restvorrat ok]      │ do / mahlen & brühen        │
                   │                                            │ exit / Verbrauch abziehen   │
                   │ nachfuellen                                └──────────────┬──────────────┘
                   │ [Wasser >= 150 ml                                         │
                   │  und Bohnen >= 12 g]                                      │ fertig
                   │                                                           │ [Restvorrat zu niedrig]
        ┌──────────┴────────────┐                                              │
        │      NACHFUELLEN      │ ◀────────────────────────────────────────────┘
        ├───────────────────────┤
        │ entry / Meldung zeigen│
        │ do / Bezug blockieren │
        └───────────────────────┘
```

---

## Szenario 3: Temperatursensor mit Alarm über 90 °C

**Kurzbeschreibung:** Ein Temperatursensor überwacht kontinuierlich eine technische Anlage (zum Beispiel einen Serverraum oder eine Heizpumpe). Unter **75 °C** herrscht Normalbetrieb (`NORMAL`). Von **75 °C bis einschließlich 90 °C** meldet das System eine Vorwarnung (`WARNUNG`). Überschreitet der Messwert **90 °C** (strikt größer als 90 °C), löst das System den Zustand `ALARM` aus. Aus Sicherheitsgründen gilt **Selbsthaltung**: Selbst wenn die Temperatur danach wieder sinkt, bleibt `ALARM` aktiv, bis die Temperatur **unter 80 °C** liegt **und** ein Operator den Alarm ausdrücklich quittiert.

### 3.1 Anwendungsfalldiagramm (Use-Case)

**Mermaid-Darstellung:**

```mermaid
flowchart LR
    Sensor(["Aktor: Temperatursensor"])
    Operator(["Aktor: Anlagen-Operator"])

    subgraph SG["System: Temperaturwächter"]
        UC1(["Messwert erfassen und bewerten"])
        UC2(["Vorwarnung anzeigen"])
        UC3(["Alarm mit Selbsthaltung auslösen"])
        UC4(["Alarm quittieren"])
        UC5(["Abkühlbedingung unter 80 °C prüfen"])
    end

    Sensor --- UC1
    Operator --- UC4

    UC2 -. "<<extend>> (75 bis 90 °C)" .-> UC1
    UC3 -. "<<extend>> (über 90 °C)" .-> UC1
    UC4 -. "<<include>>" .-> UC5
```

**Papier-Skizze (Unicode):**

```text
                      ┌──────────────────────────────────────────────────┐
                      │           System: Temperaturwächter              │
                      │                                                  │
   <<actor>>          │   ( Messwert erfassen & bewerten )               │
   Temperatur- ───────┼──▶         ▲              ▲                      │
   sensor             │            │ <<extend>>   │ <<extend>>           │
                      │            │ [75..90 °C]  │ [> 90 °C]            │
                      │     ( Vorwarnung )  ( Alarm auslösen )           │
                      │                                                  │
   O                  │                                                  │
  /|\  Operator ──────┼──▶( Alarm quittieren ) - - -> <<include>>        │
  / \                 │                      ( Temperatur < 80 °C prüfen)│
                      └──────────────────────────────────────────────────┘
```

### 3.2 Aktivitätsdiagramm

**Mermaid-Darstellung:**

```mermaid
flowchart TD
    Start(("● Start")) --> Lesen["Neuen Messwert in °C einlesen"]
    Lesen --> SchonAlarm{"Aktueller Zustand bereits ALARM?"}

    SchonAlarm -->|"[ja]"| Selbsthaltung["Alarm bleibt per Selbsthaltung aktiv"]
    Selbsthaltung --> Quittiert{"Operator drückt Quittieren?"}
    Quittiert -->|"[nein]"| Ende1(("◉ Ende"))
    Quittiert -->|"[ja]"| Kuehl{"Aktuelle Temperatur < 80 °C?"}
    Kuehl -->|"[nein]"| Block["Quittierung abweisen – noch zu heiß"]
    Block --> Ende2(("◉ Ende"))
    Kuehl -->|"[ja]"| Freigabe{"Temperatur >= 75 °C?"}
    Freigabe -->|"[ja]"| ZurWarnung["Zustand auf WARNUNG setzen"]
    Freigabe -->|"[nein]"| ZuNormal["Zustand auf NORMAL setzen"]
    ZurWarnung --> Ende3(("◉ Ende"))
    ZuNormal --> Ende4(("◉ Ende"))

    SchonAlarm -->|"[nein]"| Ueber90{"Temperatur > 90 °C?"}
    Ueber90 -->|"[ja]"| SetAlarm["Zustand auf ALARM setzen"]
    SetAlarm --> Ende5(("◉ Ende"))
    Ueber90 -->|"[nein]"| Ab75{"Temperatur >= 75 °C?"}
    Ab75 -->|"[ja]"| SetWarn["Zustand auf WARNUNG setzen"]
    Ab75 -->|"[nein]"| SetNorm["Zustand auf NORMAL setzen"]
    SetWarn --> Ende6(("◉ Ende"))
    SetNorm --> Ende7(("◉ Ende"))
```

**Papier-Skizze (Unicode):**

```text
             ●
             │
             ▼
    ( Messwert einlesen )
             │
             ▼
    ◇ Schon im ALARM? ◇──[ja]──▶ ( Selbsthaltung ) ──▶ ◇ Quittierung & T < 80 °C? ◇
             │ [nein]                                    ├──[nein]─▶ ( bleibt ALARM ) ──▶ ◉
             ▼                                           └──[ja]───▶ ◇ T >= 75 °C? ◇
     ◇ T > 90 °C? ◇──[ja]──▶ ( Zustand: ALARM ) ──▶ ◉                 ├──[ja]───▶ ( WARNUNG ) ──▶ ◉
             │ [nein]                                                 └──[nein]─▶ ( NORMAL )  ──▶ ◉
             ▼
     ◇ T >= 75 °C? ◇
      ├──[ja]───▶ ( Zustand: WARNUNG ) ──▶ ◉
      └──[nein]─▶ ( Zustand: NORMAL )  ──▶ ◉
```

### 3.3 Zustandsdiagramm (Zustandsautomat)

**Mermaid-Darstellung:**

```mermaid
stateDiagram-v2
    [*] --> NORMAL : Start [T < 75 °C]

    state NORMAL {
        [*] --> norm_txt
        norm_txt : entry / gruene_status_led()
        norm_txt : do / temperatur_ueberwachen()
    }

    state WARNUNG {
        [*] --> warn_txt
        warn_txt : entry / gelbe_warn_led()
        warn_txt : do / kuehlung_erhoehen()
    }

    state ALARM {
        [*] --> alarm_txt
        alarm_txt : entry / sirene_und_rote_led_ein()
        alarm_txt : do / alarm_halten_bis_quittierung()
        alarm_txt : exit / sirene_aus()
    }

    NORMAL --> WARNUNG : messwert [75 <= T <= 90]
    WARNUNG --> NORMAL : messwert [T < 75]
    NORMAL --> ALARM : messwert [T > 90]
    WARNUNG --> ALARM : messwert [T > 90]
    ALARM --> ALARM : messwert [beliebig] / Selbsthaltung aktiv
    ALARM --> ALARM : quittieren [T >= 80] / abweisen
    ALARM --> WARNUNG : quittieren [75 <= T < 80] / alarm_loeschen()
    ALARM --> NORMAL : quittieren [T < 75] / alarm_loeschen()
```

**Papier-Skizze (Unicode):**

```text
  ● ──▶ ┌─────────────────────┐    messwert [75..90 °C]    ┌─────────────────────┐
        │       NORMAL        │ ─────────────────────────▶ │       WARNUNG       │
        ├─────────────────────┤                            ├─────────────────────┤
        │ entry / grüne LED   │ ◀───────────────────────── │ entry / gelbe LED   │
        └─────────┬────────▲──┘      messwert [< 75 °C]    └──────────┬────────▲─┘
                  │        │                                          │        │
      messwert    │        │ quittieren [T < 75 °C]       messwert    │        │ quittieren
      [T > 90 °C] │        │                              [T > 90 °C] │        │ [75 <= T < 80 °C]
                  ▼        │                                          ▼        │
        ┌──────────────────┴──────────────────────────────────────────┴────────┴─┐
        │                                 ALARM                                  │
        ├────────────────────────────────────────────────────────────────────────┤
        │ entry / Sirene & rote LED ein                                          │
        │ do / Selbsthaltung: Messwerte allein löschen den Alarm NICHT           │
        │ exit / Sirene aus                                                      │
        └────────────────────────────────────────────────────────────────────────┘
```

---

## Verbindung zu den Python-Praxisdateien

Jedes Zustandsdiagramm aus diesem Dokument lässt sich eins zu eins in eine kleine, prüfbare Python-Klasse übertragen:

| Szenario | Zustände im Diagramm | Kompakte Lösung (A) | Ausführliche Lernversion (B) |
| :--- | :--- | :--- | :--- |
| **1 · PIN-Zutrittskontrolle** | `GESPERRT_BEREIT`, `FREIGEGEBEN`, `GESPERRT_ALARM` | `01_A_Zutrittskontrolle_PIN_Automat.py` | `01_B_Zutrittskontrolle_PIN_Automat.py` |
| **2 · Kaffeevollautomat** | `BEREIT`, `BRUEHT`, `NACHFUELLEN` | `02_A_Kaffeevollautomat_Ablauf.py` | `02_B_Kaffeevollautomat_Ablauf.py` |
| **3 · Temperatursensor** | `NORMAL`, `WARNUNG`, `ALARM` | `03_A_Temperatursensor_Alarm.py` | `03_B_Temperatursensor_Alarm.py` |
| **Alle drei gemeinsam** | Gesamtdurchlauf & Prüfergebnis | `00_A_Alle_Aufgaben.py` | `00_B_Alle_Aufgaben.py` |
