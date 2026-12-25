import os
import subprocess
import sys
import tempfile
import wave

import pyttsx3

EYEBROWS = {
    "normal": ["M80 92 Q92 87 104 92", "M136 92 Q148 87 160 92"],
    "happy": ["M80 90 Q92 82 104 90", "M136 90 Q148 82 160 90"],
    "confused": ["M80 95 Q92 92 104 95", "M136 86 Q148 78 160 88"],
}


def save_voice(text, path):
    engine = pyttsx3.init()
    engine.setProperty("rate", 160)
    engine.save_to_file(text, path)
    engine.runAndWait()


def speak(text):
    with tempfile.TemporaryDirectory() as folder:
        path = os.path.join(folder, "speech.wav")
        try:
            subprocess.run([sys.executable, __file__, text, path], timeout=20, check=True)
            with wave.open(path, "rb") as sound:
                seconds = sound.getnframes() / sound.getframerate()
            with open(path, "rb") as file:
                audio = file.read()
            return audio, seconds
        except Exception:
            return None, 2


def draw(mood, seconds):
    with open(os.path.join(os.path.dirname(__file__), "avatar.svg")) as file:
        svg = file.read()

    left, right = EYEBROWS[mood]
    times = int(seconds / 0.3) + 1

    svg = svg.replace("LEFT_EYEBROW", left)
    svg = svg.replace("RIGHT_EYEBROW", right)
    svg = svg.replace("TIMES", str(times))
    return svg


if __name__ == "__main__":
    save_voice(sys.argv[1], sys.argv[2])
