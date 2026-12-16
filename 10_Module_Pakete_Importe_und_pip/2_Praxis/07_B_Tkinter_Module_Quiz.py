"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 10 · PRAXISAUFGABE 7
  Multiple-Choice-Quiz mit `tkinter` – Logik sauber von der GUI getrennt
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Verstehen, warum wir die reine Quiz-Logik (`mische_optionen`,
     `pruefe_antwort`) von der grafischen Oberfläche (`tkinter`) trennen.
  2. Mit `tkinter` ein einfaches Desktop-Fenster aus Labels und Buttons
     aufbauen und Klick-Aktionen per `lambda`-Callback verdrahten.
  3. Die `lambda text=option:`-Bindung kennenlernen, die in Schleifen die
     berüchtigte späte Variablenbindung vermeidet.

Aufgabenstellung:
Baue mit `tkinter` eine kleine grafische Oberfläche für eine
Multiple-Choice-Frage rund um Python-Module mit vier zufällig durchmischten
Antwortmöglichkeiten und direkter Rückmeldung zur Auswahl.

Die Architektur trennt zwei klar abgegrenzte Schichten:

  ┌─────────────────────────────┐      ┌─────────────────────────────┐
  │ Reine Logik (testbar!)      │ ◄──  │ GUI (`tkinter`-Fenster)     │
  │ mische_optionen / pruefe    │      │ Labels, Buttons, mainloop() │
  └─────────────────────────────┘      └─────────────────────────────┘

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  tkinter    │ Pythons eingebaute Bibliothek für grafische Benutzeroberflächen
             │ (GUI: Fenster, Textfelder, Schaltflächen).

  .pack()    │ Layout-Manager in `tkinter`, der Widgets (Labels, Buttons)
             │ ordentlich untereinander im Fenster anordnet.

  lambda     │ Kurze anonyme Hilfsfunktion (`lambda text=option: ...`), mit
             │ der jeder Button beim Klick seinen eigenen Text übergibt.

  mainloop() │ Startet die Ereignisschleife des Fensters – ab hier wartet
             │ Python auf Mausklicks, bis das Fenster geschlossen wird.

Automatische Beispieltests (Doctests):
>>> optionen = mische_optionen(QUIZ_FRAGE["optionen"], seed=42)
>>> len(optionen) == 4 and set(optionen) == set(QUIZ_FRAGE["optionen"])
True
>>> pruefe_antwort(QUIZ_FRAGE["richtig"], QUIZ_FRAGE["richtig"])
True
>>> pruefe_antwort("Mit dem Schluesselwort delete", QUIZ_FRAGE["richtig"])
False
"""

import random

QUIZ_FRAGE = {
    "frage": "Wofuer sorgt 'if __name__ == \"__main__\":' in einem eigenen Python-Modul?",
    "richtig": "Startcode laeuft nur beim direkten Ausfuehren, nicht beim Importieren.",
    "optionen": [
        "Startcode laeuft nur beim direkten Ausfuehren, nicht beim Importieren.",
        "Das Modul wird automatisch ueber pip bei PyPI hochgeladen.",
        "Alle Variablen im Modul werden automatisch global ueberschrieben.",
        "Python ueberspringt alle Funktionen innerhalb der Datei.",
    ],
}


# ──────────────────────────────────────────────────────────────────────────────
#  1 · REINE QUIZ-LOGIK (OHNE FENSTER TESTBAR)
# ──────────────────────────────────────────────────────────────────────────────
#  `mische_optionen` arbeitet auf einer Kopie (`list(optionen)`), damit die
#  ursprüngliche `QUIZ_FRAGE`-Liste unverändert bleibt.

def mische_optionen(optionen: list[str], seed: int | None = None) -> list[str]:
    """Gibt eine neu gemischte Kopie der vier Antwortoptionen zurueck."""
    kopie = list(optionen)
    random.Random(seed).shuffle(kopie)
    return kopie


def pruefe_antwort(auswahl: str, richtige_antwort: str) -> bool:
    """Prueft, ob die gewaehlte Antwort exakt der richtigen Loesung entspricht."""
    return auswahl == richtige_antwort


# ──────────────────────────────────────────────────────────────────────────────
#  2 · GRAFISCHE OBERFLÄCHE MIT `tkinter`
# ──────────────────────────────────────────────────────────────────────────────
#  `import tkinter as tk` steht bewusst erst in dieser Funktion – so lassen
#  sich die Logik-Funktionen oben auch auf Servern ohne grafische Oberfläche
#  problemlos importieren und per Doctest prüfen.

def starte_tkinter_quiz() -> None:
    """Oeffnet das grafische Multiple-Choice-Quizfenster mit ``tkinter``."""
    import tkinter as tk

    fenster = tk.Tk()
    fenster.title("Python-Module Quiz")
    fenster.geometry("620x340")

    frage_label = tk.Label(
        fenster,
        text=QUIZ_FRAGE["frage"],
        wraplength=560,
        font=("Helvetica", 13, "bold"),
        pady=16,
    )
    frage_label.pack()

    feedback_label = tk.Label(fenster, text="Bitte eine Antwort auswaehlen.", font=("Helvetica", 11))
    feedback_label.pack(pady=8)

    def auswerten(gewaehlte_option: str) -> None:
        if pruefe_antwort(gewaehlte_option, QUIZ_FRAGE["richtig"]):
            feedback_label.config(text="Richtig! Genau dafuer ist __name__ == '__main__' da.", fg="green")
        else:
            feedback_label.config(
                text=f"Leider falsch. Richtig waere: {QUIZ_FRAGE['richtig']}",
                fg="red",
            )

    # Die vier Antwortoptionen werden bei jedem Start zufaellig gemischt.
    for option in mische_optionen(QUIZ_FRAGE["optionen"]):
        knopf = tk.Button(
            fenster,
            text=option,
            wraplength=540,
            justify="left",
            padx=10,
            pady=6,
            command=lambda text=option: auswerten(text),
        )
        knopf.pack(fill="x", padx=24, pady=4)

    fenster.mainloop()


if __name__ == "__main__":
    starte_tkinter_quiz()


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Trennung von Fachlogik und Benutzeroberfläche:
#     Wenn Mischen und Auswerten in eigenen Funktionen stecken, bleiben sie
#     ohne GUI-Fenster vollständig per Doctest und Unit-Test prüfbar.
#
#  2. Standardparameter im Schleifen-`lambda`:
#     `lambda text=option: auswerten(text)` friert den aktuellen Schleifenwert
#     sofort ein – ohne `text=option` würden alle Buttons sonst denselben
#     letzten Text übergeben.
#
# ══════════════════════════════════════════════════════════════════════════════
