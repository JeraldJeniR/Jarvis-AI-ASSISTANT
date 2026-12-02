from voice import speak, listen, set_hud
from calculator import calculate
from knowledge import search_wikipedia, search_internet
from utilities import open_website, open_app, weather, play_song, get_time, get_date, get_day
from utilities import set_reminder, find_file
from system_control import *
from media import open_camera
from hud_ui import JarvisHUD
from utilities import send_whatsapp_message
import threading
import os

from AI_brain import ask_ai, ask_local_ai

WAKE_WORDS = ["jarvis", "hey jarvis", "ok jarvis", "jar wish", "service","come again"]
SLEEP_WORDS = ["sleep", "bye", "goodbye", "stop", "thank","thank you" ,"thanks","Hide"]

# ---------- GLOBAL STATE ----------
is_awake = True

# 🔥 MULTI-APP MEMORY
opened_apps = []

# ---------- START HUD ----------
hud = JarvisHUD()
set_hud(hud)

# ---------- SMART KNOWLEDGE SYSTEM ----------
def get_answer(query):

    answer = ask_ai(query)
    if answer:
        return answer

    local = ask_local_ai(query)
    if local:
        return local

    wiki = search_wikipedia(query)
    if wiki:
        return wiki

    internet = search_internet(query)
    if internet:
        return internet

    return "Sorry boss, I couldn't find the answer."


def understand_command(command):

    prompt = f"""
    You are an AI that converts user commands into intent and entity.

    Command: {command}

    Return ONLY in this format:
    intent: <intent>
    entity: <entity>
    """

    response = ask_ai(prompt)

    try:
        lines = response.split("\n")
        intent = lines[0].split(":")[1].strip()
        entity = lines[1].split(":")[1].strip()
        return intent, entity
    except:
        return "unknown", command


# ---------- MAIN JARVIS FUNCTION ----------


def jarvis():

    global is_awake
    global opened_apps

    speak("Yes boss, Jarvis at your service")

    while True:
        if not is_awake:
            command = listen(mode="wake")
        else:
            command = listen()

        if command == "":
            continue

        command = command.lower()

        # 🧠 AI understanding
        intent, entity = understand_command(command)
        print(f"[DEBUG] Intent: {intent}, Entity: {entity}")

        # ---------- SLEEP MODE ----------
        if not is_awake:
            if any(w in command for w in WAKE_WORDS) or "jar" in command:
                is_awake = True
                hud.show()
                speak("Yes boss, I'm back")

                for w in WAKE_WORDS:
                    command = command.replace(w, "")
                command = command.strip()
            else:
                continue

        # ---------- SLEEP COMMAND ----------
        if any(w in command for w in SLEEP_WORDS):
            is_awake = False
            speak("Going to sleep")
            hud.hide()
            continue

        # ---------- WAKE RESPONSE ----------
        if any(w in command for w in WAKE_WORDS):
            speak("Yes boss")
            for w in WAKE_WORDS:
                command = command.replace(w, "")
            command = command.strip()

        # ---------- EXIT ----------
        if "exit" in command:
            speak("Goodbye boss")
            hud.close()
            break

        # =====================================================
        # 🧠🔥 AI BASED COMMAND EXECUTION (STEP 3)
        # =====================================================
        if intent == "open_app":
            speak(open_app(entity))
            opened_apps.append({"name": entity, "type": "app"})
            continue

        elif intent == "open_website":
            speak(open_website(entity))
            opened_apps.append({"name": "chrome", "type": "website"})
            continue

        elif intent == "play_music":
            speak(play_song(entity))
            continue

        elif intent == "get_time":
            speak(get_time())
            continue

        elif intent == "get_date":
            speak(get_date())
            continue

        elif intent == "get_day":
            speak(get_day())
            continue

        elif intent == "get_weather":
            city = entity if entity else "Chennai"
            speak(weather(city))
            continue

        elif intent == "open_camera":
            speak("Opening camera")
            open_camera()
            continue

        elif intent == "system_control":
            if "shutdown" in command:
                speak("Shutting down system")
                shutdown()
            elif "restart" in command:
                speak("Restarting system")
                restart()
            continue

        # =====================================================
