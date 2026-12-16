# Kapitel 02 – Übung: Grundlagen der Programmierung

Themenbereiche: Softwareentwicklung & Skripte · Algorithmen & Komplexitätsanalyse · Programmierparadigmen

---

## Aufgabe 1: Programmierung, Skripte und Umsetzung von Anforderungen

**Szenario:** Für den internen Betrieb soll ein kleines Hilfsprogramm zur regelmäßigen Auswertung von Webserver-Protokolldateien entstehen. Eine neue Fachkraft möchte sofort Code schreiben, ohne das Vorgehen vorher zu strukturieren.

### a) Warum ist direktes Losprogrammieren ohne Planung riskant?
Ohne vorherige Analyse und Planung bleiben Anforderungen unklar oder unvollständig. Das führt schnell zu fehlerhafter Logik, unnötigem Umbauaufwand, schwer wartbarem Code und verfehlten Zielen.

### b) Unterschied zwischen kompilierten und interpretierten Programmiersprachen
- **Kompilierte Sprachen** (z. B. C, C++, Rust): Ein Compiler übersetzt den gesamten Quellcode *vor* der Ausführung in Maschinencode. Dadurch laufen Programme meist sehr schnell, müssen aber für jede Zielplattform neu übersetzt werden.
- **Interpretierte Sprachen** (z. B. Python, JavaScript): Ein Interpreter liest und führt den Code direkt zur Laufzeit aus (oft über Bytecode). Das beschleunigt Entwicklung und Tests und erhöht die Plattformunabhängigkeit, ist aber in der Regel etwas langsamer als nativer Maschinencode.

### c) Skript oder klassische Anwendung für die Protokollauswertung?
Für die automatisierte Auswertung von Webserver-Protokolldateien eignet sich eher ein **Skript**:
- **Skript (typisches Merkmal):** Klein, schnell geschrieben, meist interpretiert (z. B. Python oder Bash), ideal für Automatisierung, Textverarbeitung und wiederkehrende Verwaltungsaufgaben.
- **Klassisches Programm (typisches Merkmal):** Umfangreicher, oft kompiliert, mit fester Architektur, eigener Benutzeroberfläche und längerem Entwicklungszyklus.

### d) Vier Kriterien für die Auswahl von Programmiersprache und Werkzeugen
1. **Einsatzgebiet / Anforderungen** (z. B. Automatisierung, Datenanalyse, Web, Performance)
2. **Zielplattform und Betriebssystem** (Windows, Linux, macOS, Server)
3. **Verfügbare Bibliotheken und Ökosystem** (Fertige Module, Community, Dokumentation)
4. **Kenntnisse im Team sowie Wartbarkeit / Kosten** (Lizenzen, langfristiger Support)

---

## Aufgabe 2: Algorithmen und ihre Eigenschaften

**Szenario:** Um in einer sortierten Artikelliste rasch einen bestimmten Eintrag zu finden, wird ein Suchalgorithmus entworfen und bewertet.

### a) Vier grundlegende Eigenschaften eines Algorithmus

| Eigenschaft | Erläuterung (in einem kurzen Satz) |
| --- | --- |
| **Eindeutigkeit** | Jeder Schritt ist klar und unmissverständlich formuliert, sodass genau feststeht, was als Nächstes zu tun ist. |
| **Endlichkeit** | Der Algorithmus besteht aus endlich vielen Anweisungen und kommt nach endlich vielen Schritten zu einem Ende (Terminierung). |
| **Ausführbarkeit** | Jeder einzelne Schritt ist tatsächlich umsetzbar und kann von der ausführenden Maschine bzw. Person durchgeführt werden. |
| **Determiniertheit** | Bei denselben Eingabewerten liefert der Algorithmus bei jedem Durchlauf immer exakt dasselbe Ergebnis. |

---

## Aufgabe 3: Programmierparadigmen

### a) Imperative vs. deklarative Programmierung („Wie“ vs. „Was“)
- **Imperative Programmierung („Wie“):** Beschreibt Schritt für Schritt die genaue Abfolge von Anweisungen und Zustandsänderungen, um ein Ziel zu erreichen (z. B. Schleifen, Variablenänderungen in Python, C oder Java).
- **Deklarative Programmierung („Was“):** Beschreibt das gewünschte Ergebnis oder die Regeln, ohne den genauen technischen Ausführungsweg vorzugeben (z. B. SQL-Abfragen wie `SELECT * FROM artikel WHERE aktiv = 1` oder HTML).

### b) Drei Beispiele für Programmiersprachen
Zum Beispiel: **Python**, **Java**, **C++** (weitere gültige Beispiele: C#, JavaScript, SQL, Rust, Go).
