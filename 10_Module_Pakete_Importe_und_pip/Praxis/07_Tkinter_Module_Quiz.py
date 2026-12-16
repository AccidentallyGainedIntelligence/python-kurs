"""Kapitel 10 – Praxisaufgabe 7: Multiple-Choice-Quiz mit ``tkinter``.

Aufgabenstellung:
Baue mit ``tkinter`` eine kleine grafische Oberfläche für eine
Multiple-Choice-Frage rund um Python-Module mit vier zufällig durchmischten
Antwortmöglichkeiten und direkter Rückmeldung zur Auswahl.

Die Quiz-Logik (Mischen und Auswerten) ist von der grafischen Oberflaeche
getrennt, sodass sie ohne geoeffnetes Fenster per Doctest geprueft werden kann.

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


def mische_optionen(optionen: list[str], seed: int | None = None) -> list[str]:
    """Gibt eine neu gemischte Kopie der vier Antwortoptionen zurueck."""
    kopie = list(optionen)
    random.Random(seed).shuffle(kopie)
    return kopie


def pruefe_antwort(auswahl: str, richtige_antwort: str) -> bool:
    """Prueft, ob die gewaehlte Antwort exakt der richtigen Loesung entspricht."""
    return auswahl == richtige_antwort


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
