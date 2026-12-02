import pyttsx3
import speech_recognition as sr
import numpy as np  # 🔥 Sound math-ku idhu venum

# ---------- INIT VOICE ENGINE ----------
engine = pyttsx3.init()
engine.setProperty("rate", 170)

# HUD reference
hud = None

# ---------- CONNECT HUD ----------
def set_hud(h):
    global hud
    hud = h

# ---------- SPEAK ----------
def speak(text):
    print("Jarvis:", text)

    if hud:
        hud.root.after(0, lambda: hud.set_message("Jarvis: " + text))
        hud.root.after(0, lambda: hud.set_status("Speaking"))

    engine.say(text)
    engine.runAndWait()

    if hud:
        hud.root.after(0, lambda: hud.set_status("Idle"))

# ---------- LISTEN ----------
def listen(mode="normal"):
    r = sr.Recognizer()

    with sr.Microphone() as source:
        print("Listening...")

        if hud:
            hud.root.after(0, lambda: hud.set_status("Listening"))

        r.adjust_for_ambient_noise(source, duration=1)
        r.pause_threshold = 0.8

        try:
            # Mic-ah open panni audio-va capture panrom
            if mode == "wake":
                audio = r.listen(source, timeout=None, phrase_time_limit=5)
            else:
                audio = r.listen(source, timeout=2, phrase_time_limit=4)
            
            # 🔥 DYNAMIC WAVE LOGIC START
            # Raw audio data-va numpy array-ah mathuroam
            data = np.frombuffer(audio.get_raw_data(), dtype=np.int16)
            # Volume peak-ah calculate panni scaling panrom
            peak = np.abs(data).max() / 500  
            
            if hud:
                # HUD-la irukura update_wave function-ku volume-ah anupuroam
                hud.root.after(0, lambda: hud.update_wave(peak))
            # 🔥 DYNAMIC WAVE LOGIC END

        except:
            return ""

    try:
        command = r.recognize_google(audio)
        print("You said:", command)

        if hud:
            hud.root.after(0, lambda: hud.set_message("You: " + command))

        return command.lower()

    except:
        return ""