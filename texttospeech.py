def text_to_speech(text):
    import pyttsx3
    engine = pyttsx3.init()
    rate = engine.getProperty('rate')
    engine.setProperty('rate', rate - 50)  # Decrease the speech rate
    engine.say(text)
    engine.runAndWait()