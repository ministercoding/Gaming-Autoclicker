import customtkinter as ctk
import pyautogui
import keyboard
import threading
import time

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("green")

running = False
click_position = None


class GamingAutoClicker(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("Gaming AutoClicker")
        self.geometry("420x450")

        keyboard.add_hotkey("F6", self.toggle_clicking)

        self.create_ui()

    def create_ui(self):

        title = ctk.CTkLabel(self, text="⚡ GAMING AUTOCLICKER ⚡", font=("Arial", 26))
        title.pack(pady=20)

        self.status = ctk.CTkLabel(self, text="Status: OFF", text_color="red")
        self.status.pack(pady=5)

        cps_label = ctk.CTkLabel(self, text="Clicks Per Second")
        cps_label.pack()

        self.cps_entry = ctk.CTkEntry(self)
        self.cps_entry.insert(0, "10")
        self.cps_entry.pack(pady=10)

        click_type_label = ctk.CTkLabel(self, text="Mouse Button")
        click_type_label.pack()

        self.click_type = ctk.CTkOptionMenu(self, values=["Left", "Right"])
        self.click_type.pack(pady=5)

        click_mode_label = ctk.CTkLabel(self, text="Click Mode")
        click_mode_label.pack()

        self.click_mode = ctk.CTkOptionMenu(self, values=["Single", "Double"])
        self.click_mode.pack(pady=5)

        pos_btn = ctk.CTkButton(self, text="🎯 Set Click Position", command=self.set_position)
        pos_btn.pack(pady=15)

        start_btn = ctk.CTkButton(self, text="START", command=self.start_clicking)
        start_btn.pack(pady=5)

        stop_btn = ctk.CTkButton(self, text="STOP", command=self.stop_clicking)
        stop_btn.pack(pady=5)

        hotkey_label = ctk.CTkLabel(self, text="Hotkey: F6")
        hotkey_label.pack(pady=15)

    def set_position(self):
        global click_position

        self.status.configure(text="Select position in 3 seconds...", text_color="yellow")
        self.update()

        time.sleep(3)

        click_position = pyautogui.position()

        self.status.configure(text=f"Position set: {click_position}", text_color="cyan")

    def click_loop(self):

        global running

        while running:

            try:
                cps = int(self.cps_entry.get())
            except:
                cps = 10

            interval = 1 / max(cps, 1)

            button = "left"
            if self.click_type.get() == "Right":
                button = "right"

            clicks = 1
            if self.click_mode.get() == "Double":
                clicks = 2

            if click_position:
                pyautogui.click(click_position, clicks=clicks, button=button)
            else:
                pyautogui.click(clicks=clicks, button=button)

            time.sleep(interval)

    def start_clicking(self):

        global running

        if not running:
            running = True
            self.status.configure(text="Status: RUNNING", text_color="green")

            threading.Thread(target=self.click_loop, daemon=True).start()

    def stop_clicking(self):

        global running

        running = False
        self.status.configure(text="Status: OFF", text_color="red")

    def toggle_clicking(self):

        if running:
            self.stop_clicking()
        else:
            self.start_clicking()


app = GamingAutoClicker()
app.mainloop()