def jarvis():

    global is_awake
    global opened_apps

    speak("Yes boss, Jarvis at your service")

    while True:
        if not is_awake:
            command = listen(mode="wake")
        else:
            command = listen()

        if command == "":
            continue

        command = command.lower()
        intent, entity = understand_command(command)
        print(f"[DEBUG] Intent: {intent}, Entity: {entity}")

        # ---------- SLEEP MODE ----------
        if not is_awake:
            if any(w in command for w in WAKE_WORDS) or "jar" in command:
                is_awake = True
                hud.show()
                speak("Yes boss, I'm back")

                for w in WAKE_WORDS:
                    command = command.replace(w, "")
                command = command.strip()
            else:
                continue

        # ---------- SLEEP COMMAND ----------
        if any(w in command for w in SLEEP_WORDS):
            is_awake = False
            speak("Going to sleep")
            hud.hide()
            continue

        # ---------- WAKE RESPONSE ----------
        if any(w in command for w in WAKE_WORDS):
            speak("Yes boss")
            for w in WAKE_WORDS:
                command = command.replace(w, "")
            command = command.strip()

        # ---------- EXIT ----------
        if "exit" in command:
            speak("Goodbye boss")
            hud.close()
            break

        # =========================================================
        # 🔥 ADVANCED CLOSE SYSTEM (MULTI-APP MEMORY)
        # =========================================================
        elif "close" in command:

            if not opened_apps:
                speak("Nothing to close boss")
                continue

            # CLOSE ALL
            if "all" in command:
                for app in opened_apps:
                    os.system(f"taskkill /f /im {app['name']}.exe")
                opened_apps.clear()
                speak("Closed all apps boss")

            # CLOSE LAST / IT
            elif "last" in command or "it" in command or "that" in command:
                app = opened_apps.pop()

                if app["type"] == "app":
                    os.system(f"taskkill /f /im {app['name']}.exe")
                else:
                    os.system("taskkill /f /im chrome.exe")

                speak(f"Closed {app['name']} boss")

            # CLOSE MULTIPLE (e.g., "close last 2 apps")
            elif any(word.isdigit() for word in command):

                num = int(''.join(filter(str.isdigit, command)))

                closed = 0
                while opened_apps and closed < num:
                    app = opened_apps.pop()
                    os.system(f"taskkill /f /im {app['name']}.exe")
                    closed += 1

                speak(f"Closed last {closed} apps boss")

            # CLOSE SPECIFIC
            else:
                found = False

                for app in opened_apps[::-1]:
                    if app["name"] in command:
                        os.system(f"taskkill /f /im {app['name']}.exe")
                        opened_apps.remove(app)
                        speak(f"Closing {app['name']} boss")
                        found = True
                        break

                if not found:
                    speak("I couldn't find that app boss")

        # =========================================================

        # ---------- CALCULATOR ----------
        elif "calculate" in command:
            result = calculate(command)
            speak(f"The answer is {result}")

        # ---------- CAMERA ----------
        elif "open camera" in command:
            speak("Opening camera")
            open_camera()

        # ---------- TIME ----------
        elif "time" in command:
            speak(get_time())

        # ---------- DATE ----------
        elif "date" in command:
            speak(get_date())

        # ---------- DAY ----------
        elif "day" in command:
            speak(get_day())

        # ---------- VOLUME ----------
        elif "volume up" in command:
            volume_up()
            speak("Volume increased")

        elif "volume down" in command:
            volume_down()
            speak("Volume decreased")

        elif "mute" in command:
            mute()
            speak("Muted")

        # ---------- MUSIC ----------
        elif command.startswith("play"):
            song = command.replace("play", "").strip()

            if song == "":
                speak("Tell me the song name")
            else:
                speak(play_song(song))

        # ---------- WEBSITES ----------
        elif "open youtube" in command:
            speak(open_website("youtube"))
            opened_apps.append({"name": "chrome", "type": "website"})

        elif "open google" in command:
            speak(open_website("google"))
            opened_apps.append({"name": "chrome", "type": "website"})

        elif "open github" in command:
            speak(open_website("github"))
            opened_apps.append({"name": "chrome", "type": "website"})

        # ---------- APPLICATIONS ----------
        elif "open chrome" in command:
            speak(open_app("chrome"))
            opened_apps.append({"name": "chrome", "type": "app"})

        elif "open notepad" in command:
            speak(open_app("notepad"))
            opened_apps.append({"name": "notepad", "type": "app"})

        elif "send whatsapp" in command:
            speak("Tell me the number with country code")
            number = listen()
            speak("What is the message?")
            msg = listen()
            result = send_whatsapp_message(number, msg)
            speak(result)

        # ---------- WEATHER ----------
        elif "weather" in command:
            city = command.replace("weather in", "").replace("weather", "").strip()

            if city == "":
                city = "Chennai"

            speak(weather(city))

        # ---------- SYSTEM ----------
        elif "shutdown" in command:
            speak("Shutting down system")
            shutdown()

        elif "restart" in command:
            speak("Restarting system")
            restart()

        elif "sleep computer" in command:
            speak("Going to sleep mode")
            sleep_pc()

        elif "lock computer" in command:
            speak("Locking system")
            lock_pc()

        elif "logout" in command:
            speak("Logging out")
            logout()

        # ---------- SCREENSHOT ----------
        elif "take screenshot" in command:
            speak(screenshot())

        # ---------- WINDOW CONTROL ----------
        elif "minimize window" in command or "minimise window" in command:
            minimize_window()

        elif "maximize window" in command:
            maximize_window()

        elif "close window" in command:
            close_window()

        elif "switch window" in command:
            switch_window()

        # ---------- SYSTEM TOOLS ----------
        elif "open task manager" in command:
            open_task_manager()

        elif "open control panel" in command:
            open_control_panel()

        elif "open settings" in command:
            open_settings()

        elif "system info" in command or "cpu usage" in command:
            speak(system_info())

        elif "open file explorer" in command:
            open_file_explorer()

        # ---------- REMINDER ----------
        elif "remind me" in command:

            speak("What should I remind you?")
            reminder_text = listen()

            speak("In how many seconds?")
            time_text = listen()

            digits = ''.join(filter(str.isdigit, time_text))

            if digits:
                seconds = int(digits)
                speak(set_reminder(reminder_text, seconds))
            else:
                speak("I couldn't understand the time.")

        # ---------- FILE SEARCH ----------
        elif "find file" in command:

            speak("Tell me the file name")
            filename = listen()

            speak(find_file(filename))

        # ---------- AI ----------
        else:
            response = get_answer(command)
            speak(response)


# ---------- RUN SYSTEM ----------
if __name__ == "__main__":

    threading.Thread(target=jarvis, daemon=True).start()
    hud.start()