import tkinter as tk
from tkinter import messagebox
import threading
import os
import subprocess
import pyautogui
import cv2
import numpy as np
import datetime

class ScreenRecorderApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Grabadora de Pantalla - Premium")
        self.root.geometry("600x400")
        self.root.configure(bg="#121212")

        self.is_recording = False
        self.recording_thread = None

        self.start_button = tk.Button(root, text="Grabar ahora", command=self.start_recording, width=20, bg="#00ff00", fg="black", font=("Arial", 16, "bold"))
        self.start_button.pack(pady=20)

        self.stop_button = tk.Button(root, text="Detener Grabación", command=self.stop_recording, width=20, bg="#f44336", fg="white", font=("Arial", 14, "bold"))
        self.stop_button.pack(pady=20)

        self.view_button = tk.Button(root, text="Historial", command=self.view_recordings, width=20, bg="#ff1493", fg="white", font=("Arial", 16, "bold"))
        self.view_button.pack(pady=20)
        self.stop_button.config(state=tk.DISABLED)

    def start_recording(self):
        if not self.is_recording:
            self.is_recording = True
            self.start_button.config(state=tk.DISABLED)
            self.stop_button.config(state=tk.NORMAL)
            self.recording_thread = threading.Thread(target=self.record_screen)
            self.recording_thread.start()

    def stop_recording(self):
        if self.is_recording:
            self.is_recording = False
            self.start_button.config(state=tk.NORMAL)
            self.stop_button.config(state=tk.DISABLED)
            messagebox.showinfo("Grabación", "Grabación detenida y guardada.")

    def view_recordings(self):
        output_folder = "recordings"
        if not os.path.exists(output_folder):
            messagebox.showinfo("Grabaciones", "No hay grabaciones disponibles.")
            return

        recordings = [f for f in os.listdir(output_folder) if f.endswith(".avi")]
        if not recordings:
            messagebox.showinfo("Grabaciones", "No hay grabaciones disponibles.")
            return

        for recording in recordings:
            subprocess.Popen(["start", os.path.join(output_folder, recording)], shell=True)

    def record_screen(self):
        screen_width, screen_height = pyautogui.size()
        fourcc = cv2.VideoWriter_fourcc(*"mp4v")
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        output_folder = "recordings"
        if not os.path.exists(output_folder):
            os.makedirs(output_folder)
        output_filename = os.path.join(output_folder, f"screen_recording_{timestamp}.mp4")
        out = cv2.VideoWriter(output_filename, fourcc, 20.0, (screen_width, screen_height))

        try:
            while self.is_recording:
                img = pyautogui.screenshot()
                frame = np.array(img)
                frame = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)
                out.write(frame)
        finally:
            out.release()
            cv2.destroyAllWindows()

if __name__ == "__main__":
    root = tk.Tk()
    app = ScreenRecorderApp(root)
    root.mainloop()