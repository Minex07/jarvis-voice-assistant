import os
from dotenv import load_dotenv
from groq import Groq

# Incarcam cheia API din fisierul .env
load_dotenv()
cheie = os.getenv("GROQ_API_KEY")
if cheie is None:
    print("Lipseste GROQ_API_KEY. Creeaza fisierul .env")
    exit()

client = Groq(api_key=cheie)

MODEL = "openai/gpt-oss-120b"
MAX_MESAJE = 20  # cate mesaje pastram in istoric

# Istoricul conversatiei = o lista de mesaje.
# Primul mesaj (system) ii spune modelului cum sa se comporte.
# Cerem raspunsuri scurte si fara simboluri, pentru ca le citim cu voce tare.
istoric = [
    {
        "role": "system",
        "content": "You are Jarvis, an intelligent and polite personal assistant. "
                   "Answer briefly (at most 2-3 sentences), in English, "
                   "without symbols or lists, "
                   "because your answer is read aloud.",
    }
]


def taie_istoricul():
    # Daca istoricul e prea lung, stergem cele mai vechi mesaje,
    # dar pastram mereu primul mesaj (system), de la pozitia 0.
    while len(istoric) - 1 > MAX_MESAJE:
        istoric.pop(1)


def intreaba(text_utilizator):
    # Adaugam mesajul utilizatorului in istoric
    istoric.append({"role": "user", "content": text_utilizator})

    try:
        # Trimitem TOT istoricul la model - asa "tine minte" ce s-a spus inainte
        raspuns = client.chat.completions.create(
            model=MODEL,
            messages=istoric,
        )
        text_raspuns = raspuns.choices[0].message.content
    except Exception as eroare:
        # Daca apelul a esuat, scoatem mesajul user adaugat,
        # ca istoricul sa ramana corect (user, assistant, user, ...)
        istoric.pop()
        return "Eroare: " + str(eroare)

    # Adaugam si raspunsul in istoric, ca sa-l vada la urmatoarea intrebare
    istoric.append({"role": "assistant", "content": text_raspuns})
    taie_istoricul()
    return text_raspuns