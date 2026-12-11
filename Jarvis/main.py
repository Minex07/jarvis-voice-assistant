import logic.llm as llm
import logic.stt as stt
import logic.tts as tts
import logic.comenzi as comenzi


def main():
    print("Jarvis started.")
    print("Press Enter to speak, or type a message. Type 'exit' to quit.\n")
    while True:
        text = input("You (Enter = voice): ").strip()

        if text == "":
            # Nu am scris nimic: ascultam microfonul
            text = stt.asculta()          # stt.py: microfon -> text
            if text == "":
                print("I didn't hear anything.\n")
                continue
            print("You (voice):", text)

        # Scoatem punctuatia de la capete, ca "Exit." sa conteze la fel ca "exit"
        if text.lower().strip(" .!?") == "exit":
            print("Jarvis: Goodbye!")
            tts.vorbeste("Goodbye!")
            break


        raspuns = comenzi.incearca(text)
        if raspuns is None:
            raspuns = llm.intreaba(text)       # llm.py: intrebam modelul
        print("Jarvis:", raspuns, "\n")    # afisam raspunsul
        tts.vorbeste(raspuns)              # tts.py: il spunem cu voce tare


main()