import psutil #you will need to download this ting in windows cmd if you dont have it
import time #you will need to download this ting in windows cmd if you dont have it
import random #you will need to download this ting in windows cmd if you dont have it
import tkinter as tk #you will need to download this ting in windows cmd if you dont have it
import pyautogui #you will need to download this ting in windows cmd if you dont have it
import win32gui #you will need to download this ting in windows cmd if you dont have it
import win32process #you will need to download this ting in windows cmd if you dont have it
import threading #you will need to download this ting in windows cmd if you dont have it

# --------------------------------------------
# Functie: detect visible apps
# --------------------------------------------
def get_visible_pids():
    visible_pids = set()

    def callback(hwnd, _):
        if win32gui.IsWindowVisible(hwnd):
            _, pid = win32process.GetWindowThreadProcessId(hwnd)
            visible_pids.add(pid)

    win32gui.EnumWindows(callback, None)
    return visible_pids

# --------------------------------------------
# Functie: fake Windows Defender popup
# --------------------------------------------
def show_fake_defender(app_name):
    result = {"choice": None}

    def yes():
        result["choice"] = "yes"
        popup.destroy()

    def no():
        result["choice"] = "no"
        popup.destroy()

    popup = tk.Tk()
    popup.title("Windows Security")
    popup.geometry("400x150")
    popup.resizable(False, False)

    messages = [
        f"Windows Defender has blocked {app_name}.",
        f"{app_name} is an unknown app and might harm your device.",
        f"Do you want to allow {app_name} to run?",
    ]

    # Label
    tk.Label(
        popup,
        text=random.choice(messages),
        font=("Segoe UI", 10),
        wraplength=380,
        justify="left",
        padx=10,
        pady=20
    ).pack()

    # Buttons frame
    btn_frame = tk.Frame(popup)
    btn_frame.pack(pady=10)
    tk.Button(btn_frame, text="Yes", width=10, command=yes).pack(side="left", padx=5)
    tk.Button(btn_frame, text="No", width=10, command=no).pack(side="right", padx=5)

    popup.mainloop()
    return result["choice"]

# --------------------------------------------
# Functie: fake loading bar (optional)
# --------------------------------------------
def fake_loading_bar():
    bar = tk.Tk()
    bar.title("Scanning for threats...")
    bar.geometry("400x100")
    bar.resizable(False, False)

    tk.Label(bar, text="Scanning...", font=("Segoe UI", 10)).pack(pady=5)
    canvas = tk.Canvas(bar, width=350, height=20, bg="white")
    canvas.pack(pady=10)
    rect = canvas.create_rectangle(0, 0, 0, 20, fill="#4CAF50")

    for i in range(0, 351, 10):
        canvas.coords(rect, 0, 0, i, 20)
        bar.update()
        time.sleep(random.uniform(0.05, 0.2))

    bar.destroy()

# --------------------------------------------
# Main script
# --------------------------------------------
known = set()

while True:
    visible = get_visible_pids()
    new = visible - known

    for pid in new:
        try:
            p = psutil.Process(pid)
            name = p.name()

            # simpel filter to not detect explorer/cmd 
            if name.lower() in ["explorer.exe", "cmd.exe"]:
                continue

            # 50% chance of popup
            if random.random() < 0.5:
                # fake loading bar in aparte thread
                t = threading.Thread(target=fake_loading_bar)
                t.start()
                t.join()

                # show fake popup
                choice = show_fake_defender(name)

                if choice == "no":
                    time.sleep(0.3)
                    pyautogui.hotkey("alt", "f4")

        except:
            pass

    known = visible
    time.sleep(1)