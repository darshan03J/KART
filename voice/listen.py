import speech_recognition as sr


recognizer = sr.Recognizer()
recognizer.energy_threshold = 300
recognizer.dynamic_energy_threshold = True
recognizer.pause_threshold = 0.8


def listen(timeout=None):

    with sr.Microphone() as source:

        print("🎤 Listening...")

        recognizer.adjust_for_ambient_noise(source, duration=0.5)

        try:

            audio = recognizer.listen(
                source,
                timeout=timeout,
                phrase_time_limit=10
            )

        except sr.WaitTimeoutError:
            return None

    try:

        text = recognizer.recognize_google(audio)

        print("You:", text)

        return text.lower()

    except sr.UnknownValueError:

        return None

    except Exception as e:

        print(e)

        return None