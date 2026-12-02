import os
import pyautogui
import psutil


# =========================
# POWER CONTROL
# =========================

def shutdown():
    os.system("shutdown /s /t 5")

def restart():
    os.system("shutdown /r /t 5")

def sleep_pc():
    os.system("rundll32.exe powrprof.dll,SetSuspendState 0,1,0")

def lock_pc():
    os.system("rundll32.exe user32.dll,LockWorkStation")

def logout():
    os.system("shutdown -l")


# =========================
# VOLUME CONTROL
# =========================

def volume_up():
    pyautogui.press("volumeup")

def volume_down():
    pyautogui.press("volumedown")

def mute():
    pyautogui.press("volumemute")


# =========================
# SCREEN CONTROL
# =========================

def screenshot():

    filename = "screenshot_" + str(psutil.boot_time()) + ".png"

    image = pyautogui.screenshot()
    image.save(filename)

    return f"Screenshot saved as {filename}"


# =========================
# WINDOW CONTROL
# =========================

def minimize_window():
    pyautogui.hotkey("win", "down")

def maximize_window():
    pyautogui.hotkey("win", "up")

def close_window():
    pyautogui.hotkey("alt", "f4")

def switch_window():
    pyautogui.hotkey("alt", "tab")


# =========================
# SYSTEM TOOLS
# =========================

def open_task_manager():
    pyautogui.hotkey("ctrl", "shift", "esc")

def open_control_panel():
    os.system("control")

def open_settings():
    pyautogui.hotkey("win", "i")

def open_file_explorer():
    pyautogui.hotkey("win", "e")


# =========================
# SYSTEM INFO
# =========================

def system_info():

    cpu = psutil.cpu_percent(interval=1)
    ram = psutil.virtual_memory().percent
    disk = psutil.disk_usage('/').percent

    return f"CPU usage is {cpu} percent. RAM usage is {ram} percent. Disk usage is {disk} percent."


# =========================
# BATTERY STATUS
# =========================

def battery_status():

    battery = psutil.sensors_battery()

    if battery is None:
        return "Battery information not available."

    percent = battery.percent
    plugged = battery.power_plugged

    if plugged:
        return f"Battery is {percent} percent and charging."
    else:
        return f"Battery is {percent} percent."


# =========================
# RUNNING PROCESS COUNT
# =========================

def running_processes():

    processes = len(psutil.pids())

    return f"There are currently {processes} running processes."


# =========================
# SMART SYSTEM COMMAND
# =========================

def run_system_command(command):

    if "shutdown" in command:
        shutdown()
        return "Shutting down system"

    elif "restart" in command:
        restart()
        return "Restarting system"

    elif "lock computer" in command:
        lock_pc()
        return "Locking system"

    elif "sleep computer" in command:
        sleep_pc()
        return "Going to sleep mode"

    elif "logout" in command:
        logout()
        return "Logging out"

    return None