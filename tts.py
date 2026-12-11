import pyttsx3

def curata_text(text):
    # Scoatem simbolurile care ar fi citite ciudat cu voce tare
    for simbol in ["*", "#", "_", "`"]:
        text = text.replace(simbol, "")
    return text


def vorbeste(text):
    # Cream motorul de fiecare data: unele versiuni de pyttsx3
    # nu mai vorbesc la a doua folosire daca refolosim acelasi motor.
    motor = pyttsx3.init()
    motor.setProperty("rate", 170)   # viteza vorbirii
    motor.say(curata_text(text))
    motor.runAndWait()               # asteapta pana termina de vorbit