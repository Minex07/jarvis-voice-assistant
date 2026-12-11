import os
import wave
from array import array
import sounddevice as sd
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

FRECVENTA = 16000                 # esantioane pe secunda (Whisper merge bine cu 16000)
FISIER = "inregistrare.wav"       # fisierul temporar in care salvam vocea
MODEL_STT = "whisper-large-v3-turbo"
LIMBA = "en"                      # spunem modelului ca vorbim engleza (mai exact si mai rapid)

# Filtrul pentru liniste:
DURATA_MIN = 0.5    # secunde: mai scurt de atat nu trimitem la Whisper
PRAG_VOLUM = 500    # cel mai tare punct din inregistrare (maxim posibil: 32767)
                    # daca Jarvis nu te mai aude deloc, micsoreaza numarul;
                    # daca raspunde la zgomot, mareste-l


def verifica_sunet(sunet):
    # Intoarce un mesaj daca sunetul nu merita trimis la Whisper, altfel None.
    # Whisper "inventeaza" uneori cuvinte cand primeste liniste, deci filtram inainte.
    esantioane = array("h")           # "h" = numere intregi pe 16 biti, ca in .wav
    esantioane.frombytes(sunet)

    durata = len(esantioane) / FRECVENTA
    if durata < DURATA_MIN:
        return "Recording too short."

    # Volumul = cea mai mare valoare absoluta din inregistrare
    varf = max(max(esantioane), -min(esantioane))
    if varf < PRAG_VOLUM:
        return "Too quiet (level " + str(varf) + ", needed " + str(PRAG_VOLUM) + ")."

    return None


def inregistreaza():
    # Aici adunam bucatile de sunet primite de la microfon
    bucati = []

    def callback(indata, frames, time, status):
        # Functia asta e chemata automat de sounddevice, de fiecare data cand
        # microfonul are un pic de sunet. Il copiem in lista.
        bucati.append(bytes(indata))

    print("Listening... speak now. Press Enter when you are done.")
    # RawInputStream ne da sunetul ca bytes simpli (nu avem nevoie de numpy)
    with sd.RawInputStream(samplerate=FRECVENTA, channels=1,
                           dtype="int16", callback=callback):
        input()   # programul asteapta aici pana apesi Enter

    if len(bucati) == 0:
        return False

    sunet = b"".join(bucati)

    # Verificam daca avem ce trimite la Whisper (nu liniste sau un clic)
    problema = verifica_sunet(sunet)
    if problema is not None:
        print(problema)
        return False

    # Salvam sunetul intr-un fisier .wav (mono, 16 biti, adica 2 bytes/esantion)
    with wave.open(FISIER, "wb") as f:
        f.setnchannels(1)
        f.setsampwidth(2)
        f.setframerate(FRECVENTA)
        f.writeframes(sunet)
    return True


def transcrie():
    # Trimitem fisierul .wav la Whisper si primim textul spus
    with open(FISIER, "rb") as f:
        rezultat = client.audio.transcriptions.create(
            file=f,
            model=MODEL_STT,
            language=LIMBA,
        )
    text = rezultat.text.strip()

    # Un singur caracter (de ex. un punct) nu e o fraza: il ignoram
    if len(text) < 2:
        return ""
    return text


def asculta():
    # Functia pe care o foloseste main.py: intoarce textul spus, sau "" daca a esuat
    try:
        if not inregistreaza():
            return ""
        return transcrie()
    except Exception as eroare:
        print("Microphone or transcription error:", eroare)
        return ""