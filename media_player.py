
from tkinter import *
from tkinter import filedialog, messagebox
import pygame
import os


class MediaPlayer:
    def __init__(self, root):
        self.root = root
        self.root.title("# Media Player by Muhammad Daniyal")
        self.root.geometry("500x400")
        self.root.config(bg="#0b0b0b")

        # Initialize pygame mixer
        pygame.mixer.init()

        # Current song path
        self.current_song = None
        self.is_paused = False

        # ---------- TITLE ----------
        Label(self.root, text="# Python Media Player", font=("Arial", 18, "bold"),
              bg="#0b0b0b", fg="white").pack(pady=15)

        # ---------- SONG LABEL ----------
        self.song_label = Label(self.root, text="No song loaded", bg="#0b0b0b", fg="gray", font=("Arial", 12))
        self.song_label.pack(pady=10)

        # ---------- CONTROL BUTTONS ----------
        control_frame = Frame(self.root, bg="#0b0b0b")
        control_frame.pack(pady=20)

        Button(control_frame, text="<> Play", width=10, command=self.play_song,
               bg="#333", fg="white", font=("Arial", 10, "bold")).grid(row=0, column=0, padx=5)
        Button(control_frame, text="|| Pause", width=10, command=self.pause_song,
               bg="#333", fg="white", font=("Arial", 10, "bold")).grid(row=0, column=1, padx=5)
        Button(control_frame, text="0 Stop", width=10, command=self.stop_song,
               bg="#333", fg="white", font=("Arial", 10, "bold")).grid(row=0, column=2, padx=5)

        # ---------- LOAD BUTTON ----------
        Button(self.root, text="~~ Load Song", command=self.load_song,
               width=15, bg="#1a1a1a", fg="white", font=("Arial", 10, "bold")).pack(pady=10)

        # ---------- VOLUME SLIDER ----------
        self.volume_slider = Scale(self.root, from_=0, to=100, orient=HORIZONTAL, length=300,
                                   label="Volume", bg="#0b0b0b", fg="white", troughcolor="#333",
                                   highlightthickness=0, command=self.set_volume)
        self.volume_slider.set(70)
        self.volume_slider.pack(pady=15)
        pygame.mixer.music.set_volume(0.7)

        # ---------- EXIT BUTTON ----------
        Button(self.root, text="Exit", width=10, command=self.root.destroy,
               bg="darkred", fg="white", font=("Arial", 10, "bold")).pack(pady=10)

    # ---------- FUNCTIONS ----------
    def load_song(self):
        """Open file dialog to choose a song"""
        file_path = filedialog.askopenfilename(title="Select a Song", filetypes=[("MP3 Files", "*.mp3")])
        if file_path:
            self.current_song = file_path
            self.song_label.config(text=os.path.basename(file_path), fg="lime")
            pygame.mixer.music.load(file_path)
            messagebox.showinfo("Loaded", f"Loaded: {os.path.basename(file_path)}")

    def play_song(self):
        """Play the selected song"""
        if not self.current_song:
            messagebox.showwarning("No Song", "Please load a song first.")
            return
        pygame.mixer.music.play()
        self.is_paused = False
        self.song_label.config(fg="lime")

    def pause_song(self):
        """Pause or resume"""
        if self.is_paused:
            pygame.mixer.music.unpause()
            self.is_paused = False
            self.song_label.config(fg="lime")
        else:
            pygame.mixer.music.pause()
            self.is_paused = True
            self.song_label.config(fg="orange")

    def stop_song(self):
        """Stop playback"""
        pygame.mixer.music.stop()
        self.song_label.config(fg="gray")

    def set_volume(self, val):
        """Adjust volume"""
        volume = float(val) / 100
        pygame.mixer.music.set_volume(volume)

# ----------------- RUN APP -----------------
if __name__ == "__main__":
    root = Tk()
    app = MediaPlayer(root)
    root.mainloop()
