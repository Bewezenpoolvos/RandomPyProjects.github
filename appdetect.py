"""
Fake Windows Security Prank Tool 😈

Features:
- Detects newly opened apps (only visible windows)
- Shows fake Windows Defender-style warnings
- Random popups for realism
- "No" button closes the app using Alt+F4
- Fake scanning loading bar

WARNING:
For educational / prank purposes only.
Do NOT use on important systems.
"""

import psutil              # Used to get running processes
import time
import random
import tkinter as tk       # Used for GUI popups
import pyautogui           # Used to send keyboard inputs (Alt+F4)
import win32gui            # Used to detect visible windows
import win32process
import threading


# --------------------------------------------------
# Function: Get all visible window process IDs
# --------------------------------------------------
def get_visible_pids():
    """
    Returns a set of process IDs (PIDs) that currently
    have a visible window on the screen.
    """

    visible_pids = set()

    def callback(hwnd, _):
        # hwnd = window handle
        # Check if the window is visible
        if win32gui.IsWindowVisible(hwnd):
            _, pid = win32process.GetWindowThreadProcessId(hwnd)
            visible_pids.add(pid)

    # Loop over all windows
    win32gui.EnumWindows(callback, None)

    return visible_pids


# --------------------------------------------------
# Function: Fake Windows Defender popup
# --------------------------------------------------
def show_fake_defender(app_name):
    """
    Shows a fake Windows Security popup.

    Returns:
        "yes" or "no" depending on user click
    """

    result = {"choice": None}

    def yes():
        result["choice"] = "yes"
        popup.destroy()

    def no():
        result["choice"] = "no"
        popup.destroy()

    popup = tk.Tk()
    popup.title("Windows Security")
    popup.geometry("420x170")
    popup.resizable(False, False)

    # Random messages for realism
    messages = [
        f"Windows Defender has blocked {app_name}.",
        f"{app_name} is an unknown application and may harm your device.",
        f"Do you want to allow {app_name} to run?",
        f"Security warning: {app_name} is not recognized.",
    ]

    label = tk.Label(
        popup,
        text=random.choice(messages),
        font=("Segoe UI", 10),
        wraplength=380,
        justify="left",
        padx=15,
        pady=20
    )
    label.pack()

    # Buttons
    btn_frame = tk.Frame(popup)
    btn_frame.pack(pady=10)

    tk.Button(btn_frame, text="Yes", width=12, command=yes).pack(side="left", padx=5)
    tk.Button(btn_frame, text="No", width=12, command=no).pack(side="right", padx=5)

    popup.mainloop()

    return result["choice"]


# --------------------------------------------------
# Function: Fake loading bar (virus scan)
# --------------------------------------------------
def fake_loading_bar():
    """
    Shows a fake "Scanning for threats..." window
    with a moving progress bar.
    """

    bar = tk.Tk()
    bar.title("Windows Security Scan")
    bar.geometry("420x120")
    bar.resizable(False, False)

    tk.Label(bar, text="Scanning for threats...", font=("Segoe UI", 10)).pack(pady=5)

    canvas = tk.Canvas(bar, width=350, height=20, bg="white")
    canvas.pack(pady=10)

    # Create progress bar rectangle
    rect = canvas.create_rectangle(0, 0, 0, 20, fill="#4CAF50")

    # Animate the loading bar
    for i in range(0, 351, 10):
        canvas.coords(rect, 0, 0, i, 20)
        bar.update()
        time.sleep(random.uniform(0.05, 0.15))  # Random speed for realism

    bar.destroy()


# --------------------------------------------------
# MAIN LOOP
# --------------------------------------------------

print("Prank tool started...  (Press Ctrl+C to stop)")
time.sleep(3)  # Give user time before script starts

known = set()  # Store known processes

while True:
    # Get currently visible apps
    visible = get_visible_pids()

    # Detect newly opened apps
    new_processes = visible - known

    for pid in new_processes:
        try:
            process = psutil.Process(pid)
            app_name = process.name()

            # Skip important/basic Windows processes
            if app_name.lower() in ["explorer.exe", "cmd.exe"]:
                continue

            # Random chance (60%) to trigger prank
            if random.random() < 0.6:

                # Run fake loading bar first
                loading_thread = threading.Thread(target=fake_loading_bar)
                loading_thread.start()
                loading_thread.join()

                # Show fake warning popup
                choice = show_fake_defender(app_name)

                # If user clicks "No", close the app
                if choice == "no":
                    time.sleep(0.3)
                    pyautogui.hotkey("alt", "f4")

        except Exception as e:
            # Ignore errors (some processes are protected)
            pass

    # Update known processes
    known = visible

    time.sleep(1)