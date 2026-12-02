import webbrowser
import requests
import os
import os
import time
import threading
import pywhatkit as kit
import datetime

def send_whatsapp_message(number, message):
    try:
        now = datetime.datetime.now()
        hour = now.hour
        minute = now.minute + 1   # send after 1 min

        kit.sendwhatmsg(number, message, hour, minute)

        return "Message scheduled boss"
    except Exception as e:
        return f"Error sending message: {e}"

# ---------- REMINDER ----------
def set_reminder(text, seconds):

    def reminder():
        time.sleep(seconds)
        print("Reminder:", text)

    threading.Thread(target=reminder).start()

    return f"Reminder set for {seconds} seconds"

# ---------- OPEN WEBSITE ----------
def open_website(name):

    sites = {
        "google": "https://google.com",
        "youtube": "https://youtube.com",
        "github": "https://github.com",
        "gmail": "https://mail.google.com"
    }

    if name in sites:
        webbrowser.open(sites[name])
        return f"Opening {name}"
    else:
        return "Website not found"


# ---------- OPEN APPLICATION ----------
def open_app(app):

    apps = {
        "chrome": "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",
        "notepad": "notepad.exe",
        "calculator": "calc.exe"
    }

    if app in apps:
        os.startfile(apps[app])
        return f"Opening {app}"
    else:
        return "Application not found"


# ---------- WEATHER ----------
def weather(city):

    api = "776db561e9204b304267581ac7aa4076"

    try:

        url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api}&units=metric"

        r = requests.get(url).json()

        print(r)  # DEBUG LINE

        temp = r["main"]["temp"]
        desc = r["weather"][0]["description"]

        return f"{city} temperature is {temp} degree Celsius with {desc}"

    except Exception as e:

        print("Weather error:", e)

        return "Unable to fetch weather information"

# ---------- PLAY SONG ----------
import webbrowser
import yt_dlp

def play_song(song):

    try:

        ydl_opts = {
            "quiet": True,
            "format": "bestaudio",
            "default_search": "ytsearch",
            "noplaylist": True
        }

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(song, download=False)
            video_url = info["entries"][0]["webpage_url"]

        webbrowser.open(video_url)

        return f"Playing {song}"

    except:
        return "Sorry I couldn't play the song"
    
from datetime import datetime


# ---------- CURRENT TIME ----------
def get_time():

    now = datetime.now()
    current_time = now.strftime("%I:%M %p")

    return f"The time is {current_time}"


# ---------- CURRENT DATE ----------
def get_date():

    today = datetime.now().strftime("%d %B %Y")

    return f"Today's date is {today}"


# ---------- CURRENT DAY ----------
def get_day():

    day = datetime.now().strftime("%A")

    return f"Today is {day}"

import psutil

# ---------- SYSTEM INFO ----------
def system_info():

    cpu = psutil.cpu_percent()
    ram = psutil.virtual_memory().percent

    try:
        battery = psutil.sensors_battery().percent
        battery_text = f"Battery is {battery} percent"
    except:
        battery_text = "Battery information not available"

    return f"CPU usage is {cpu} percent. RAM usage is {ram} percent. {battery_text}"

# ---------- FILE SEARCH ----------
def find_file(filename, search_path="C:\\"):

    for root, dirs, files in os.walk(search_path):

        if filename in files:
            path = os.path.join(root, filename)
            os.startfile(path)
            return f"I found the file {filename}"

    return "File not found"