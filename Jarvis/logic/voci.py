import pyttsx3

motor = pyttsx3.init()
for voce in motor.getProperty("voices"):
    print(voce.name)
