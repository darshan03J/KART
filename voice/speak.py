import subprocess

VOICE_RATE = "220"
speaker = None


def speak(text):
    global speaker

    print("FRIDAY:", text)

    speaker = subprocess.Popen([
        "say",
        "-r",
        VOICE_RATE,
        text
    ])

    speaker.wait()


def stop_speaking():
    global speaker

    if speaker and speaker.poll() is None:
        speaker.terminate()
        speaker = None