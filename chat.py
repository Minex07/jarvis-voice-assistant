#test initial
import os
from dotenv import load_dotenv   # citeste fisierul .env
from groq import Groq

# 1. Incarcam cheia API din fisierul .env
load_dotenv()
cheie = os.getenv("GROQ_API_KEY")
if cheie is None:
    print("Lipseste GROQ_API_KEY. Creeaza fisierul .env")
    exit()

client = Groq(api_key=cheie)

MODEL = "openai/gpt-oss-120b"
MAX_MESAJE = 20  # cate mesaje pastram în istoric (fara mesajul system)

# 2. Istoricul conversatiei = o lista de mesaje
# Primul mesaj (system) ii spune modelului cum sa se comporte
istoric = [
    {
        "role": "system",
        "content": "Esti Jarvis, un asistent personal inteligent si politicos. "
                   "Raspunzi scurt, clar si in limba romana.",
    }
]


def intreaba_jarvis(text_utilizator):
    # Adaugam mesajul utilizatorului in istoric
    istoric.append({"role": "user", "content": text_utilizator})

    # Trimitem TOT istoricul la model - asa "tine minte" ce s-a spus inainte
    raspuns = client.chat.completions.create(
        model=MODEL,
        messages=istoric,
    )
    text_raspuns = raspuns.choices[0].message.content

    # Adaugam si raspunsul in istoric, ca sa-l vada la urmatoarea intrebare
    istoric.append({"role": "assistant", "content": text_raspuns})
    return text_raspuns


def taie_istoricul():
    # Daca istoricul e prea lung, stergem cele mai vechi mesaje,
    # dar pastram mereu primul mesaj (system), de la pozitia 0.
    while len(istoric) - 1 > MAX_MESAJE:
        istoric.pop(1)


def main():
    print("Jarvis pornit. Scrie 'exit' ca să iesi.\n")
    while True:
        text = input("Tu: ").strip()
        if text == "":
            continue  # ignoram liniile goale
        if text.lower() == "exit":
            print("Jarvis: La revedere!")
            break

        try:
            print("Jarvis:", intreaba_jarvis(text), "\n")
        except Exception as eroare:
            # Daca apelul a esuat, scoatem mesajul user adaugat,
            # ca istoricul sa ramana corect (user, assistant, user, ...)
            istoric.pop()
            print("Eroare:", eroare, "\n")

        taie_istoricul()


main()