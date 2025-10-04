import tkinter as tk
from tkinter import filedialog, messagebox
import pygame
import os

# Initialize pygame mixer
pygame.mixer.init()

class MusicPlayer:
    def __init__(self, root):
        self.root = root
        self.root.title("Dylans Music Player")
        self.root.geometry("420x300")
        self.root.resizable(True, True)

        self.playlist = []
        self.current_song = None
        self.is_playing = False

        # Playlist box
        self.listbox = tk.Listbox(root, bg="black", fg="white", width=50, height=10)
        self.listbox.pack(pady=10)

        # Buttons
        control_frame = tk.Frame(root)
        control_frame.pack()

        tk.Button(control_frame, text="Add Song", command=self.add_song).grid(row=0, column=0, padx=5)
        tk.Button(control_frame, text="Play", command=self.play_song).grid(row=0, column=1, padx=5)
        tk.Button(control_frame, text="Pause", command=self.pause_song).grid(row=0, column=2, padx=5)
        tk.Button(control_frame, text="Stop", command=self.stop_song).grid(row=0, column=3, padx=5)
        tk.Button(control_frame, text="Next", command=self.next_song).grid(row=0, column=4, padx=5)

        # Volume slider
        volume_frame = tk.Frame(root)
        volume_frame.pack(pady=10)

        tk.Label(volume_frame, text="Volume").pack(side=tk.LEFT, padx=5)
        self.volume_slider = tk.Scale(
            volume_frame,
            from_=0,
            to=100,
            orient=tk.HORIZONTAL,
            command=self.set_volume,
            length=200
        )
        self.volume_slider.set(70)  # default volume 70%
        self.volume_slider.pack(side=tk.LEFT)
        pygame.mixer.music.set_volume(0.7)

    def add_song(self):
        files = filedialog.askopenfilenames(
            filetypes=[("Audio Files", "*.mp3 *.wav *.ogg")]
        )
        for file in files:
            self.playlist.append(file)
            self.listbox.insert(tk.END, os.path.basename(file))

    def play_song(self):
        try:
            selected_index = self.listbox.curselection()[0]
            self.current_song = self.playlist[selected_index]
            pygame.mixer.music.load(self.current_song)
            pygame.mixer.music.play()
            self.is_playing = True
        except IndexError:
            messagebox.showwarning("No selection", "Please select a song from the list")

    def pause_song(self):
        if self.is_playing:
            pygame.mixer.music.pause()
            self.is_playing = False
        else:
            pygame.mixer.music.unpause()
            self.is_playing = True

    def stop_song(self):
        pygame.mixer.music.stop()
        self.is_playing = False

    def next_song(self):
        try:
            current_index = self.listbox.curselection()[0]
            next_index = (current_index + 1) % len(self.playlist)
            self.listbox.selection_clear(0, tk.END)
            self.listbox.selection_set(next_index)
            self.play_song()
        except IndexError:
            messagebox.showwarning("No songs", "Playlist is empty")

    def set_volume(self, value):
        volume = int(value) / 100
        pygame.mixer.music.set_volume(volume)


if __name__ == "__main__":
    root = tk.Tk()
    MusicPlayer(root)
    root.mainloop()
