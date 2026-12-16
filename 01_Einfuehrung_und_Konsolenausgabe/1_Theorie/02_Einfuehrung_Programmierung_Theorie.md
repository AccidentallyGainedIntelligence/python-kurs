# Kapitel 01 – Grundlagen: Einführung in die Programmierung

## 1 & 2. Guido van Rossums „King's Day Speech“
- **Kernaussage:** Programmiersprachen sind vor allem **Kommunikationswerkzeuge zwischen Menschen** (Entwicklern), nicht nur Befehle für den Computer.
- Guter Code muss für Menschen lesbar und verständlich sein.

## 3 & 4. Klartext-Algorithmus (Morgenroutine) & 4 Eigenschaften
Ein guter Algorithmus ist **endlich**, **eindeutig**, **ausführbar** und **determiniert**:
1. Um 07:00 Uhr aufstehen und den Wecker ausschalten.
2. 10 Minuten warm im Badezimmer duschen.
3. Hemd, Hose, Socken und Schuhe aus dem Schrank holen und anziehen.
4. In der Küche Müsli mit Milch zubereiten und essen.
5. Um 08:00 Uhr das Haus verlassen und mit dem Fahrrad zur Arbeit fahren.

## 5. Begriffs-Mindmap
```text
Algorithmus
└── Programmiersprache
    ├── Paradigma (z. B. objektorientiert, funktional)
    ├── Datentypen (int, float, str, bool)
    ├── Variablen
    │   └── Zuweisung (z. B. x = 5)
    └── Operatoren (z. B. +, -, *, /)
```

## 6. Stack Overflow Umfrage – Beliebtheit von Python
- Über 50 % der befragten Entwickler nutzen Python aktiv.
- Besonders stark bei Einsteigern, Data Science, KI und Webentwicklung.

## 7. Debugging & „Bug“
- **Debugging:** Fehler im Code systematisch finden, analysieren und beheben (per `print()`, Debugger, Logs, Tests).
- **Woher kommt „Bug“?** 1947 fand das Team um Grace Hopper eine echte Motte (engl. *bug*), die ein Relais im Computer *Harvard Mark II* blockierte – und klebte sie als „first actual case of bug being found“ ins Logbuch.

## Zusatz: Wichtige Programmier-Begriffe
| Begriff | Einfache Erklärung |
| --- | --- |
| **Laufzeit** | Zeitraum, in dem das Programm wirklich ausgeführt wird (Start bis Ende). |
| **Zeitkomplexität** | Wie stark die Laufzeit wächst, wenn mehr Daten reinkommen (z. B. `O(n)`, `O(n²)`). |
| **Syntax** | Grammatik / Schreibregeln einer Programmiersprache (Klammern, Doppelpunkt, Einrückung). |
| **Kompilierungszeit** | Zeit, die ein Compiler zum Übersetzen in Maschinencode braucht (z. B. Java, C++). |
| **Bytecode** | Zwischencode zwischen Quellcode und Maschinencode (in Python `.pyc`-Dateien). |
| **Code-Snippet** | Kleiner, eigenständiger Code-Ausschnitt als Beispiel oder Test. |

## Zusatz: Python vs. Java (Syntax-Vergleich)
- **Typen:** Java braucht explizite Typen (`int zahl = 5;`), Python erkennt sie automatisch (`zahl = 5`).
- **Semikolon:** Java braucht `;` am Zeilenende, Python nicht.
- **Blöcke:** Java nutzt `{ ... }`, Python nutzt Doppelpunkt `:` + 4 Leerzeichen Einrückung.
- **Ausgabe:** Java `System.out.println("Text");` vs. Python `print("Text")`.
