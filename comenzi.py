import os
import unicodedata
import webbrowser
from datetime import datetime
from urllib.parse import quote

# Cuvantul pe care il spui -> ce deschidem pe Windows
APLICATII = {
    "notepad": "notepad.exe",
    "calculator": "calc.exe",
    "chrome": "chrome",
    "spotify": "spotify:",
}

ZILE = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]


def normalizeaza(text):
    # Facem textul usor de comparat: litere mici, fara diacritice, fara punctuatie.
    text = text.lower()
    # NFD desparte litera de semnul ei (litera + semn), apoi stergem semnele
    text = unicodedata.normalize("NFD", text)
    rezultat = ""
    for litera in text:
        if not unicodedata.combining(litera):
            rezultat = rezultat + litera
    # Scoatem si apostroful, ca "what's" sa devina "whats"
    for semn in ".,?!;:'":
        rezultat = rezultat.replace(semn, "")
    return rezultat.strip()


def deschide(nume):
    try:
        os.startfile(APLICATII[nume])   # merge doar pe Windows
        return "Opening " + nume + "."
    except Exception:
        return "I could not open " + nume + "."


def incearca(text):
    # Intoarce raspunsul daca textul e o comanda locala, altfel None
    text = normalizeaza(text)
    cuvinte = text.split()
    if len(cuvinte) == 0:
        return None

    # 1. "open notepad" (comanda trebuie sa inceapa cu "open")
    if cuvinte[0] == "open":
        for nume in APLICATII:
            if nume in text:
                return deschide(nume)
        return "I don't know how to open that."

    # 2. "search for cats on google" sau "google cats"
    if cuvinte[0] == "search" or cuvinte[0] == "google":
        subiect = text.replace(cuvinte[0], "", 1).replace("on google", "").strip()
        if subiect.startswith("for "):
            subiect = subiect[4:]
        if subiect == "":
            return "What should I search for?"
        webbrowser.open("https://www.google.com/search?q=" + quote(subiect))
        return "Searching Google for " + subiect + "."

    # Pentru ora si data cerem intrebari scurte (maxim 5 cuvinte).
    # Altfel "what time does the shop close" ar primi ora curenta.
    scurta = len(cuvinte) <= 5

    # 3. "what time is it" / "what's the time"
    if scurta and "time" in cuvinte and ("what" in cuvinte or "whats" in cuvinte):
        return "It is " + datetime.now().strftime("%H:%M") + "."

    # 4. "what day is it today" / "what's the date today"
    if scurta and ("date" in cuvinte or "day" in cuvinte) and ("today" in cuvinte or "todays" in cuvinte):
        acum = datetime.now()
        return "Today is " + ZILE[acum.weekday()] + ", " + acum.strftime("%B %d, %Y") + "."

    # Nu e comanda locala: lasam modelul sa raspunda
    return None