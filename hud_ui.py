import tkinter as tk
import math
import pystray
from PIL import Image
import threading
import os

class JarvisHUD:

    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Jarvis")
        self.root.overrideredirect(True)
        self.root.attributes("-topmost", True)
        self.root.configure(bg="black")

        # 🔥 CLOSE BUTTON → MINIMIZE
        self.root.protocol("WM_DELETE_WINDOW", self.minimize_to_tray)

        # ---------- SCREEN ----------
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        width = int(screen_width * 0.7)
        height = int(screen_height * 0.85)
        x = int((screen_width - width) / 2)
        y = int((screen_height - height) / 2)
        self.root.geometry(f"{width}x{height}+{x}+{y}")
        self.root.bind("<Escape>", lambda e: self.minimize_to_tray())

        # ---------- UI ----------
        canvas_height = int(height * 0.35)
        self.canvas = tk.Canvas(
            self.root,
            width=width,
            height=canvas_height,
            bg="black",
            highlightthickness=0
        )
        self.canvas.pack()

        self.angle = 0
        self.status = "Idle"
        self.current_volume = 0  # 🔥 Added for animation

        center_x = width // 2
        self.circle = self.canvas.create_oval(
            center_x - 100, 40,
            center_x + 100, 240,
            outline="#00eaff",
            width=3
        )

        self.text = self.canvas.create_text(
            center_x, 120,
            text="JARVIS",
            fill="#00eaff",
            font=("Arial", 32, "bold")
        )

        self.status_text = self.canvas.create_text(
            center_x, 180,
            text="Idle",
            fill="white",
            font=("Arial", 16)
        )

        self.chat_box = tk.Text(
            self.root,
            bg="#0a0a0a",
            fg="#00eaff",
            font=("Consolas", 14),
            wrap="word",
            bd=0
        )

        self.chat_box.place(
            x=20,
            y=canvas_height,
            width=width - 40,
            height=height - canvas_height - 20
        )
        self.chat_box.config(state="disabled")

        self.animate()

    # 🔥 NEW: Function to receive volume from voice.py
    def update_wave(self, volume):
        self.current_volume = min(max(volume * 3, 0), 120)

    # =========================================================
    # 🔥 FIXED TRAY FUNCTION (Preserved from original)
    # =========================================================
    def minimize_to_tray(self):
        self.root.withdraw()
        try:
            icon_path = os.path.join(os.getcwd(), "icon.ico")
            if not os.path.exists(icon_path):
                print("❌ icon.ico NOT FOUND")
                return
            image = Image.open(icon_path)
        except Exception as e:
            print("ICON ERROR:", e)
            return

        menu = pystray.Menu(
            pystray.MenuItem("Show", self.show_window),
            pystray.MenuItem("Exit", self.exit_app)
        )
        self.tray_icon = pystray.Icon("Jarvis", image, "Jarvis AI", menu)
        threading.Thread(target=self.tray_icon.run, daemon=True).start()

    def show_window(self, icon=None, item=None):
        if hasattr(self, "tray_icon"):
            self.tray_icon.stop()
        self.root.after(0, self.root.deiconify)

    def exit_app(self, icon=None, item=None):
        if hasattr(self, "tray_icon"):
            self.tray_icon.stop()
        self.root.destroy()
        os._exit(0) 

    # =========================================================

    def set_status(self, status):
        self.status = status
        self.canvas.itemconfig(self.status_text, text=status)

    def set_message(self, message):
        self.chat_box.config(state="normal")
        self.chat_box.insert(tk.END, message + "\n\n")
        self.chat_box.see(tk.END)
        self.chat_box.config(state="disabled")

    def animate(self):
        self.canvas.delete("ring")
        
        # Get dynamic width/center
        canvas_width = self.canvas.winfo_width()
        if canvas_width <= 1: canvas_width = self.root.winfo_screenwidth() * 0.7
        center_x = canvas_width // 2

        # Scale the orbit radius based on volume
        orbit_radius = 120 + self.current_volume

        for i in range(8):
            angle = math.radians(self.angle + i * 45)
            x = center_x + orbit_radius * math.cos(angle)
            y = 140 + orbit_radius * math.sin(angle)

            self.canvas.create_oval(
                x - 4, y - 4,
                x + 4, y + 4,
                fill="#00eaff",
                outline="#00eaff",
                tags="ring"
            )

        self.angle += 5
        
        # Smoothly decay volume if no new data comes in
        if self.current_volume > 0:
            self.current_volume -= 3
            
        self.root.after(50, self.animate)

    def start(self):
        self.root.mainloop()